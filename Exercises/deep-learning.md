# Deep Learning Exercises

Solutions: [`solutions/deep-learning-solutions.md`](./solutions/deep-learning-solutions.md).

## Beginner

1. By hand (paper, or a plain Python script with no autograd), compute the forward pass of a 2-layer network with made-up small numbers, then compute the gradient of a simple loss with respect to one weight using the chain rule — then verify your by-hand answer against PyTorch's `autograd`.
2. Create a `torch.tensor` with `requires_grad=True`, apply a few operations, call `.backward()`, and print `.grad` — explain in a comment what operation PyTorch is doing internally to produce that number.
3. Train `../Sourse/app.py`'s `SimpleCNN` for 5 additional epochs with a DIFFERENT optimizer (try plain SGD instead of Adam) and compare the loss curve.

## Intermediate

4. Modify `../ResNet18/train.py`'s `PATIENCE` value (try 1 and 8) and observe how early stopping behavior changes — report at which epoch training stopped in each case.
5. Add dropout to `Sourse/app.py`'s `SimpleCNN` architecture and compare train vs. validation accuracy gap before and after — did it reduce overfitting?
6. Trace the tensor shape through `Sourse/app.py`'s `SimpleCNN` by hand (on paper) for a `(1, 3, 32, 32)` input, then add `print(x.shape)` statements inside `forward()` to confirm your by-hand trace was correct.

## Advanced

7. Implement a minimal 2-layer feedforward network's forward AND backward pass using ONLY NumPy (no PyTorch autograd) — train it on a tiny toy dataset and confirm the loss decreases.
8. Deliberately remove the `optimizer.zero_grad()` call from a training loop and observe what happens to the loss curve — explain why, referencing gradient accumulation.
9. Implement early stopping from scratch (no library) matching `../ResNet18/train.py`'s logic (best validation loss tracking, patience counter), and verify it against the original by running both on the same data and confirming they stop at the same epoch.
