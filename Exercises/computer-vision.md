# Computer Vision Exercises

Solutions: [`solutions/computer-vision-solutions.md`](./solutions/computer-vision-solutions.md).

## Beginner

1. Implement `calculate_iou(box_a, box_b)` from scratch (don't look at a library implementation first), then test it on two boxes you've drawn and measured by hand to confirm the result matches your own calculation.
2. Draw (on paper or in a simple script) what happens to a `(32, 3, 224, 224)` tensor after one `Conv2d(3, 64, kernel_size=7, stride=2, padding=3)` layer — compute the output shape by hand, then verify in PyTorch.
3. Run `../YOLO/webcam_results.py` and manually count detections in 10 frames by eye — compare against what the script reports.

## Intermediate

4. Implement NMS from scratch using your own `calculate_iou` from exercise 1, then compare its output against Ultralytics' built-in NMS (via the `iou` parameter) on the same detections.
5. Modify `../ResNet18/Fine-tuning.ipynb` to add a FOURTH strategy: unfreeze only `layer3` and `layer4` (not `layer2`) — compare its trainable parameter count and final accuracy against the three existing strategies.
6. Compute precision, recall, and mAP50 by hand for a tiny toy set of 5 predicted boxes against 5 ground-truth boxes with known IoU values, then verify your hand calculation against a library implementation.

## Advanced

7. Implement the `BasicBlock` residual connection from `../ResNet18/ResNet18.ipynb` WITHOUT the shortcut (remove `+ identity`), train both versions on a small subset of CIFAR-10 for a few epochs, and compare training loss curves — directly demonstrate the degradation problem residual connections fix.
8. Run `../YOLO/parameter_experiment.py`-style sweeps across `conf`, `iou`, AND `imgsz` simultaneously (a grid, not one at a time) on the same scene, and find the single best combination for your hardware's FPS/accuracy trade-off.
9. Build the EDA notebook your own `../YOLO/yolo-webcam/anaysis/note.ipynb` sketches out — complete the class distribution, confidence distribution, and FPS-over-time analysis fully, with real conclusions written in markdown cells.
