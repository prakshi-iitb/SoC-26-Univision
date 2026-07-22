from ultralytics import YOLO
import cv2

# Load pretrained YOLO model
model = YOLO("yolov8n.pt")

# Load an image
image = cv2.imread("test.jpeg")

# Check if image loaded
if image is None:
    raise FileNotFoundError("Could not load test.jpeg")

# Run inference
results = model(image)

# Print detections
for result in results:
    for box in result.boxes:
        cls = int(box.cls[0])
        label = model.names[cls]
        confidence = float(box.conf[0])

        print(f"{label} | {confidence:.2f}")