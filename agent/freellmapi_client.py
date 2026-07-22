"""L5 — freellmapi reasoning provider.

A thin, dependency-light client that turns validated detections into a
risk-scored, human-readable event by prompting a free-tier LLM gateway
(freellmapi). Configuration is read from the environment:

    FREELLMAPI_BASE_URL   base URL of the gateway
    FREELLMAPI_API_KEYS   comma-separated API keys
    FREELLMAPI_MODEL      model id (default: 'auto')

If the gateway is unreachable or unconfigured, it degrades gracefully to
the heuristic risk score so pipelines never hard-fail on the LLM hop.
"""

from __future__ import annotations

import json
import logging
import os
import urllib.request
from dataclasses import dataclass

from agent.provider import heuristic_risk
from engines.types import RiskEvent, ValidatedDetections

logger = logging.getLogger("vigil.agent.freellmapi")


@dataclass
class FreeLlmApiConfig:
    """Runtime config for the freellmapi provider."""

    base_url: str = ""
    api_keys: list[str] | None = None
    model: str = "auto"
    timeout: float = 15.0

    @classmethod
    def from_env(cls) -> "FreeLlmApiConfig":
        
    

        return cls(
            base_url=os.getenv("VIGIL_LLM_BASE_URL", "").rstrip("/"),
            api_keys=[
            key.strip()
            for key in os.getenv("VIGIL_LLM_TOKEN", "").split(",")
            if key.strip()
    ],
            model=os.getenv("VIGIL_LLM_CHAT_MODEL", "auto"),
            timeout=float(os.getenv("FREELLMAPI_TIMEOUT", "15")),
)


class FreeLlmApiProvider:
    """ReasoningProvider backed by the freellmapi gateway."""

    def __init__(self, config: FreeLlmApiConfig | None = None) -> None:
        self.config = config or FreeLlmApiConfig.from_env()

    def adjudicate(    
        self, detections: ValidatedDetections, context: dict
    ) -> RiskEvent:
        """Return a risk-scored event for the given detections."""
        print(">>> FreeLLMAPI Provider Called")
        print("Base URL =", self.config.base_url)
        print("API Keys =", self.config.api_keys)
        fallback = self._fallback(detections)

        if not self.config.base_url:
            logger.info("freellmapi unconfigured; using heuristic fallback")
            return fallback

        try:
            payload = self._chat(self._build_prompt(detections, context))
            return self._parse(payload, detections, fallback)

        except Exception as exc:
            logger.warning(
                "freellmapi call failed (%s); using fallback",
                exc,
            )  
            
            return fallback

    def _build_prompt(
        self,
        detections: ValidatedDetections,
        context: dict,
    ) -> str:

        items = [
            {
                "label": d.label,
                "confidence": d.confidence,
                "bbox": list(d.bbox),
            }
            for d in detections.items
        ]

        scene = context.get("scene", "a monitored camera feed")

        return (
            "You are a security vision analyst. Given detections from "
            f"{scene}, return STRICT JSON with keys "
            '"risk" (0..1 float), "label" (short string), '
            '"summary" (one sentence). Detections: '
            + json.dumps(items)
        )

    def _chat(self, prompt: str) -> dict:

        url = f"{self.config.base_url}/v1/chat/completions"
        print("Base URL :", self.config.base_url)
        print("API Keys :", self.config.api_keys)
        body = json.dumps(
            {
                "model": self.config.model,
                "messages": [
                    {
                        "role": "user",
                        "content": prompt,
                    }
                ],
                "temperature": 0.2,
            }
        ).encode()

        api_keys = self.config.api_keys or [""]

        last_exception = None

        for idx, key in enumerate(api_keys):

            headers = {
                "Content-Type": "application/json",
            }

            if key:
                headers["Authorization"] = f"Bearer {key}"

            req = urllib.request.Request(
                url,
                data=body,
                headers=headers,
            )

            try:

                with urllib.request.urlopen(
                    req,
                    timeout=self.config.timeout,
                ) as resp:

                    logger.info(
                        "FreeLLMAPI request succeeded using API key %d",
                        idx + 1,
                    )
                    print(">>> LLM Response Received")
                    return json.loads(resp.read().decode())

            except Exception as exc:

                logger.warning(
                    "API key %d failed (%s). Trying next key...",
                    idx + 1,
                    exc,
                )

                last_exception = exc

        raise RuntimeError(
            "All configured FreeLLMAPI API keys failed."
        ) from last_exception

    def _parse(
        self,
        payload: dict,
        detections: ValidatedDetections,
        fallback: RiskEvent,
    ) -> RiskEvent:

        try:

            content = payload["choices"][0]["message"]["content"]
            data = json.loads(content)

            return RiskEvent(
                frame_index=detections.frame_index,
                risk=float(max(0.0, min(1.0, data["risk"]))),
                label=str(data.get("label", fallback.label)),
                summary=str(data.get("summary", fallback.summary)),
                detections=detections.items,
                meta={
                    "provider": "freellmapi",
                    "model": self.config.model,
                },
            )

        except (KeyError, ValueError, TypeError):
            return fallback

    def _fallback(
        self,
        detections: ValidatedDetections,
    ) -> RiskEvent:

        risk = heuristic_risk(detections)

        label = "activity" if detections.items else "clear"

        summary = (
            f"{len(detections.items)} object(s) detected"
            if detections.items
            else "No objects detected"
        )

        return RiskEvent(
            frame_index=detections.frame_index,
            risk=risk,
            label=label,
            summary=summary,
            detections=detections.items,
            meta={"provider": "heuristic"},
        )