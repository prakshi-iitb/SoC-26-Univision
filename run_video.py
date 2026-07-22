import os
import time
import yaml
import cv2
import numpy as np
import engines.blocks

from config.settings import get_settings
from core.graph.graph import build
from core.graph.executor import run_graph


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

    input_video = "videos/test.mp4"
    output_video = "outputs/output_video.mp4"

    os.makedirs("outputs", exist_ok=True)

    cap = cv2.VideoCapture(input_video)

    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps = cap.get(cv2.CAP_PROP_FPS)

    writer = cv2.VideoWriter(
        output_video,
        cv2.VideoWriter_fourcc(*"mp4v"),
        fps,
        (width, height),
    )

    frame_count = 0
    total_detections = 0

    while True:

        ret, frame = cap.read()

        if not ret:
            break

        temp_image = "temp_frame.jpg"
        cv2.imwrite(temp_image, frame)

        results = run_graph(
            graph,
            seed={
                "cam": {
                    "source": temp_image
                }
            },
        )

        detections = results["val"].outputs["detections"]

        for det in detections.items:

            total_detections += 1

            x1, y1, x2, y2 = map(int, det.bbox)

            cv2.rectangle(frame, (x1, y1), (x2, y2), (0,255,0), 2)

            cv2.putText(
                frame,
                f"{det.label} {det.confidence:.2f}",
                (x1, y1-10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.5,
                (0,255,0),
                2,
            )

        writer.write(frame)

        frame_count += 1

        if frame_count % 20 == 0:
            print(f"Processed {frame_count} frames")

    cap.release()
    writer.release()

    if os.path.exists(temp_image):
        os.remove(temp_image)

    print("\n==========================")
    print("Video Processing Complete")
    print("==========================")
    print(f"Frames Processed : {frame_count}")
    print(f"Total Detections : {total_detections}")
    print(f"Saved Video : {output_video}")


if __name__ == "__main__":
    main()