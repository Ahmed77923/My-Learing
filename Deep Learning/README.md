# Deep Learning

**Status: repo-grounded.** This folder already contained your own `Mathematics/` deep-dive (`Mathematics/README.md`, `Mathematics/info.ipynb`). The files added here build the neural-network layer on top of that math, grounded in your `Sourse/PyTorch.ipynb` and `Sourse/CNN.ipynb` work.

## What's here

| File | Covers | Grounded in |
|---|---|---|
| [`Mathematics/README.md`](./Mathematics/README.md) | **Your own work** — linear algebra, calculus, probability, statistics, optimization, all explicitly connected to where they appear in a neural network | Your original, unedited notes |
| [`01-neural-network-foundations.md`](./01-neural-network-foundations.md) | Neurons, layers, weights/biases, forward propagation, loss functions, backpropagation, gradient descent, optimizers | `Deep Learning/Mathematics/README.md` sections 25–39, 56–63 |
| [`02-training-dynamics-and-regularization.md`](./02-training-dynamics-and-regularization.md) | Learning rate, batch size, epochs, overfitting/underfitting, regularization, dropout, batch normalization, train/validation split | `ResNet18/train.py` (early stopping, train/val split, LR, batch size all set explicitly there) |
| [`03-pytorch-fundamentals.md`](./03-pytorch-fundamentals.md) | Tensors, autograd, `nn.Module`, training loops, `Dataset`/`DataLoader` | `Sourse/PyTorch.ipynb` (41 cells) and `Sourse/CNN.ipynb` |

## Why this sits between Machine-Learning and everything applied

Deep learning is a specific family of machine learning models (models built from layers of differentiable functions, trained by gradient descent via backpropagation). Once you're through this folder, two branches open up: [`../Computer-Vision/`](../Computer-Vision/README.md) (CNNs, ResNet18, YOLO) and [`../NLP/`](../NLP/README.md) → [`../LLMs/`](../LLMs/README.md) (RNNs, transformers). Both branches assume everything in this folder.

## Prerequisites

[`../Machine-Learning/README.md`](../Machine-Learning/README.md), linear algebra and calculus from [`../Mathematics-Statistics/README.md`](../Mathematics-Statistics/README.md) (or `Mathematics/README.md` in this folder, which covers the same ground scoped specifically to DL).

## Practice

[`../Exercises/deep-learning.md`](../Exercises/deep-learning.md). Projects: [`../Projects/01-cv-resnet18-cifar10.md`](../Projects/01-cv-resnet18-cifar10.md).
