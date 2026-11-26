# Training Dynamics and Regularization

## Introduction

Knowing the training loop mechanics ([`01`](./01-neural-network-foundations.md)) isn't enough — you also need to control *how* training proceeds: how big a step to take (learning rate), how much data to look at before each step (batch size), how many passes over the data (epochs), and how to stop the model from simply memorizing the training set (regularization). `ResNet18/train.py` sets all of these explicitly, which makes it a good concrete reference for this entire document.

## Prerequisites

[`01-neural-network-foundations.md`](./01-neural-network-foundations.md).

## Core Concepts

### Learning rate

The learning rate $\eta$ scales the gradient step: $\theta_{t+1} = \theta_t - \eta \nabla_\theta L$. `ResNet18/train.py` sets `LEARNING_RATE = 1e-3`.

```text
Too small  → training crawls, may need far more epochs than you have patience for
Too large  → loss oscillates or diverges outright (can jump past the minimum repeatedly)
Just right → steady, fairly smooth decrease in loss
```

**Why it matters more than almost any other hyperparameter:** a good architecture with a bad learning rate trains worse than a mediocre architecture with a good one. If you only have time to tune one thing, tune this first.

### Batch size

`ResNet18/train.py` sets `BATCH_SIZE = 64`. Instead of computing the gradient on the *entire* training set (expensive, and classically called **batch gradient descent**) or on a *single* example at a time (noisy, called **stochastic gradient descent**, SGD), modern training uses **mini-batch gradient descent**: compute the gradient as an average over a small batch, update, move to the next batch.

```text
Small batch  → noisier gradient estimates, can act as implicit regularization, less GPU memory
Large batch  → smoother gradient estimates, more GPU memory, often needs a scaled-up learning rate
```

### Epochs

One **epoch** = one full pass through the training dataset. `ResNet18/train.py` sets `NUM_EPOCHS = 15` but doesn't necessarily run all 15 — it also implements **early stopping** (next section), because more epochs is not automatically better past a certain point.

### Overfitting and underfitting

```text
Underfitting: training loss is high AND validation loss is high
              → model is too simple, or hasn't trained long enough, to capture the pattern

Good fit:     training loss is low AND validation loss is low (and close to training loss)

Overfitting:  training loss is low BUT validation loss is high (or rising)
              → model has started memorizing training-set noise/specifics
                instead of learning the general pattern
```

The reason you track **both** train and validation loss (not just train loss) is precisely to detect this gap. `ResNet18/train.py` builds a dedicated validation split (`train_indices = indices[:45000]`, `val_indices = indices[45000:]`) specifically so it can watch for this divergence during training, not just measure final accuracy once at the end.

### Early stopping

```python
if val_loss < best_val_loss:
    best_val_loss = val_loss
    epochs_without_improvement = 0
    # ... save checkpoint ...
else:
    epochs_without_improvement += 1

if epochs_without_improvement >= PATIENCE:
    print("Early stopping triggered.")
    break
```

This is `ResNet18/train.py` almost verbatim. **Patience** (`PATIENCE = 4`) is how many consecutive epochs of no validation improvement you tolerate before stopping — this directly fights overfitting, because it stops training at (approximately) the point where the model starts memorizing instead of generalizing, rather than training for a fixed number of epochs regardless of what the validation curve is doing.

### Regularization

Regularization is any technique that trades a small amount of training-set fit for better generalization — deliberately *stopping* the model from fitting the training data perfectly.

- **L1/L2 weight penalties**: add $\lambda \sum |\theta|$ (L1) or $\lambda \sum \theta^2$ (L2) to the loss, discouraging large weights. (Your `Sourse/DataCampTask.py` uses L1-regularized logistic regression in a classical ML context — same idea, different model family. See [`../Machine-Learning/02-classic-algorithms.md`](../Machine-Learning/02-classic-algorithms.md).)
- **Early stopping** (above) is itself a form of regularization.
- **Data augmentation**: `ResNet18/train.py`'s `train_transform` applies `RandomHorizontalFlip` and `RandomCrop` — these manufacture new, slightly different training examples from existing ones, making it harder for the model to memorize exact pixel values.
- **Dropout**: randomly zeroes out a fraction of neurons' activations *during training only* (never at inference). This forces the network to not rely on any single neuron too heavily, since that neuron might be absent on any given training step — in effect, training an implicit ensemble of sub-networks that share weights.
- **Batch normalization**: normalizes each layer's activations (per mini-batch) to roughly zero mean, unit variance, then lets the network learn a scale and shift on top. `ResNet18`'s `BasicBlock` uses `nn.BatchNorm2d` after every convolution (see [`../Computer-Vision/03-architectures-resnet18.md`](../Computer-Vision/03-architectures-resnet18.md)). Its primary benefit is stabilizing and speeding up training by keeping activations in a well-behaved range as they flow through many layers — it has a mild regularizing side-effect too, but that isn't its main purpose.

### Train/validation/test — why three splits, not two

```text
Train      → the only data the optimizer ever sees gradients from
Validation → used to make decisions DURING development (early stopping, hyperparameter choice)
Test       → touched exactly once, at the very end, to report a final, honest number
```

`ResNet18/train.py` builds all three (`train_loader`, `val_loader`, `test_loader`) and is careful to evaluate on `test_loader` only *after* early stopping has already been decided using `val_loader` — if you used the test set to make early-stopping decisions, your final test accuracy would be optimistically biased, because you'd have implicitly tuned the stopping point to that specific test set.

## Common Misconceptions

- **"Validation loss going up a little bit means stop immediately."** A single noisy epoch isn't a trend — that's exactly why `PATIENCE` exists, to tolerate a few epochs of noise before concluding real overfitting has started.
- **"Dropout and batch norm do the same thing."** Dropout fights overfitting by injecting noise; batch norm mainly stabilizes training dynamics. They're often used together, not as substitutes for each other.
- **"A bigger batch size always trains faster."** It trains faster per epoch (better hardware utilization) but may need more epochs or a different learning rate to reach the same final accuracy — "faster per step" isn't the same as "faster to a good result."

## Summary

Learning rate and batch size control *how* you step through the loss landscape; epochs and early stopping control *how long* you walk; regularization (augmentation, dropout, batch norm, weight penalties) controls whether the model generalizes once it gets there.

## Next

[`03-pytorch-fundamentals.md`](./03-pytorch-fundamentals.md) — the actual PyTorch mechanics (tensors, autograd, `nn.Module`) behind everything described in this file and [`01`](./01-neural-network-foundations.md).

## Practice

[`../Exercises/deep-learning.md`](../Exercises/deep-learning.md).
