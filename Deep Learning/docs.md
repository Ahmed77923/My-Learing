# Deep Learning

Neural networks: how they compute, how they learn, and how to build/train them in PyTorch — starting from a from-scratch NumPy implementation before any framework abstraction.

## Theory

- [01 — Neural Network Foundations](./01-neural-network-foundations.md)
- [02 — Training Dynamics and Regularization](./02-training-dynamics-and-regularization.md)
- [03 — PyTorch Fundamentals](./03-pytorch-fundamentals.md)
- [Mathematics notes](./Mathematics/README.md) — supporting math (chain rule, basic stats) with a scratch notebook at [`Mathematics/info.ipynb`](./Mathematics/info.ipynb)

## Practical Implementation

- [Neural Network From Scratch (NumPy)](./neural_network_from_scratch.ipynb) — forward pass, manual backprop, training loop, decision boundary, no framework
- [PyTorch Fundamentals](./pytorch_fundamentals.ipynb) — tensors, autograd, `nn.Linear`, training loops, `Dataset`/`DataLoader`, MNIST, California Housing (expanded from your original [`../Sourse/PyTorch.ipynb`](../Sourse/PyTorch.ipynb), which stays untouched)
- [Training Dynamics and Regularization](./training_dynamics_and_regularization.ipynb) — overfitting, dropout, weight decay, saving/loading model state
- [Project: Digit Classifier](./projects/digit_classifier_project.ipynb) — end-to-end MLP on `sklearn.datasets.load_digits`

## Exercises

- [Deep Learning Exercises](../Exercises/deep-learning.md)
- [Deep Learning Solutions](../Exercises/solutions/deep-learning-solutions.md)

## Related original work

- [`../Sourse/PyTorch.ipynb`](../Sourse/PyTorch.ipynb) — your original PyTorch practice notebook (untouched; copied and expanded above)
- [`../Sourse/CNN.ipynb`](../Sourse/CNN.ipynb) — CNN training on CIFAR-10, covered in depth in [Computer-Vision](../Computer-Vision/docs.md)
