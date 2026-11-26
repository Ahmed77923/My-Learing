# Project 2: YOLO Real-Time Detection and Logging

**Status: built on your own real code** — [`../YOLO/yolo-webcam/main.py`](../YOLO/yolo-webcam/main.py), [`../YOLO/webcam_results.py`](../YOLO/webcam_results.py), [`../YOLO/parameter_experiment.py`](../YOLO/parameter_experiment.py).

## Problem Statement

Run real-time object detection on a webcam feed, log every detection and per-frame performance metric, and understand the practical effect of `conf`/`iou`/`imgsz` on both detection quality and speed.

## Architecture

```text
Webcam → OpenCV frame capture → YOLO.predict() → NMS (internal) → detections + boxes →
annotated frame (displayed) → detections.csv + performance.csv (logged every 30 frames) →
session_summary.csv (written on exit, even via Ctrl+C, due to the finally: block)
```

## Tools

OpenCV, Ultralytics YOLO, pandas.

## Implementation Steps

1. Read [`../Computer-Vision/02-object-detection-fundamentals.md`](../Computer-Vision/02-object-detection-fundamentals.md) and [`04-yolo-and-realtime-detection.md`](../Computer-Vision/04-yolo-and-realtime-detection.md) first.
2. Run `../YOLO/webcam_results.py` and confirm you understand every printed line (class, confidence, box).
3. Run `../YOLO/yolo-webcam/main.py` for at least 60 seconds, then inspect the three output CSVs it produces — open `detections.csv` and `performance.csv` in pandas and compute: mean confidence per class, and mean/min/max FPS.
4. Using [`../YOLO/parameter_experiment.py`](../YOLO/parameter_experiment.py) as a template, run the same scene at three different `conf` values (e.g. 0.1, 0.25, 0.5) and record the total detection count at each — confirm it decreases as `conf` increases, consistent with [`../Computer-Vision/04-yolo-and-realtime-detection.md`](../Computer-Vision/04-yolo-and-realtime-detection.md)'s precision/recall trade-off.
5. Repeat step 4 varying `imgsz` instead (e.g. 320, 640, 960) and record FPS at each — confirm the speed/accuracy trade-off described in that same file.

## Code

The real implementation is already in `../YOLO/yolo-webcam/main.py`. Your own code for this project is the parameter-sweep script from steps 4–5, which can build directly on `../YOLO/parameter_experiment.py`'s structure.

## Testing

```text
- Confirm the finally: block actually runs and saves CSVs even when you stop the script with
  Ctrl+C mid-session, not just on a clean exit
- Confirm detections_count in performance.csv for a given frame matches the actual number of
  rows logged for that frame_id in detections.csv
```

## Common Errors

- Comparing FPS across runs with different `imgsz` without accounting for the fact that larger `imgsz` is EXPECTED to run slower — this isn't a bug, it's the documented trade-off.
- Forgetting `cap.release()` / `cv2.destroyAllWindows()` if you write a modified script without the same `finally:` discipline as the original — can leave the webcam locked for other programs.

## Improvements to Try

- Add object tracking (e.g. via `model.track(...)` instead of `model.predict(...)`) so the same physical object isn't double-counted across frames — directly relevant to the counting logic your own [`../YOLO/README.md`](../YOLO/README.md) project plan describes for its helmet-detection use case.
- Build the EDA notebook your own `../YOLO/yolo-webcam/anaysis/note.ipynb` has started, completing the class-distribution and confidence-distribution analysis it sets up.

## What I Learned / What I'd Improve

> Fill this in after completing the project — specifically: at what `conf`/`iou`/`imgsz` combination did you find the best practical balance of detection quality and FPS for your own hardware?
