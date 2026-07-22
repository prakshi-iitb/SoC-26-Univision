from agent import Adjudicator
from engines.types import Detection, ValidatedDetections

detections = ValidatedDetections(
    frame_index=0,
    items=[
        Detection("person", 0.91, (0,0,100,200)),
        Detection("person", 0.88, (120,0,220,200)),
        Detection("car", 0.95, (250,50,500,300)),
        Detection("truck", 0.82, (520,50,700,320)),
    ],
)

adj = Adjudicator(provider=None)

decision = adj.decide(
    detections,
    {"frame_index": 0},
)

print("\nRisk Score :", decision.event.risk)
print("Label      :", decision.event.label)
print("Summary    :", decision.event.summary)
print("Fallback   :", decision.used_fallback)