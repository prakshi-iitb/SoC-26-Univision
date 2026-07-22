from ultralytics import YOLO

from engines.types import Detection

# Load the model only once
model = YOLO("yolov8n.pt")


def detect(frame):
    """
    Runs YOLO on a Frame/NormalizedFrame and
    returns a list of VIGIL Detection objects.
    """

    if frame.data is None:
        return []

    results = model(frame.data)

    detections = []

    for result in results:
        for box in result.boxes:

            cls = int(box.cls[0])

            label = model.names[cls]

            confidence = float(box.conf[0])

            x1, y1, x2, y2 = map(float, box.xyxy[0])

            detections.append(
                Detection(
                    label=label,
                    confidence=confidence,
                    bbox=(x1, y1, x2, y2),
                )
            )

    return detections