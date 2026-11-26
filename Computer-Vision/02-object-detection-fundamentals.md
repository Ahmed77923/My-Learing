# Object Detection Fundamentals

**Status: repo-grounded.** Your own [`../YOLO/note.ipynb`](../YOLO/note.ipynb) implements IoU and Non-Maximum Suppression from scratch, in that order — this document follows the same order and explains the "why" behind the code you already wrote there.

## Introduction

### Classification vs. detection

[`01-image-fundamentals-and-cnns.md`](./01-image-fundamentals-and-cnns.md) covered classification: "what single class is this image?" **Object detection** answers a harder question: "what objects are in this image, and *where* (bounding box) is each one?" A single image can contain zero, one, or many objects, of possibly different classes — this is why detection needs a fundamentally different output format and evaluation methodology than classification.

### Where it's used

`YOLO/webcam_results.py` and `YOLO/yolo-webcam/main.py` are real, running detection pipelines in this repo; the helmet-detection project in `../YOLO/README.md` (see [`../Projects/03-yolo-helmet-detection-case-study.md`](../Projects/03-yolo-helmet-detection-case-study.md)) is a real applied use case.

## Prerequisites

[`01-image-fundamentals-and-cnns.md`](./01-image-fundamentals-and-cnns.md).

## Core Concepts

### Bounding boxes

A bounding box is usually represented as `(x1, y1, x2, y2)` — top-left and bottom-right corners — or sometimes `(center_x, center_y, width, height)`. `YOLO/parameter_experiment.py` reads boxes in the first format directly from Ultralytics' output: `x1, y1, x2, y2 = box.xyxy[0].tolist()`.

### Intersection over Union (IoU)

IoU measures how well a predicted box overlaps a ground-truth box:

$$
\text{IoU} = \frac{\text{Area of Intersection}}{\text{Area of Union}}
$$

```python
def calculate_iou(box_a, box_b):
    xa1, ya1, xa2, ya2 = box_a
    xb1, yb1, xb2, yb2 = box_b

    # Intersection rectangle
    inter_x1 = max(xa1, xb1)
    inter_y1 = max(ya1, yb1)
    inter_x2 = min(xa2, xb2)
    inter_y2 = min(ya2, yb2)

    inter_width = max(0, inter_x2 - inter_x1)
    inter_height = max(0, inter_y2 - inter_y1)
    intersection = inter_width * inter_height

    area_a = (xa2 - xa1) * (ya2 - ya1)
    area_b = (xb2 - xb1) * (yb2 - yb1)
    union = area_a + area_b - intersection

    return intersection / union if union > 0 else 0.0
```

This is the same shape of function your own `YOLO/note.ipynb` builds under its "Calculate the IoU" section. The `max(0, ...)` guards are not decorative — if the boxes don't overlap at all, `inter_x2 - inter_x1` would be negative, and without clamping to 0 the "intersection" area would come out negative, silently corrupting the result instead of correctly returning 0.

```text
IoU = 1.0  → perfect overlap
IoU = 0.0  → no overlap at all
IoU = 0.5  → commonly used threshold: "close enough to count as a correct detection"
```

### Precision and recall for detection

Same definitions as [`../Machine-Learning/03-model-evaluation-and-tuning.md`](../Machine-Learning/03-model-evaluation-and-tuning.md), but "correct" is now defined via IoU against ground truth, not an exact label match:

```text
True Positive  → predicted box has IoU ≥ threshold (commonly 0.5) with a ground-truth box of the correct class
False Positive → predicted box has no sufficiently-overlapping ground-truth match (a hallucinated detection)
False Negative → a ground-truth object with no matching prediction (a missed detection)
```

### mAP (mean Average Precision)

**Average Precision (AP)** for one class is the area under that class's precision-recall curve as you vary the confidence threshold used to decide which predictions to keep. **mAP** averages AP across all classes. `mAP50` means AP computed using an IoU threshold of 0.5 to decide true positives; `mAP50-95` (the stricter, more common modern benchmark) averages AP across IoU thresholds from 0.5 to 0.95 in steps, rewarding models whose boxes are not just "roughly right" but tightly accurate. The `YOLO/README.md` project spec explicitly names `mAP50` as one of its target evaluation metrics, with a specific focus on the `no_helmet` classes since those are the ones that matter most and are the rarest in the data.

### Non-Maximum Suppression (NMS)

A detector typically proposes many overlapping boxes for the *same* real object (different anchor positions or grid cells all firing near the same thing). NMS keeps only the best box per real object and discards the redundant ones:

```python
def nms(boxes, scores, iou_threshold=0.5):
    # Sort indices by confidence score, descending
    order = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)
    keep = []

    while order:
        current = order.pop(0)        # highest remaining confidence
        keep.append(current)

        order = [
            i for i in order
            if calculate_iou(boxes[current], boxes[i]) < iou_threshold
        ]   # discard boxes that overlap "current" too much — they're the same object

    return keep
```

This matches the shape of `YOLO/note.ipynb`'s "NMS" section (`calculate_iou` reused, then `nms(boxes, scores, iou_threshold=0.5)`). The algorithm, in words: always keep the highest-confidence remaining box, then throw away every other box that overlaps it too much (IoU above the threshold) — those are near-certainly the same physical object detected redundantly — and repeat on whatever's left.

`YOLO/parameter_experiment.py` and `YOLO/webcam_results.py` call `model.predict(..., iou=0.45, ...)` — this `iou` argument *is* the NMS threshold, handled internally by Ultralytics instead of your own `nms()` function, but it is the exact same operation you implemented by hand in `note.ipynb`.

## Technical Details — why the NMS threshold is a real trade-off

```text
Lower iou_threshold → more aggressive suppression → fewer duplicate boxes, but risk discarding
                       two genuinely separate, closely-spaced real objects as "duplicates"
Higher iou_threshold → less aggressive suppression → keeps closely-spaced real objects separate,
                        but risks leaving duplicate boxes on a single object
```

`YOLO/yolo-webcam/main.py` sets `IOU_THRESHOLD = 0.7` (looser than the `0.45` used elsewhere in the repo) with a comment noting `0.45` as an alternative — this is exactly the trade-off above, tuned per use case.

## Common Misconceptions

- **"A higher IoU threshold for NMS always gives cleaner results."** Too high, and duplicate boxes on the same object survive; too low, and legitimately separate, nearby objects get incorrectly merged into one.
- **"mAP50 and mAP50-95 measure the same thing, just reported differently."** mAP50-95 is a meaningfully stricter metric — a model can have good mAP50 (boxes roughly in the right place) while having noticeably lower mAP50-95 (boxes aren't tightly accurate).
- **"NMS removes false positives."** It doesn't evaluate correctness against ground truth at all — it only removes *redundant* predictions of the same object. A confidently wrong detection with no overlapping duplicates sails straight through NMS unaffected.

## Summary

IoU quantifies box overlap; precision/recall/mAP quantify detection quality using IoU as the "correct" criterion; NMS cleans up redundant overlapping predictions using the same IoU calculation, just applied to a model's own outputs instead of to ground truth.

## Next

[`03-architectures-resnet18.md`](./03-architectures-resnet18.md) and [`04-yolo-and-realtime-detection.md`](./04-yolo-and-realtime-detection.md) — the actual architectures that produce the boxes and scores this file evaluates.

## Practice

[`../Exercises/computer-vision.md`](../Exercises/computer-vision.md).
