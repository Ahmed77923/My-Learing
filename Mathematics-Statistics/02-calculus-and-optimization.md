# Calculus and Optimization

## Introduction

This file condenses derivatives through gradient descent variants at a general ML level. Your own [`../Deep Learning/Mathematics/README.md`](../Deep%20Learning/Mathematics/README.md) sections 22–39 cover the same ground in more depth, specifically connected to backpropagation — read that for the full treatment; this file is the standalone, general-purpose version.

## Prerequisites

[`01-linear-algebra.md`](./01-linear-algebra.md) is helpful but not required for this file specifically.

## Core Concepts

### Derivatives and limits

A derivative measures instantaneous rate of change, formally defined as a limit:

$$
f'(x) = \lim_{h \to 0} \frac{f(x+h) - f(x)}{h}
$$

This limit definition is where the derivative's intuitive meaning ("slope of the tangent line") comes from — you're looking at the slope between two points on the function that get infinitely close together.

### The chain rule — the single most load-bearing rule in all of ML

$$
\frac{d}{dx}f(g(x)) = f'(g(x)) \cdot g'(x)
$$

Every backpropagation computation across this entire repository — [`../Deep Learning/01-neural-network-foundations.md`](../Deep%20Learning/01-neural-network-foundations.md), [`../NLP/06-transformers-for-nlp.md`](../NLP/06-transformers-for-nlp.md)'s attention, [`../LLMs/02-transformer-architecture.md`](../LLMs/02-transformer-architecture.md) — is the chain rule applied repeatedly across a deep computational graph. There is no separate "backpropagation algorithm" distinct from the chain rule; backpropagation *is* the chain rule, applied systematically and efficiently.

### Gradients — the multivariable generalization

$$
\nabla f = \left[\frac{\partial f}{\partial x_1}, \frac{\partial f}{\partial x_2}, \ldots, \frac{\partial f}{\partial x_n}\right]
$$

The gradient is a vector pointing in the direction of steepest *increase* of a function at a given point. Every parameter update across every model in this repository moves *against* this direction — down the slope, toward lower loss.

### Gradient descent and its variants

$$
\theta_{t+1} = \theta_t - \eta \nabla_\theta L
$$

```text
Batch gradient descent:       compute the gradient using the ENTIRE dataset per update.
                              Accurate gradient, but slow and memory-heavy for large datasets.

Stochastic gradient descent:  compute the gradient using ONE example per update.
                              Fast, noisy — the noise can actually help escape shallow local
                              minima, but convergence is less smooth.

Mini-batch gradient descent:  compute the gradient using a small BATCH per update (the standard
                              in practice — see ../Deep Learning/02-training-dynamics-and-
                              regularization.md's BATCH_SIZE discussion in ResNet18/train.py).
                              Balances gradient accuracy against update speed.
```

### Momentum, Adam, AdamW — brief recap

Fully covered in your own [`../Deep Learning/Mathematics/README.md` sections 36–38](../Deep%20Learning/Mathematics/README.md): momentum accumulates a running average of past gradients to smooth out noisy updates and accelerate movement in consistent directions; Adam adapts the effective learning rate per-parameter using estimates of both the gradient's mean and its variance; AdamW correctly separates weight-decay regularization from Adam's adaptive update, which naive "Adam + L2 penalty" does not do correctly.

### Convexity, local minima, and why it matters for ML specifically

```text
Convex function:     any local minimum IS the global minimum — optimization is "easy" in the
                     sense that gradient descent is guaranteed to find the true best solution
                     (this is true for plain linear/logistic regression's loss surface).

Non-convex function: can have multiple local minima and saddle points — gradient descent can get
                     stuck somewhere that's locally but not globally optimal. Deep neural network
                     loss surfaces are generally non-convex.
```

In practice, for large, over-parameterized neural networks, research has found that most local minima found by gradient descent tend to generalize comparably well in practice — non-convexity is a real theoretical concern but empirically less catastrophic for large modern networks than the theory alone might suggest.

## Technical Details — why this is "the same math" across the whole repository

The *identical* update rule $\theta_{t+1} = \theta_t - \eta \nabla_\theta L$ trains: `Sourse/DataCampTask.py`'s logistic regression (via `liblinear`'s internal optimizer), `ResNet18/train.py`'s `torch.optim.Adam`, and — conceptually — the pretraining of every LLM in [`../LLMs/04-pretraining-finetuning-and-alignment.md`](../LLMs/04-pretraining-finetuning-and-alignment.md). Only the loss function $L$, the model producing predictions, and the specific optimizer variant differ; the core "move parameters opposite the gradient" idea is constant across every piece of ML in this entire repository.

## Common Misconceptions

- **"A non-convex loss surface means gradient descent can't work at all."** It means there's no *guarantee* of finding the global minimum — in practice, gradient descent (with good optimizers, initialization, and regularization) works extremely well on highly non-convex deep learning loss surfaces.
- **"Stochastic gradient descent is strictly worse than batch gradient descent because it's noisier."** The noise is sometimes a genuine benefit — it can help escape shallow local minima/saddle points that full-batch gradient descent would get stuck in.

## Summary

The chain rule is the single mathematical fact underlying all of backpropagation; gradient descent (in its batch/stochastic/mini-batch forms, with momentum/Adam/AdamW refinements) is the near-universal optimization procedure across classical ML and deep learning alike; convexity determines whether gradient descent is theoretically guaranteed to find the global optimum, though deep learning works well in practice despite usually lacking that guarantee.

## Next

[`03-probability.md`](./03-probability.md).

## Practice

[`../Exercises/mathematics-statistics.md`](../Exercises/mathematics-statistics.md).
