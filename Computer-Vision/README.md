# Computer Vision

**Status: repo-grounded.** This is the richest track in your repository: a CNN built and trained from scratch (`Sourse/`), a ResNet18 implemented from scratch *and* fine-tuned three different ways (`ResNet18/`), and a full YOLO object-detection pipeline with a real-world applied project spec (`YOLO/`).

## What's here

| File | Covers | Grounded in |
|---|---|---|
| [`01-image-fundamentals-and-cnns.md`](./01-image-fundamentals-and-cnns.md) | How images are represented as tensors, convolution, filters/feature maps, pooling | `Sourse/CNN.ipynb`, `Sourse/app.py`'s `SimpleCNN` |
| [`02-object-detection-fundamentals.md`](./02-object-detection-fundamentals.md) | Classification vs. detection, bounding boxes, IoU, precision/recall, mAP, NMS | `YOLO/note.ipynb` (IoU and NMS implemented from scratch) |
| [`03-architectures-resnet18.md`](./03-architectures-resnet18.md) | Residual connections, the degradation problem, ResNet18's full layer structure and tensor shapes, transfer learning vs. fine-tuning | `ResNet18/ResNet18.ipynb`, `ResNet18/Fine-tuning.ipynb`, `ResNet18/train.py`, `ResNet18/app.py` |
| [`04-yolo-and-realtime-detection.md`](./04-yolo-and-realtime-detection.md) | YOLO architecture, anchor-based vs. anchor-free detection, model variants, training/inference/deployment | `YOLO/treain_YOLO.ipynb`, `YOLO/webcam_results.py`, `YOLO/parameter_experiment.py`, `YOLO/yolo-webcam/main.py` |

Your original project: [`../YOLO/README.md`](../YOLO/README.md) — a full applied project spec (motorbike helmet detection in Rwanda) — is covered as a case study in [`../Projects/03-yolo-helmet-detection-case-study.md`](../Projects/03-yolo-helmet-detection-case-study.md), not rewritten here.

## Prerequisites

[`../Deep Learning/README.md`](../Deep%20Learning/README.md) in full (CNNs are neural networks; you need forward/backward propagation and training dynamics before this makes sense).

## Practice

[`../Exercises/computer-vision.md`](../Exercises/computer-vision.md). Projects: [`../Projects/01-cv-resnet18-cifar10.md`](../Projects/01-cv-resnet18-cifar10.md), [`../Projects/02-yolo-realtime-detection.md`](../Projects/02-yolo-realtime-detection.md), [`../Projects/03-yolo-helmet-detection-case-study.md`](../Projects/03-yolo-helmet-detection-case-study.md).
