# YOLO and Real-Time Object Detection

**Status: repo-grounded**, from [`../YOLO/treain_YOLO.ipynb`](../YOLO/treain_YOLO.ipynb), [`../YOLO/webcam_results.py`](../YOLO/webcam_results.py), [`../YOLO/parameter_experiment.py`](../YOLO/parameter_experiment.py), and [`../YOLO/yolo-webcam/main.py`](../YOLO/yolo-webcam/main.py).

## Introduction

### Why YOLO exists

Early object detectors (e.g. R-CNN and its successors) worked in two stages: first propose candidate regions that might contain an object, then classify each region separately. This is accurate but slow — too slow for real-time use. **YOLO (You Only Look Once)** reframes detection as a single-pass problem: one network looks at the whole image once and directly predicts all bounding boxes and class probabilities simultaneously. That's literally what the name describes, and it's why YOLO became the standard choice for real-time detection — exactly the use case your own `YOLO/yolo-webcam/main.py` demonstrates, running live webcam inference with per-frame FPS logging.

## Prerequisites

[`02-object-detection-fundamentals.md`](./02-object-detection-fundamentals.md), [`01-image-fundamentals-and-cnns.md`](./01-image-fundamentals-and-cnns.md).

## Core Concepts

### The grid-based detection idea

Conceptually, YOLO divides the image into a grid; each grid cell is responsible for predicting objects whose center falls inside it. Each cell predicts: bounding box coordinates, a confidence score, and class probabilities, all directly as a single regression/classification output from one forward pass of the network — not from a separate region-proposal step.

### Anchor-based vs. anchor-free detection

```text
Anchor-based:  predefine a set of reference box shapes/sizes ("anchors") per grid cell;
               the network predicts OFFSETS from each anchor rather than raw coordinates.
               Earlier YOLO versions (v2–v5) use this.

Anchor-free:   the network predicts box coordinates and object centers directly,
               with no predefined reference shapes. Simpler, fewer hyperparameters to tune
               (no anchor shapes to design per dataset), used by more recent YOLO versions.
```

Anchors help a network learn faster when object shapes in a dataset are predictable (e.g. pedestrians are tall and narrow), but they add a tuning burden (choosing anchor sizes per dataset) that anchor-free approaches remove.

### Model variants, and the two you actually have

Ultralytics YOLO ships model families at different size/speed/accuracy trade-off points, conventionally suffixed `n` (nano), `s` (small), `m` (medium), `l` (large), `x` (extra-large) — smaller models run faster with lower accuracy, larger models the reverse. You have two pretrained checkpoints in this repo: `yolo11n.pt` and `yolo26n.pt` (both the `n` / nano variant, from two different YOLO generations — Ultralytics has iterated the architecture across versions while keeping the same size-naming convention). `YOLO/webcam_results.py` loads `yolo11n.pt`; `YOLO/parameter_experiment.py` and `YOLO/yolo-webcam/main.py` load `yolo26n.pt` — worth knowing, since results and available classes can differ between generations even at the same nano size.

### Running inference — the real code in this repo

```python
from ultralytics import YOLO

model = YOLO("yolo11n.pt")
results = model.predict(source=frame, conf=0.25, imgsz=640, verbose=False)
result = results[0]

for box in result.boxes:
    x1, y1, x2, y2 = box.xyxy[0].tolist()
    confidence = box.conf[0].item()
    class_id = int(box.cls[0].item())
    class_name = model.names[class_id]
```

This is `YOLO/webcam_results.py`, almost verbatim. `model.predict(...)` runs the full pipeline internally: forward pass through the network, confidence thresholding (`conf=0.25` discards low-confidence boxes before you even see them), and NMS (`iou=` parameter, defaulting if unset — `YOLO/parameter_experiment.py` sets it explicitly to `0.45`) — everything from [`02-object-detection-fundamentals.md`](./02-object-detection-fundamentals.md) happens inside this one call.

### The inference parameters, and what each actually trades off

`YOLO/parameter_experiment.py` and `YOLO/yolo-webcam/main.py` expose exactly the three knobs that matter most in practice:

```text
conf (confidence threshold)  → higher: fewer false positives, risk of missing low-confidence real objects
                                lower: catches more real objects, risk of more false positives
iou (NMS threshold)           → see 02-object-detection-fundamentals.md's NMS section
imgsz (input resolution)      → higher: better accuracy on small/distant objects, slower inference (more FPS cost)
                                lower: faster inference, worse on small objects
```

`YOLO/yolo-webcam/main.py` sets `CONFIDENCE = 0.20` and `IMAGE_SIZE = 640` — a looser confidence threshold than the `0.25` default used in `webcam_results.py`, which trades a few more false positives for catching more real detections; this is exactly the kind of deliberate, documented trade-off a real deployed system has to make, not an arbitrary number.

### A production-style detection + logging pipeline

`YOLO/yolo-webcam/main.py` goes well beyond "run inference and show a window" — it's close to a minimal real deployment:

```python
start_time = time.perf_counter()
results = model.predict(source=frame, conf=CONFIDENCE, iou=IOU_THRESHOLD, imgsz=IMAGE_SIZE, verbose=False)
inference_time = time.perf_counter() - start_time
inference_fps = 1 / inference_time if inference_time > 0 else 0
```

It measures **per-frame inference latency and FPS** directly (not an assumed constant frame rate), logs every detection with timestamp, bounding box, confidence, and normalized center/size to a CSV (`detections.csv`), logs per-frame performance to a second CSV (`performance.csv`), and on exit (inside a `finally:` block, so it runs even if the loop is interrupted) computes a session summary — total frames, total detections, average/min/max FPS — and saves it to a third CSV (`session_summary.csv`). This is a genuinely useful pattern worth internalizing: **separate the detection data stream from the performance data stream**, because "is the model finding objects correctly" and "is the system fast enough to run live" are two different questions that need two different kinds of evidence to answer.

### Training your own YOLO model

`YOLO/treain_YOLO.ipynb` is where fine-tuning on a custom dataset happens — the general shape (confirmed by Ultralytics' standard API and your `YOLO/README.md` project plan) is:

```python
from ultralytics import YOLO

model = YOLO("yolo11n.pt")   # start from pretrained weights, not from scratch
model.train(data="data.yaml", epochs=50, imgsz=960, batch=16)
```

`data.yaml` describes your dataset: paths to train/val images, and the class names/count. Training from a pretrained checkpoint rather than from random weights is **transfer learning** again (see [`03-architectures-resnet18.md`](./03-architectures-resnet18.md)) — the pretrained backbone already knows generic visual features, so fine-tuning on a smaller custom dataset converges far faster and more reliably than training a detector from scratch would.

### Dataset annotation

Detection training data needs per-object bounding box + class labels, not just an image-level label. YOLO's native label format is one `.txt` file per image, one line per object: `class_id center_x center_y width height`, all coordinates normalized to `[0, 1]` by image size. Your `YOLO/README.md` project plan names concrete annotation tools for producing this format: Roboflow, CVAT, Label Studio.

### Exporting and deployment

Ultralytics models export to inference-optimized formats (`model.export(format="onnx")`, or `"tflite"`, etc.) for deployment on devices without a full PyTorch/CUDA stack — your `YOLO/README.md` project plan names this explicitly as a "later ideas" item (running on a Jetson or Raspberry Pi after ONNX/TFLite export). A trained `.pt` checkpoint is great for development; an exported, optimized format is what you'd actually ship to an edge device.

## Common Misconceptions

- **"YOLO is one fixed architecture."** It's a continuously evolving family (v1 through the current generation, plus the n/s/m/l/x size variants) — your own two checkpoints (`yolo11n.pt`, `yolo26n.pt`) are literally two different generations, which is worth remembering if their outputs ever differ unexpectedly on the same input.
- **"A lower confidence threshold is just 'more sensitive,' with no downside."** It directly trades precision for recall (see [`02-object-detection-fundamentals.md`](./02-object-detection-fundamentals.md)) — more detections kept means more false positives kept too.
- **"Real-time detection means the model is instant."** `YOLO/yolo-webcam/main.py` exists specifically because inference takes measurable, variable time per frame — "real-time" means "fast enough for the use case," not "zero latency," and you have to actually measure it to know.

## Summary

YOLO detects in a single forward pass instead of a two-stage propose-then-classify pipeline. `conf`, `iou`, and `imgsz` are the three parameters that trade accuracy against speed and false positives against false negatives. Training reuses a pretrained checkpoint via transfer learning; deployment often means exporting to an optimized runtime format.

## Next

[`../Projects/02-yolo-realtime-detection.md`](../Projects/02-yolo-realtime-detection.md) and [`../Projects/03-yolo-helmet-detection-case-study.md`](../Projects/03-yolo-helmet-detection-case-study.md) — building and extending on exactly this code.

## Practice

[`../Exercises/computer-vision.md`](../Exercises/computer-vision.md).
