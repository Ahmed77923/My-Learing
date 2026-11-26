# Image Fundamentals and CNNs

**Status: repo-grounded**, from your own [`../Sourse/CNN.ipynb`](../Sourse/CNN.ipynb) and [`../Sourse/app.py`](../Sourse/app.py).

## Introduction

### Why plain neural networks struggle with images

A `224×224` RGB image has $224 \times 224 \times 3 = 150{,}528$ values. Feeding that directly into a fully-connected layer (`nn.Linear`) the way [`../Deep Learning/03-pytorch-fundamentals.md`](../Deep%20Learning/03-pytorch-fundamentals.md) describes would need a weight matrix with over 150,000 columns per output neuron, and — worse — it would treat the pixel at position (0,0) as completely unrelated to the pixel at (0,1) right next to it, throwing away the entire spatial structure that makes an image an image. **Convolutional Neural Networks (CNNs)** exist specifically to exploit the fact that nearby pixels are related and that useful visual patterns (edges, textures) appear at many locations in an image, not just one.

## Prerequisites

[`../Deep Learning/01-neural-network-foundations.md`](../Deep%20Learning/01-neural-network-foundations.md).

## Core Concepts

### Image tensors

An image is a tensor of shape `(Channels, Height, Width)` — 3 channels for RGB, 1 for grayscale — and a batch of images adds a leading dimension: `(Batch, Channels, Height, Width)`, the same `(N, C, H, W)` convention from [`../Deep Learning/03-pytorch-fundamentals.md`](../Deep%20Learning/03-pytorch-fundamentals.md). `Sourse/app.py`'s inference pipeline resizes every input to `32×32` because that's the resolution `SimpleCNN` was trained on — a CNN's learned filters are tuned to a specific spatial scale, and feeding it a drastically different resolution at inference than at training time degrades predictions even if the shapes technically still fit.

### Convolution

A convolutional layer slides a small learnable grid of weights (a **filter** or **kernel**) across the image, computing a weighted sum at every position:

```python
nn.Conv2d(in_channels=3, out_channels=16, kernel_size=3, stride=1, padding=1)
```

This is `Sourse/app.py`'s `SimpleCNN`, layer 1. Parameters:

| Parameter | Meaning |
|---|---|
| `in_channels` | Number of channels in the input (3 for RGB) |
| `out_channels` | Number of different filters learned (16 here — 16 different patterns detected) |
| `kernel_size` | Spatial size of each filter (3×3 here) |
| `stride` | How many pixels the filter moves per step (1 = move one pixel at a time) |
| `padding` | Zero-pixels added around the border (1 here, which with a 3×3 kernel and stride 1 keeps output spatial size equal to input size) |

**Why convolution instead of a full matrix multiply:** the *same* small filter is applied at every spatial location — this is **parameter sharing**. A pattern the filter learns to detect (say, a vertical edge) gets detected wherever it appears in the image, using one shared set of weights, instead of needing a separate set of weights per pixel location.

### Filters and feature maps

Each of the 16 filters in the layer above produces its own 2D **feature map** — the output of sliding that one filter across the whole image. Early layers' filters tend to learn generic patterns (edges, color blobs); deeper layers combine those into increasingly abstract, task-specific patterns (an eye shape, a wheel). You never hand-design what a filter detects — the values inside each filter are learned parameters, updated by backpropagation exactly like any other weight in [`../Deep Learning/01-neural-network-foundations.md`](../Deep%20Learning/01-neural-network-foundations.md).

### Pooling

```python
nn.MaxPool2d(kernel_size=2, stride=2)
```

Max pooling slides a window (2×2 here) across the feature map and keeps only the maximum value in each window, halving both height and width. Two effects: it reduces the amount of computation needed in later layers, and it gives a small amount of **translation invariance** — a feature shifted by a pixel or two still produces roughly the same pooled output, since the max over a small neighborhood doesn't depend on the exact sub-pixel position of the strongest activation.

### A complete CNN, traced through

```python
# Input → Conv2d → ReLU → MaxPool2d → Conv2d → ReLU → MaxPool2d → Flatten → Linear
class SimpleCNN(nn.Module):
    def __init__(self):
        super().__init__()
        self.feature = nn.Sequential(
            nn.Conv2d(3, 16, kernel_size=3, stride=1, padding=1),   # (B, 3, 32, 32) -> (B, 16, 32, 32)
            nn.ReLU(),
            nn.MaxPool2d(kernel_size=2, stride=2),                   # -> (B, 16, 16, 16)
            nn.Conv2d(16, 32, kernel_size=3, stride=1, padding=1),   # -> (B, 32, 16, 16)
            nn.ReLU(),
            nn.MaxPool2d(kernel_size=2, stride=2),                   # -> (B, 32, 8, 8)
        )
        self.classifier = nn.Sequential(
            nn.Flatten(),                           # -> (B, 32*8*8) = (B, 2048)
            nn.Linear(32 * 8 * 8, 10),               # -> (B, 10) class logits
        )

    def forward(self, x):
        x = self.feature(x)
        return self.classifier(x)
```

This is your exact `Sourse/app.py` architecture, with shapes annotated for a `32×32` CIFAR-10 input. Each padding-1, stride-1, 3×3 convolution preserves spatial size; each `MaxPool2d(2,2)` halves it. `nn.Flatten()` collapses the `(32, 8, 8)` feature map per image into a single 2048-length vector, which the final `nn.Linear(2048, 10)` maps to 10 class logits — this is exactly where the "spatial" CNN part ends and the "classification" fully-connected part from [`../Deep Learning/01-neural-network-foundations.md`](../Deep%20Learning/01-neural-network-foundations.md) begins.

**The debugging skill this enables:** if `nn.Linear(32*8*8, 10)` had been written as `nn.Linear(32*16*16, 10)` instead (forgetting the second pooling halves the size again), you would get a runtime shape-mismatch error the moment you ran a forward pass — tracing shapes layer by layer, as above, is how you find the bug before (or instead of) running the code and reading a cryptic error.

## Common Misconceptions

- **"More filters/channels is always better."** More channels mean more parameters and more compute; past a point, you're adding capacity for overfitting (see [`../Deep Learning/02-training-dynamics-and-regularization.md`](../Deep%20Learning/02-training-dynamics-and-regularization.md)) rather than useful representational power.
- **"Padding is just for convenience."** Without padding, every convolution shrinks the spatial size; stacking many unpadded convolutions eventually shrinks the feature map to nothing. `padding=1` with a 3×3 kernel is a deliberate choice to keep size constant through that layer.
- **"Max pooling and strided convolution are totally different things."** Both downsample spatial resolution; strided convolution (stride > 1 in the conv itself) is an alternative to a separate pooling layer, used instead of pooling in ResNet18's stem (next file).

## Summary

CNNs replace fully-connected layers with convolution (shared, local filters) and pooling (downsampling with mild translation invariance), which is what makes them tractable and effective on images where plain `nn.Linear` layers would be both computationally infeasible and blind to spatial structure.

## Next

[`02-object-detection-fundamentals.md`](./02-object-detection-fundamentals.md) — once you can classify "what is in this image," the next question is "where is it."

## Practice

[`../Exercises/computer-vision.md`](../Exercises/computer-vision.md).
