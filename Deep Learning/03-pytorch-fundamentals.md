# PyTorch Fundamentals

**Status: repo-grounded**, directly from your own [`../Sourse/PyTorch.ipynb`](../Sourse/PyTorch.ipynb) (41 cells) and [`../Sourse/CNN.ipynb`](../Sourse/CNN.ipynb).

## Introduction

### What is PyTorch, and why does it exist?

PyTorch is a library for building and training neural networks whose central object is the **tensor** (a multi-dimensional array, like NumPy's `ndarray`) with two extra abilities NumPy arrays don't have: tensors can track the operations performed on them (**autograd**) so gradients can be computed automatically, and tensors can live on a GPU, where the same matrix operations run far faster for the large batched computations neural networks require.

## Prerequisites

[`01-neural-network-foundations.md`](./01-neural-network-foundations.md). Basic Python and NumPy-style array thinking.

## Core Concepts

### Tensors

```python
import torch

x = torch.tensor([[1., 2.], [3., 4.]])   # shape (2, 2), dtype inferred as float32
y = torch.zeros(4, 3, 32, 32)             # (Batch, Channels, Height, Width) — a batch of images
z = torch.arange(1, 13, dtype=torch.float32)
```

This mirrors `Sourse/PyTorch.ipynb` cells 2–8. The shape convention `(N, C, H, W)` (batch, channels, height, width) is PyTorch's standard for image tensors, used throughout `Sourse/CNN.ipynb` and `ResNet18/train.py`. Getting this order wrong (a frequent bug) produces either a shape-mismatch error or, worse, a tensor that runs without error but means something different than intended — always know what each dimension of a tensor represents, not just its numeric shape.

### Element-wise operations and broadcasting

```python
A = torch.arange(12).reshape(4, 3)
weight = torch.tensor([1, 11, 12])
A * weight   # weight (3,) is broadcast across A's 4 rows
```

**Broadcasting** lets a smaller tensor be implicitly expanded to match a larger one's shape, without copying memory — this is the same mechanism explained mathematically in your [`../Deep Learning/Mathematics/README.md` section 68](./Mathematics/README.md), where `(32, 128) + (128,)` is valid because the bias vector is broadcast across the batch dimension.

### Autograd

```python
x = torch.tensor(2.0, requires_grad=True)
y = x ** 2 + 3 * x
y.backward()
print(x.grad)   # dy/dx = 2x + 3 = 7.0 at x=2
```

This matches `Sourse/PyTorch.ipynb` cells 14–17. Setting `requires_grad=True` tells PyTorch to record every operation applied to `x` in a computation graph. Calling `.backward()` walks that graph **backward** applying the chain rule at each step — this is backpropagation ([`01-neural-network-foundations.md`](./01-neural-network-foundations.md)), implemented generically for *any* sequence of differentiable operations, not just neural network layers specifically.

**Common misconception:** `.grad` accumulates across multiple `.backward()` calls by default — it does not reset automatically. This is exactly why every training loop calls `optimizer.zero_grad()` before each `.backward()` (see [`01`](./01-neural-network-foundations.md#technical-details--the-complete-training-step-as-code)).

### `nn.Module` and `nn.Linear`

```python
import torch.nn as nn

layer1 = nn.Linear(4, 2)   # weight shape (2, 4), bias shape (2,)
output = layer1(torch.randn(32, 4))   # shape (32, 2)
```

`nn.Linear(in_features, out_features)` is literally $Wx + b$ from [`01`](./01-neural-network-foundations.md), with `W` and `b` registered as learnable parameters automatically. A full network subclasses `nn.Module`:

```python
class SimpleCNN(nn.Module):
    def __init__(self):
        super().__init__()
        self.feature = nn.Sequential(
            nn.Conv2d(3, 16, kernel_size=3, stride=1, padding=1),
            nn.ReLU(),
            nn.MaxPool2d(kernel_size=2, stride=2),
            nn.Conv2d(16, 32, kernel_size=3, stride=1, padding=1),
            nn.ReLU(),
            nn.MaxPool2d(kernel_size=2, stride=2),
        )
        self.classifier = nn.Sequential(
            nn.Flatten(),
            nn.Linear(32 * 8 * 8, 10),
        )

    def forward(self, x):
        x = self.feature(x)
        return self.classifier(x)
```

This is your own `SimpleCNN` from `../Sourse/app.py` / `CNN.ipynb`, reproduced exactly. `__init__` declares the layers (and their learnable parameters); `forward` defines how data actually flows through them. You never call `.forward()` directly — calling `model(x)` invokes it through `nn.Module.__call__`, which also handles bookkeeping like hooks that direct calls skip.

### `Dataset` and `DataLoader`

```python
from torch.utils.data import DataLoader
from torchvision import datasets, transforms

train_data = datasets.CIFAR10(root="./data", train=True, download=True, transform=transforms.ToTensor())
train_loader = DataLoader(train_data, batch_size=64, shuffle=True)

images, labels = next(iter(train_loader))   # images: (64, 3, 32, 32)
```

A `Dataset` only needs to implement `__len__` (number of samples) and `__getitem__` (get one sample by index) — `Sourse/PyTorch.ipynb` cell 31 notes exactly this. `DataLoader` wraps a `Dataset` to handle batching, shuffling, and (optionally) parallel loading, so your training loop just iterates batches without any manual indexing.

### A complete training loop, end to end

```python
model = SimpleCNN()
criterion = nn.CrossEntropyLoss()
optimizer = torch.optim.Adam(model.parameters(), lr=1e-3)

for epoch in range(epochs):
    for images, labels in train_loader:
        optimizer.zero_grad()
        logits = model(images)
        loss = criterion(logits, labels)
        loss.backward()
        optimizer.step()
```

Every line here maps directly to a concept in [`01-neural-network-foundations.md`](./01-neural-network-foundations.md) — this file is the "how," that file is the "why."

## Common Misconceptions

- **"`model.eval()` and `torch.no_grad()` are the same thing."** `model.eval()` changes layer *behavior* (disables dropout, freezes batch-norm running stats); `torch.no_grad()` just stops autograd from tracking operations (saves memory/compute). You typically want both together at inference time, as seen in `ResNet18/app.py`'s `with torch.inference_mode():` block.
- **"A `Dataset` must load all data into memory upfront."** `__getitem__` is called lazily, per index, which is exactly how you'd load images from disk one at a time without ever holding the full dataset in RAM.
- **"GPU tensors and CPU tensors can be mixed in one operation."** They can't — `ResNet18/app.py` explicitly moves both the model and input tensor to the same `DEVICE` before running inference; forgetting this is a very common runtime error (`RuntimeError: ... expected all tensors on the same device`).

## Summary

Tensors are the data; autograd tracks operations on tensors so gradients fall out automatically; `nn.Module` organizes layers and their parameters; `Dataset`/`DataLoader` handle feeding data through in batches. Together these four pieces are the entire PyTorch API surface you need for every model in this repository.

## Next

[`../Computer-Vision/01-image-fundamentals-and-cnns.md`](../Computer-Vision/01-image-fundamentals-and-cnns.md) applies all of this to convolutional networks specifically.

## Practice

[`../Exercises/deep-learning.md`](../Exercises/deep-learning.md) — PyTorch section.
