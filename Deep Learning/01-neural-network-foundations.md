# Neural Network Foundations

## Introduction

### What is a neural network?

A neural network is a function made of stacked layers of simple operations — each layer computes `output = activation(W @ input + b)` — whose parameters (`W`, `b`) are learned from data rather than hand-coded. "Learned" means: define a loss that measures how wrong the current predictions are, then nudge every parameter in the direction that reduces that loss, repeatedly.

### Why does it exist?

Classical machine learning (see [`../Machine-Learning/README.md`](../Machine-Learning/README.md)) usually needs you to hand-design features (e.g., "edge density" for an image classifier). Neural networks, given enough layers and data, learn useful intermediate representations *automatically* — the network discovers what features matter instead of being told. That is the entire reason "deep" (many-layer) networks displaced hand-engineered features in vision, speech, and language over the last decade.

### Where it's used

Every architecture elsewhere in this repo is a neural network under this definition: `Sourse/CNN.ipynb`'s `SimpleCNN`, `ResNet18` (see [`../Computer-Vision/03-architectures-resnet18.md`](../Computer-Vision/03-architectures-resnet18.md)), YOLO, and every transformer in [`../LLMs/`](../LLMs/README.md).

## Prerequisites

Linear algebra (matrix multiplication, dot product) and calculus (derivatives, chain rule) — see [`../Mathematics-Statistics/01-linear-algebra.md`](../Mathematics-Statistics/01-linear-algebra.md) and [`02-calculus-and-optimization.md`](../Mathematics-Statistics/02-calculus-and-optimization.md), or your own [`Mathematics/README.md`](./Mathematics/README.md) sections 9–39.

## Core Concepts

### Neurons, layers, weights, and biases

A single neuron computes `z = w · x + b`, then applies a nonlinear **activation function**: `a = activation(z)`. A **layer** is a group of neurons applied to the same input in parallel — in matrix form, a whole layer is one matrix multiplication:

$$
z = Wx + b, \qquad a = \text{activation}(z)
$$

where `W` has shape `(out_features, in_features)`. This is exactly `nn.Linear(in_features, out_features)` in your `Sourse/PyTorch.ipynb` — a linear layer *is* `Wx + b`, nothing more, before the activation is applied.

**Why bias exists:** without `b`, every layer's output would be forced through the origin (`f(0) = 0` always) — bias lets the learned function shift away from the origin, which is necessary for fitting almost any real data.

### Activation functions — why nonlinearity matters

If every layer were purely linear (`Wx + b` with no nonlinearity between layers), stacking layers would be pointless: the composition of linear functions is still linear, so a 10-layer linear network is mathematically equivalent to a single linear layer. Activation functions are what let depth add *expressive power*.

| Function | Formula | Used because |
|---|---|---|
| ReLU | $\max(0, x)$ | Cheap, doesn't saturate for $x>0$, standard default (used in `ResNet18`'s `BasicBlock`) |
| Sigmoid | $\frac{1}{1+e^{-x}}$ | Squashes to (0,1) — binary classification output, gates in older RNNs |
| Tanh | $\frac{e^x - e^{-x}}{e^x + e^{-x}}$ | Squashes to (-1,1), zero-centered |
| Softmax | $\frac{e^{z_i}}{\sum_j e^{z_j}}$ | Converts a vector of scores into a probability distribution (multi-class output) |

### Forward propagation

Forward propagation is simply evaluating the network, layer by layer, on an input, left to right:

```text
Input → Layer 1 (Wx+b, activation) → Layer 2 → ... → Layer N → Prediction
```

In `Sourse/PyTorch.ipynb`'s feedforward example: `Input (32,4) → fc1 → (32,8) → ReLU → (32,8) → fc2 → (32,2) → Output`. The numbers in parentheses are tensor shapes (`batch_size, features`) — tracking shapes through a forward pass is the single most useful debugging skill in deep learning, because shape mismatches are the most common runtime error.

### Loss functions

A loss function is a single number measuring how wrong a prediction is. The choice of loss defines what "better" means during training.

- **Mean Squared Error** (regression): $\text{MSE} = \frac{1}{n}\sum_i (y_i - \hat y_i)^2$
- **Cross-Entropy** (classification): for one example with true class $y$ and predicted probability $p_y$ for that class, $L = -\log(p_y)$.

`ResNet18/train.py` uses `nn.CrossEntropyLoss()` — this is standard for multi-class classification (CIFAR-10's 10 classes) and internally combines a softmax with the negative log-likelihood above, which is also more numerically stable than computing softmax and log separately (see your own [`Mathematics/README.md` section 61 on numerical stability](./Mathematics/README.md)).

### Backpropagation

Backpropagation is the algorithm that computes *how much each parameter in the network contributed to the loss* — i.e., the gradient of the loss with respect to every weight — using the chain rule, applied layer by layer, from the output back to the input.

```text
Forward:                          Backward:
Input                             Loss
 ↓                                 ↓  (dL/d_output)
Layer 1 → a1                      Layer N  → gradient w.r.t. Layer N's weights
 ↓                                 ↓  (chain rule: dL/d_input_N)
Layer 2 → a2                      Layer N-1 → gradient w.r.t. its weights
 ↓                                 ↓
 ...                               ...
 ↓                                 ↓
Layer N → prediction              Layer 1 → gradient w.r.t. its weights
 ↓
Loss
```

Each layer only ever needs two things to compute its own gradient: the gradient flowing back from the layer *after* it, and the local derivative of its own operation. That locality is what makes backprop efficient — you never need the full, expanded chain rule across all layers at once, just one step at a time, propagated backward. Your own [`Mathematics/README.md` sections 26–29](./Mathematics/README.md) derive exactly this.

In PyTorch, you never hand-write this — `loss.backward()` walks the autograd graph and fills in `.grad` on every parameter automatically. See [`03-pytorch-fundamentals.md`](./03-pytorch-fundamentals.md) for how that graph is built.

### Gradient descent and optimizers

Once every parameter has a gradient, the update rule is:

$$
\theta_{t+1} = \theta_t - \eta \nabla_\theta L
$$

where $\eta$ is the **learning rate**. `ResNet18/train.py` uses `torch.optim.Adam(model.fc.parameters(), lr=1e-3)` — Adam is a smarter version of this update that adapts the effective learning rate per-parameter based on the history of gradients, rather than using one fixed step size for every parameter (details and the SGD/Momentum/Adam/AdamW progression are in your own [`Mathematics/README.md` sections 34–39](./Mathematics/README.md)).

## Technical Details — the complete training step, as code

This is literally what happens inside every training loop in this repo, including `ResNet18/train.py`'s `train_one_epoch`:

```python
optimizer.zero_grad(set_to_none=True)  # clear old gradients — PyTorch accumulates by default
logits = model(images)                 # forward pass
loss = criterion(logits, labels)       # compute the loss
loss.backward()                        # backpropagation: fills in .grad for every parameter
optimizer.step()                       # gradient descent update: theta -= lr * grad (Adam's version of this)
```

**Why `zero_grad()` is not optional:** PyTorch accumulates gradients into `.grad` across multiple `.backward()` calls unless you clear them. Forgetting this line is one of the most common real bugs in PyTorch code — training appears to "work" (loss decreases a little) but the gradients are wrong, mixing information from previous batches into the current update.

## Common Misconceptions

- **"Deeper always means better."** Deeper networks are harder to train (vanishing/exploding gradients) — this is literally why [ResNet's residual connections](../Computer-Vision/03-architectures-resnet18.md) exist; depth without a way to preserve gradient flow often performs *worse*.
- **"Backpropagation and gradient descent are the same thing."** Backprop computes gradients; gradient descent is what you do *with* those gradients (the update rule). They're two different, composable steps.
- **"The loss function and the evaluation metric must be the same thing."** They often aren't — you train with cross-entropy (because it's differentiable) but evaluate with accuracy (because that's what you actually care about, even though it isn't directly differentiable).

## Summary

```text
Input → Forward pass → Prediction → Loss → Backward pass (chain rule) → Gradients → Optimizer step → Updated parameters
```

Repeat this loop over many batches (an **epoch** = one full pass over the training data) until the loss on held-out data stops improving — covered next.

## Next

[`02-training-dynamics-and-regularization.md`](./02-training-dynamics-and-regularization.md).

## Practice

[`../Exercises/deep-learning.md`](../Exercises/deep-learning.md) — foundations section.
