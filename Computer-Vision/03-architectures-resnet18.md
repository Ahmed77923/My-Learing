# ResNet18: Architecture, Residual Connections, and Transfer Learning

**Status: repo-grounded.** This is one of the deepest pieces of original work in your repository: you built ResNet18 from scratch in [`../ResNet18/ResNet18.ipynb`](../ResNet18/ResNet18.ipynb), compared three fine-tuning strategies in [`../ResNet18/Fine-tuning.ipynb`](../ResNet18/Fine-tuning.ipynb), trained it for real with MLflow tracking in [`../ResNet18/train.py`](../ResNet18/train.py), and deployed it with a Streamlit app in [`../ResNet18/app.py`](../ResNet18/app.py).

## Introduction

### The problem ResNet solves

Before ResNet (2015), stacking more layers onto a CNN didn't reliably improve accuracy — past a certain depth, deeper networks started performing *worse* than shallower ones, even on the *training* set (not just validation). This is called the **degradation problem**, and it is not the same thing as overfitting (overfitting is training accuracy high, validation accuracy low; degradation is training accuracy itself getting worse as you add layers). The cause is the **vanishing gradient problem**: during backpropagation ([`../Deep Learning/01-neural-network-foundations.md`](../Deep%20Learning/01-neural-network-foundations.md)), gradients are products of many layers' local derivatives chained together; if each one is slightly less than 1, the product shrinks exponentially with depth, so early layers in a very deep network receive a gradient signal too weak to learn from effectively.

### Residual connections — the fix

ResNet's insight: instead of forcing a block of layers to learn the full desired output $H(x)$ directly, let it learn only the *residual* (the difference) $F(x) = H(x) - x$, and add the original input back:

$$
H(x) = F(x) + x
$$

```python
def forward(self, x):
    identity = self.shortcut(x)
    out = self.conv1(x)
    out = self.bn1(out)
    out = self.relu(out)
    out = self.conv2(out)
    out = self.bn2(out)
    out = out + identity   # <-- the residual / skip connection
    out = self.relu(out)
    return out
```

This is your own `BasicBlock.forward` from `ResNet18/ResNet18.ipynb`, unedited. **Why this fixes the degradation problem:** the shortcut path gives the gradient a direct route backward that skips the two convolutions entirely (`d(out)/d(x)` has a term equal to exactly 1 from the `+ identity` term, regardless of what the convolutions' gradients do). Even if `F(x)`'s gradient is tiny, the gradient signal can still flow backward through the identity path undiminished — depth stops being able to actively *hurt* training, because in the worst case a block can simply learn `F(x) ≈ 0` and behave like an identity function, which is trivial to learn, rather than being forced to learn a full nontrivial mapping it might fail to find.

### The shortcut / skip connection, in detail

```python
if in_channels != out_channels or stride != 1:
    self.shortcut = nn.Sequential(
        nn.Conv2d(in_channels, out_channels, kernel_size=1, stride=stride),
        nn.BatchNorm2d(out_channels)
    )
else:
    self.shortcut = nn.Identity()
```

Your own code, from `ResNet18/ResNet18.ipynb`. The shortcut is a plain pass-through (`nn.Identity()`) **only** when the block doesn't change shape. The moment a block changes the number of channels or downsamples spatially (`stride != 1`), the main path's output shape no longer matches the raw input's shape, so `out + identity` would fail — the `1×1` convolution shortcut exists purely to *project* the input into the new shape so the addition is still valid, not to add any new learned features of its own.

## Prerequisites

[`01-image-fundamentals-and-cnns.md`](./01-image-fundamentals-and-cnns.md), [`../Deep Learning/01-neural-network-foundations.md`](../Deep%20Learning/01-neural-network-foundations.md).

## Core Concepts

### The full ResNet18 architecture, with tensor shapes

This is the architecture table from your own `ResNet18/ResNet18.ipynb`, reproduced exactly:

| Step | Layer / Operation | Output Shape | Explanation |
|---|---|---|---|
| 1 | Input | `(32, 3, 224, 224)` | Batch of 32 RGB images, 224×224 |
| 2 | `Conv2d(3, 64, k=7, s=2, p=3)` | `(32, 64, 112, 112)` | Initial feature extraction + downsample |
| 3 | `BatchNorm2d(64)` | `(32, 64, 112, 112)` | Normalizes activations |
| 4 | `ReLU` | `(32, 64, 112, 112)` | Nonlinearity |
| 5 | `MaxPool2d(k=3, s=2, p=1)` | `(32, 64, 56, 56)` | Further downsample |
| 6 | `layer1` — 2 BasicBlocks | `(32, 64, 56, 56)` | Learns features, preserves spatial size |
| 7 | `layer2` — 2 BasicBlocks | `(32, 128, 28, 28)` | Doubles channels, halves spatial size |
| 8 | `layer3` — 2 BasicBlocks | `(32, 256, 14, 14)` | More complex features |
| 9 | `layer4` — 2 BasicBlocks | `(32, 512, 7, 7)` | High-level semantic features |
| 10 | `AdaptiveAvgPool2d((1,1))` | `(32, 512, 1, 1)` | One value per channel |
| 11 | `torch.flatten(x, 1)` | `(32, 512)` | Feature vector per image |
| 12 | `Linear(512, 10)` | `(32, 10)` | Class logits (10 for CIFAR-10) |

The naming pattern `layer1`–`layer4`, each doubling channels and halving spatial resolution, is the architectural backbone shared by every ResNet variant (ResNet18/34/50/101/152) — only the number of `BasicBlock`s (or, in the larger variants, a different `Bottleneck` block) per layer changes.

### Building it yourself

```python
class ResNet18(nn.Module):
    def __init__(self, num_classes=10):
        super().__init__()
        self.in_channels = 64
        self.conv1 = nn.Conv2d(3, 64, kernel_size=7, stride=2, padding=3, bias=False)
        self.bn1 = nn.BatchNorm2d(64)
        self.relu = nn.ReLU(inplace=True)
        self.maxpool = nn.MaxPool2d(kernel_size=3, stride=2, padding=1)

        self.layer1 = self._make_layer(64, 2, stride=1)
        self.layer2 = self._make_layer(128, 2, stride=2)
        self.layer3 = self._make_layer(256, 2, stride=2)
        self.layer4 = self._make_layer(512, 2, stride=2)

        self.avgpool = nn.AdaptiveAvgPool2d((1, 1))
        self.fc = nn.Linear(512, num_classes)

    def _make_layer(self, out_channels, num_blocks, stride):
        layers = [BasicBlock(self.in_channels, out_channels, stride=stride)]
        self.in_channels = out_channels
        for _ in range(1, num_blocks):
            layers.append(BasicBlock(self.in_channels, out_channels, stride=1))
        return nn.Sequential(*layers)
```

Your own code from `ResNet18/ResNet18.ipynb`. Note that only the *first* block in each `_make_layer` call gets the layer's `stride` (doing the downsampling once per layer); every subsequent block in that layer uses `stride=1` (preserving the new size). This is why `layer1` is the only layer with `stride=1` from the start — it comes right after the stem's own downsampling (steps 2 and 5 in the table) and doesn't need to shrink the spatial size again.

### Why 224×224, when CIFAR-10 images are 32×32?

ResNet18's architecture (specifically the stem's aggressive early downsampling: `/2` from the 7×7 conv, `/2` again from max pooling, then `/2` three more times across the four layers — a total `/32` reduction) was designed for ImageNet's 224×224 images. `ResNet18/train.py` explicitly resizes CIFAR-10's native 32×32 images up to 224×224 (`IMAGE_SIZE = 224`) to match what the pretrained weights expect — this is a direct consequence of using **transfer learning** (next section): the pretrained filters were learned at one specific input scale, and feeding a very different scale would mean the learned filters no longer "see" features at the size they were tuned for.

### Transfer learning, feature extraction, and fine-tuning — three real strategies, compared

Your `ResNet18/Fine-tuning.ipynb` directly compares three strategies for reusing a pretrained ImageNet ResNet18 on a new task:

```python
# Strategy 1 — Feature Extraction (also called "Head Fine-tuning" in your notebook)
head_model = models.resnet18(weights=models.ResNet18_Weights.DEFAULT)
for param in head_model.parameters():
    param.requires_grad = False          # freeze the entire backbone
head_model.fc = nn.Linear(head_model.fc.in_features, 10)   # only this new layer trains

# Strategy 2 — Partial Fine-tuning
partial_model = models.resnet18(weights=models.ResNet18_Weights.DEFAULT)
# layer1, layer2, layer3 frozen; layer4 and fc left trainable

# Strategy 3 — Full Fine-tuning
full_model = models.resnet18(weights=models.ResNet18_Weights.DEFAULT)
# every parameter left trainable
```

```text
Feature Extraction  → Backbone frozen, only fc trains.    Fastest, least resource-hungry,
                       lowest risk of overfitting on small datasets, but least adaptable.
Partial Fine-tuning  → layer4 + fc trainable, rest frozen. Middle ground: adapts the most
                       task-specific late layers while keeping generic early features intact.
Full Fine-tuning     → everything trainable.              Most adaptable, most compute,
                       highest overfitting risk on small datasets, needs a careful (usually
                       much smaller) learning rate to avoid destroying the pretrained weights.
```

`ResNet18/train.py` actually implements Strategy 1 (feature extraction) for its real training run — notice `optimizer = torch.optim.Adam(model.fc.parameters(), lr=LEARNING_RATE)` passes *only* `model.fc.parameters()`, and the training loop deliberately does `model.eval(); model.fc.train()` to keep the frozen backbone's batch-norm statistics from drifting even though gradients aren't flowing through it. This matches your `Fine-tuning.ipynb`'s "Feature Extraction" strategy exactly, and the deliberate `eval()`/`train()` split on different sub-modules is a detail worth noticing — it's easy to assume "frozen" only means "no gradient," but batch-norm layers also update their running statistics during `.train()` mode unless you explicitly stop that too.

**Why pick feature extraction here specifically:** CIFAR-10 (50,000 training images) is small relative to the 1.2 million ImageNet images the backbone was pretrained on, and the visual features ImageNet pretraining learns (edges, textures, basic shapes) transfer well to another natural-image task. Full fine-tuning on a dataset this size risks overfitting the backbone to CIFAR-10's specifics and losing some of that general-purpose representational quality.

### From training to deployment

`ResNet18/train.py` trains with early stopping and MLflow tracking (see [`../MLOps/02-experiment-tracking-with-mlflow.md`](../MLOps/02-experiment-tracking-with-mlflow.md)), saving the best checkpoint to `artifacts/best_resnet18.pth`. `ResNet18/app.py` then loads exactly that checkpoint into a fresh, untrained `models.resnet18(weights=None)` with a reattached `fc` layer sized to the saved class list, and serves predictions through a Streamlit UI (see [`../tools covered under FastAPI and Streamlit sections`](../FastAPI/README.md)). This train → checkpoint → reload → serve pipeline is the complete, minimal shape of a deployed ML model.

## Common Misconceptions

- **"Residual connections add new learnable parameters that do the heavy lifting."** The *identity* shortcut adds zero new parameters — its power comes from providing a clean gradient path, not from extra learning capacity. Only the projection shortcut (1×1 conv, used when shape changes) adds parameters, and even those are small.
- **"Fine-tuning more layers is always better."** More trainable parameters on a small dataset increases overfitting risk — your own `Fine-tuning.ipynb` exists specifically to let you compare the three strategies rather than assume one is universally correct.
- **"A deeper network is strictly more powerful."** Only if you can actually train it — this entire file exists because depth without residual connections was, empirically, often *worse*, not better.

## Summary

ResNet solves the degradation problem by letting blocks learn a residual around an identity shortcut, which preserves gradient flow at any depth. The specific architecture is four `layer` stages, each doubling channels and halving spatial resolution. Transfer learning reuses ImageNet-pretrained weights; feature extraction, partial fine-tuning, and full fine-tuning are three points on a spectrum trading adaptability against overfitting risk and compute cost.

## Next

[`04-yolo-and-realtime-detection.md`](./04-yolo-and-realtime-detection.md) — a different architecture family (detection, not classification) that also uses a CNN backbone.

## Practice

[`../Exercises/computer-vision.md`](../Exercises/computer-vision.md). Project: [`../Projects/01-cv-resnet18-cifar10.md`](../Projects/01-cv-resnet18-cifar10.md).
