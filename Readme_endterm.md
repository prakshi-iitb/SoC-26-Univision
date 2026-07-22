# YOLOv8 Integration, Adjudicator & FreeLLMAPI Evaluation

## Overview

As part of this project, the VIGIL vision pipeline was extended by integrating the Ultralytics YOLOv8 object detector into the DetectBlock of the S0–S3 pipeline. The project was further enhanced by integrating the Adjudicator module with the FreeLLMAPI reasoning provider, enabling automated risk assessment based on validated detections.

The implementation supports:

- Image-based object detection
- Batch image evaluation
- Recorded video processing
- Bounding box visualization
- Detection statistics generation
- Adjudicator-based risk assessment
- Multi-key FreeLLMAPI support with automatic failover

The overall architecture of the VIGIL pipeline remains unchanged while replacing the stub detector with a functional YOLOv8 inference engine and extending the reasoning layer with a configurable FreeLLMAPI provider.

The implementation uses the pretrained Ultralytics YOLOv8n model for object detection.

---

# Evaluation Dataset

The implemented pipeline was evaluated on:

- 10 public traffic scene images
- 1 recorded traffic video

The dataset contains multiple road users including pedestrians, cars, buses, trucks and bicycles, allowing evaluation across several object categories.

---

# Implemented Features

### Vision Pipeline

- Integrated YOLOv8 into DetectBlock.
- Modified CaptureBlock to load image inputs.
- Added support for processing multiple images.
- Added recorded video processing.
- Generated annotated output images.
- Generated annotated output videos.
- Tested the pipeline on public traffic scene images.

### Reasoning Pipeline

- Integrated the Adjudicator into the evaluation pipeline.
- Added FreeLLMAPI reasoning provider support.
- Implemented support for multiple API keys.
- Added automatic API key failover.
- Added graceful fallback to heuristic reasoning when the external reasoning backend is unavailable.
- Verified provider invocation using the complete image pipeline.

---

# Evaluation Results

The integrated YOLOv8 detector was evaluated on a small set of public traffic scene images and a recorded traffic video.

| Metric | Result |
|--------|-------:|
| Images Tested | 10 |
| Video Frames Processed | 236 |
| Total Image Detections | 80 |
| Total Video Detections | 4561 |
| Average Detection Confidence | 0.61 |
| Average Pipeline Processing Time | 137.51 ms/image |

---

# Evaluation Observations

### Vision Evaluation

- Successfully detected multiple object categories across images and video.
- Stable inference on traffic scenes containing vehicles and pedestrians.
- Generated annotated output images and videos.
- Integrated YOLOv8 without changing the block-based architecture.

### Reasoning Evaluation

- Successfully integrated the Adjudicator with the vision pipeline.
- Verified invocation of the FreeLLMAPI provider after object detection.
- Successfully tested automatic multi-key retry logic.
- Verified graceful fallback behaviour when the configured reasoning backend was unavailable.
- The overall pipeline continued execution without interruption during backend failures.

---

# Detected Object Classes

The integrated YOLOv8 model successfully detected multiple object categories including:

- Person
- Car
- Truck
- Bus
- Bicycle
- Motorcycle
- Backpack
- Handbag
- Bottle
- Tie

---

# Output Samples

## Image Detection

<p align="center">
  <img src="outputs/image3.jpg" width="700">
</p>

---

## Multi-Class Detection

<p align="center">
  <img src="outputs/image5.jpg" width="700">
</p>

---

## Recorded Video Processing

<p align="center">
  <img src="outputs/video_frame.jpeg" width="700">
</p>

---

# Future Improvements

Future improvements include:

- Live camera stream support
- Multi-camera processing
- Real-time dashboard visualization
- Deployment of a production FreeLLMAPI reasoning backend
- Object tracking
- Performance optimization for higher FPS

---

# Implementation Summary

## 1. YOLOv8 Integration

- Integrated the Ultralytics YOLOv8 detector into DetectBlock.
- Replaced the default stub detector.
- Converted YOLO predictions into the project's Detection dataclass.

---

## 2. Image Processing Pipeline

- Modified CaptureBlock to support loading images.
- Executed the complete S0–S3 pipeline.
- Generated structured detections.

---

## 3. Batch Image Evaluation

- Developed `run_pipeline.py`.
- Generated annotated outputs.
- Produced evaluation statistics.

---

## 4. Video Processing

- Developed `run_video.py`.
- Added frame-by-frame inference.
- Generated annotated output videos.

---

## 5. Adjudicator Integration

- Integrated the Adjudicator with the image evaluation pipeline.
- Generated RiskEvent outputs from validated detections.
- Verified complete reasoning pipeline execution.

---

## 6. FreeLLMAPI Provider Enhancement

- Extended the provider to support multiple API keys.
- Implemented automatic API key failover.
- Added sequential retry mechanism.
- Improved resilience against connection failures, timeouts and quota exhaustion.
- Verified graceful fallback to heuristic reasoning whenever the reasoning backend was unavailable.

---

# Files Modified

- `engines/blocks.py`
- `config/pipeline.yaml`
- `run_pipeline.py`
- `run_pipeline_with_adjudicator.py`
- `run_video.py`
- `agent/adjudicator.py`
- `agent/freellmapi_client.py`

---

