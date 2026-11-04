
import cv2
import time
import pandas as pd
import numpy as np
from pathlib import Path
from datetime import datetime
from ultralytics import YOLO


# ==========================================
# 1. CONFIGURATION
# ==========================================

MODEL_PATH = "yolo26n.pt"
CAMERA_ID = 0

CONFIDENCE = 0.20
IOU_THRESHOLD = 0.7            # 0.45
IMAGE_SIZE = 640

OUTPUT_DIR = Path("YOLO/yolo-webcam/outputs")
OUTPUT_DIR.mkdir(exist_ok=True)

DETECTIONS_FILE = OUTPUT_DIR / "detections.csv"
PERFORMANCE_FILE = OUTPUT_DIR / "performance.csv"
SUMMARY_FILE = OUTPUT_DIR / "session_summary.csv"

# Save data every frame
SAVE_EVERY_FRAME = True

# Display window
WINDOW_NAME = "YOLO Real-Time Detection"


# ==========================================
# 2. LOAD MODEL
# ==========================================

print("Loading YOLO model...")

model = YOLO(MODEL_PATH)

print("Model loaded successfully!")


# ==========================================
# 3. OPEN WEBCAM
# ==========================================

cap = cv2.VideoCapture(CAMERA_ID)

if not cap.isOpened():
    raise RuntimeError("Cannot open webcam")


# ==========================================
# 4. DATA STORAGE
# ==========================================

detections_data = []
performance_data = []

frame_id = 0
total_inference_time = 0

session_start = datetime.now()

print("Webcam started. Press Q to stop.")


# ==========================================
# 5. MAIN LOOP
# ==========================================

try:

    while True:

        ret, frame = cap.read()

        if not ret:
            print("Cannot read webcam frame.")
            break

        frame_id += 1

        timestamp = datetime.now()

        # ----------------------------------
        # YOLO INFERENCE
        # ----------------------------------

        start_time = time.perf_counter()

        results = model.predict(
            source=frame,
            conf=CONFIDENCE,
            iou=IOU_THRESHOLD,
            imgsz=IMAGE_SIZE,
            verbose=False
        )

        inference_time = time.perf_counter() - start_time

        total_inference_time += inference_time

        inference_fps = (
            1 / inference_time
            if inference_time > 0 else 0
        )

        result = results[0]

        # ----------------------------------
        # IMAGE INFORMATION
        # ----------------------------------

        image_height, image_width = frame.shape[:2]

        # ----------------------------------
        # EXTRACT DETECTIONS
        # ----------------------------------

        frame_detections = []

        for box in result.boxes:

            x1, y1, x2, y2 = box.xyxy[0].tolist()

            confidence = box.conf[0].item()

            class_id = int(box.cls[0].item())

            class_name = result.names[class_id]

            box_width = x2 - x1
            box_height = y2 - y1

            center_x = (x1 + x2) / 2
            center_y = (y1 + y2) / 2

            detection = {

                "timestamp": timestamp.isoformat(),
                "frame_id": frame_id,

                "class_id": class_id,
                "class_name": class_name,

                "confidence": confidence,

                "x1": x1,
                "y1": y1,
                "x2": x2,
                "y2": y2,

                "box_width": box_width,
                "box_height": box_height,

                "center_x": center_x,
                "center_y": center_y,

                "image_width": image_width,
                "image_height": image_height
            }

            frame_detections.append(detection)

        detections_data.extend(frame_detections)

        # ----------------------------------
        # FRAME PERFORMANCE
        # ----------------------------------

        performance = {

            "timestamp": timestamp.isoformat(),

            "frame_id": frame_id,

            "inference_time_ms": inference_time * 1000,

            "inference_fps": inference_fps,

            "detections_count": len(frame_detections),

            "image_width": image_width,
            "image_height": image_height,

            "confidence_threshold": CONFIDENCE,
            "iou_threshold": IOU_THRESHOLD,
            "image_size": IMAGE_SIZE
        }

        performance_data.append(performance)

        # ----------------------------------
        # DISPLAY RESULTS
        # ----------------------------------

        annotated_frame = result.plot()

        cv2.putText(
            annotated_frame,
            f"Inference FPS: {inference_fps:.2f}",
            (10, 30),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 0),
            2
        )

        cv2.putText(
            annotated_frame,
            f"Detections: {len(frame_detections)}",
            (10, 60),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 0),
            2
        )

        cv2.imshow(WINDOW_NAME, annotated_frame)

        # ----------------------------------
        # PERIODIC CSV CHECKPOINT
        # ----------------------------------

        if frame_id % 30 == 0:

            pd.DataFrame(detections_data).to_csv(
                DETECTIONS_FILE,
                index=False
            )

            pd.DataFrame(performance_data).to_csv(
                PERFORMANCE_FILE,
                index=False
            )

            print(
                f"Frame: {frame_id} | "
                f"Detections: {len(frame_detections)} | "
                f"Inference FPS: {inference_fps:.2f}"
            )

        # ----------------------------------
        # EXIT
        # ----------------------------------

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

finally:

    # ======================================
    # 6. RELEASE RESOURCES
    # ======================================

    cap.release()
    cv2.destroyAllWindows()

    # ======================================
    # 7. SAVE FINAL CSV FILES
    # ======================================

    detections_df = pd.DataFrame(detections_data)

    performance_df = pd.DataFrame(performance_data)

    detections_df.to_csv(
        DETECTIONS_FILE,
        index=False
    )

    performance_df.to_csv(
        PERFORMANCE_FILE,
        index=False
    )

    # ======================================
    # 8. SESSION SUMMARY
    # ======================================

    session_end = datetime.now()

    total_frames = len(performance_df)

    total_detections = len(detections_df)

    duration = (
        session_end - session_start
    ).total_seconds()

    if not performance_df.empty:

        avg_inference_time = performance_df[
            "inference_time_ms"
        ].mean()

        avg_inference_fps = performance_df[
            "inference_fps"
        ].mean()

        max_fps = performance_df[
            "inference_fps"
        ].max()

        min_fps = performance_df[
            "inference_fps"
        ].min()

    else:

        avg_inference_time = 0
        avg_inference_fps = 0
        max_fps = 0
        min_fps = 0

    summary = pd.DataFrame([{

        "session_start": session_start.isoformat(),

        "session_end": session_end.isoformat(),

        "duration_seconds": duration,

        "total_frames": total_frames,

        "total_detections": total_detections,

        "avg_inference_time_ms": avg_inference_time,

        "avg_inference_fps": avg_inference_fps,

        "max_inference_fps": max_fps,

        "min_inference_fps": min_fps,

        "model": MODEL_PATH,

        "confidence": CONFIDENCE,

        "iou_threshold": IOU_THRESHOLD,

        "image_size": IMAGE_SIZE

    }])

    summary.to_csv(
        SUMMARY_FILE,
        index=False
    )

    print("\n========== SESSION SUMMARY ==========")

    print(summary.to_string(index=False))

    print("\nCSV files saved successfully!")

    print(f"Detections: {DETECTIONS_FILE}")
    print(f"Performance: {PERFORMANCE_FILE}")
    print(f"Summary: {SUMMARY_FILE}")
