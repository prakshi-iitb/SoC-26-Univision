import os
import time
import yaml
import cv2
import engines.blocks

from config.settings import get_settings
from core.graph.graph import build
from core.graph.executor import run_graph

from agent.adjudicator import Adjudicator
from agent.freellmapi_client import FreeLlmApiProvider


def main():
    settings = get_settings()

    with open(settings.pipeline_path, "r") as f:
        spec = yaml.safe_load(f)

    graph_spec = {
        "nodes": spec["nodes"],
        "edges": [
            {
                "src": edge["from"],
                "dst": edge["to"],
            }
            for edge in spec["edges"]
        ],
    }

    graph = build(graph_spec)

    image_folder = "images"
    output_folder = "outputs"

    os.makedirs(output_folder, exist_ok=True)

    provider = FreeLlmApiProvider()
    adjudicator = Adjudicator(provider=provider)

    total_images = 0
    total_detections = 0
    total_confidence = 0
    total_time = 0

    for filename in sorted(os.listdir(image_folder)):

        if not filename.lower().endswith((".jpg", ".jpeg", ".png")):
            continue

        image_path = os.path.join(image_folder, filename)

        start = time.time()

        results = run_graph(
            graph,
            seed={
                "cam": {
                    "source": image_path
                }
            }
        )

        end = time.time()

        detections = results["val"].outputs["detections"]

        decision = adjudicator.decide(
            detections,
            {
                "scene": filename
            }
        )

        image = cv2.imread(image_path)

        print(f"\n{filename}")

        for det in detections.items:

            total_detections += 1
            total_confidence += det.confidence

            x1, y1, x2, y2 = map(int, det.bbox)

            cv2.rectangle(
                image,
                (x1, y1),
                (x2, y2),
                (0, 255, 0),
                2,
            )

            cv2.putText(
                image,
                f"{det.label} {det.confidence:.2f}",
                (x1, y1 - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.5,
                (0, 255, 0),
                2,
            )

            print(f"  {det.label} ({det.confidence:.2f})")

        print(f"  Risk Score : {decision.event.risk:.2f}")
        print(f"  Label      : {decision.event.label}")
        print(f"  Summary    : {decision.event.summary}")
        print(f"  Fallback   : {decision.used_fallback}")

        cv2.imwrite(os.path.join(output_folder, filename), image)

        total_images += 1
        total_time += (end - start) * 1000

    print("\n==============================")
    print("Evaluation Summary")
    print("==============================")
    print(f"Images processed : {total_images}")
    print(f"Total detections : {total_detections}")

    if total_detections:
        print(
            f"Average confidence : {total_confidence / total_detections:.2f}"
        )

    print(
        f"Average inference time : {total_time / total_images:.2f} ms"
    )


if __name__ == "__main__":
    main()