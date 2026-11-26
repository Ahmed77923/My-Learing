# Computer Vision Exercise Solutions

Corresponds to [`../computer-vision.md`](../computer-vision.md).

## Beginner

**1.** See the full implementation in [`../../Computer-Vision/02-object-detection-fundamentals.md`](../../Computer-Vision/02-object-detection-fundamentals.md) — write it yourself first, then compare line by line, paying special attention to the `max(0, ...)` clamps on intersection width/height.

**2.** Output height/width: $\lfloor (224 + 2(3) - 7)/2 \rfloor + 1 = 112$. So output shape: `(32, 64, 112, 112)` — matches the architecture table in [`../../Computer-Vision/03-architectures-resnet18.md`](../../Computer-Vision/03-architectures-resnet18.md).

**3.** This is a manual sanity check — if your count differs a lot from the script's, check your `conf` threshold assumption vs. the script's actual `conf=0.25`.

## Intermediate

**4.**
```python
def nms(boxes, scores, iou_threshold=0.5):
    order = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)
    keep = []
    while order:
        current = order.pop(0)
        keep.append(current)
        order = [i for i in order if calculate_iou(boxes[current], boxes[i]) < iou_threshold]
    return keep
```
Compare `keep` against the indices Ultralytics' built-in NMS (controlled by `iou=`) retains on the same raw boxes/scores — they should closely match for the same threshold.

**5.** Add a fourth block to `../../ResNet18/Fine-tuning.ipynb`: freeze everything except `layer3`, `layer4`, `fc`. Its trainable parameter count should fall between the "partial" (layer4+fc only) and "full" strategies.

**6.** For 5 boxes with known IoU values against ground truth, apply a 0.5 threshold to classify TP/FP/FN by hand, compute precision/recall at that threshold, and sketch the precision-recall curve across a couple of confidence cutoffs to approximate AP.

## Advanced

**7.** Build two `BasicBlock`-stacked mini-networks (e.g. 8 blocks deep) — one with `out = out + identity`, one with just `out = out` (shortcut removed). Train both on a CIFAR-10 subset for a few epochs; the no-shortcut version should show higher (or stalled/non-decreasing) training loss, directly demonstrating the degradation problem.

**8.** Run a nested loop over `conf in [0.1, 0.25, 0.4]`, `iou in [0.3, 0.45, 0.6]`, `imgsz in [416, 640, 960]` on a fixed test clip, logging detections count and FPS for each of the 27 combinations, then pick the best trade-off for your specific hardware and use case.

**9.** Complete `../../YOLO/yolo-webcam/anaysis/note.ipynb`'s started analysis: `df["class_name"].value_counts().plot(kind="bar")` for class distribution, `df["confidence"].hist()` for confidence distribution, and the FPS-over-time line chart from [`../../Data-Analysis/02-feature-engineering-and-visualization.md`](../../Data-Analysis/02-feature-engineering-and-visualization.md) — write a markdown conclusion for each.
