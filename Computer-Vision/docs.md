# Computer Vision — Docs Index

**Status: repo-grounded.** Theory lives in the numbered files below; practical code lives in the notebooks. See [`./README.md`](./README.md) for the full narrative overview.

## Theory

- [`01-image-fundamentals-and-cnns.md`](./01-image-fundamentals-and-cnns.md) — images as tensors, convolution, pooling
- [`02-object-detection-fundamentals.md`](./02-object-detection-fundamentals.md) — bounding boxes, IoU, NMS, mAP
- [`03-architectures-resnet18.md`](./03-architectures-resnet18.md) — residual connections, ResNet18, transfer learning
- [`04-yolo-and-realtime-detection.md`](./04-yolo-and-realtime-detection.md) — YOLO architecture and real-time detection

## Practical Implementation — New, Executed This Session

- [`image_fundamentals.ipynb`](./image_fundamentals.ipynb) — pixels as arrays, BGR/RGB, grayscale/HSV, resize/rotate/flip/crop, Gaussian blur, Sobel, Canny. **Executed, 0 errors.**
- [`image_augmentation.ipynb`](./image_augmentation.ipynb) — `torchvision.transforms` pipelines (flip, rotation, color jitter, random resized crop), normalization, mild vs. aggressive augmentation experiment. **Executed, 0 errors.**
- [`projects/image_classifier_project.ipynb`](./projects/image_classifier_project.ipynb) — a small CNN trained end-to-end on `sklearn.datasets.load_digits()` with train/val/test splits, confusion matrix, misclassified-example inspection, and a CNN-vs-MLP parameter-matched comparison. **Executed, 0 errors.**

## Practical Implementation — Copied from Your Original Work

Per repo policy, the originals never move. These are faithful copies with a short intro cell added; **not re-executed in this session** (each has a documented reason — see its intro cell), outputs are preserved from your real original runs.

- [`resnet.ipynb`](./resnet.ipynb) ← [`../ResNet18/ResNet18.ipynb`](../ResNet18/ResNet18.ipynb) — ResNet18 built from scratch (`BasicBlock`, full architecture, tensor-shape table)
- [`resnet_finetuning.ipynb`](./resnet_finetuning.ipynb) ← [`../ResNet18/Fine-tuning.ipynb`](../ResNet18/Fine-tuning.ipynb) — feature-extraction vs. partial vs. full fine-tuning compared
- [`cnn.ipynb`](./cnn.ipynb) ← [`../Sourse/CNN.ipynb`](../Sourse/CNN.ipynb) — `SimpleCNN` from scratch, pooling experiments, CIFAR-10 training/checkpoint
- [`yolo_iou_nms.ipynb`](./yolo_iou_nms.ipynb) ← [`../YOLO/note.ipynb`](../YOLO/note.ipynb) — IoU and Non-Maximum Suppression from scratch
- [`yolo.ipynb`](./yolo.ipynb) ← [`../YOLO/treain_YOLO.ipynb`](../YOLO/treain_YOLO.ipynb) — YOLO training/inference experiments (Ultralytics)

## Exercises

[`../Exercises/computer-vision.md`](../Exercises/computer-vision.md) and [`../Exercises/solutions/computer-vision-solutions.md`](../Exercises/solutions/computer-vision-solutions.md).

## Projects

[`../Projects/01-cv-resnet18-cifar10.md`](../Projects/01-cv-resnet18-cifar10.md), [`../Projects/02-yolo-realtime-detection.md`](../Projects/02-yolo-realtime-detection.md), [`../Projects/03-yolo-helmet-detection-case-study.md`](../Projects/03-yolo-helmet-detection-case-study.md).
