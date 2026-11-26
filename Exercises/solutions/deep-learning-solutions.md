# Deep Learning Exercise Solutions

Corresponds to [`../deep-learning.md`](../deep-learning.md).

## Beginner

**1.** For $z = w_1 x_1 + w_2 x_2 + b$, $a = \text{ReLU}(z)$, $L = (a - y)^2$: $\frac{\partial L}{\partial w_1} = \frac{\partial L}{\partial a} \cdot \frac{\partial a}{\partial z} \cdot \frac{\partial z}{\partial w_1} = 2(a-y) \cdot [z>0] \cdot x_1$. Plug in numbers, then verify:
```python
import torch
w1 = torch.tensor(0.5, requires_grad=True)
# ... build the same computation with torch ops ...
loss.backward()
print(w1.grad)   # should match your hand-computed value
```

**2.**
```python
x = torch.tensor(3.0, requires_grad=True)
y = x**2 + 2*x
y.backward()
print(x.grad)   # 2x + 2 = 8.0 — PyTorch applied the chain rule to x**2 (-> 2x) and 2*x (-> 2) automatically
```

**3.** Swap `torch.optim.Adam(...)` for `torch.optim.SGD(model.parameters(), lr=0.01)` in the training loop and re-run — expect a noisier, slower-converging loss curve than Adam's, consistent with [`../../Deep Learning/01-neural-network-foundations.md`](../../Deep%20Learning/01-neural-network-foundations.md)'s optimizer comparison.

## Intermediate

**4.** `PATIENCE=1` should stop much earlier (the very first epoch without improvement); `PATIENCE=8` should run much longer, tolerating more noisy epochs before stopping — print `best_epoch` and the final epoch reached in both runs to compare directly.

**5.** Add `nn.Dropout(0.5)` between the feature extractor and classifier; compare `(train_acc - val_acc)` before and after — a smaller gap after adding dropout indicates reduced overfitting.

**6.** For input `(1, 3, 32, 32)`: after `Conv2d(3,16,k=3,s=1,p=1)` → `(1,16,32,32)`; after `MaxPool2d(2,2)` → `(1,16,16,16)`; after `Conv2d(16,32,k=3,s=1,p=1)` → `(1,32,16,16)`; after `MaxPool2d(2,2)` → `(1,32,8,8)`; after `Flatten()` → `(1,2048)`; after `Linear(2048,10)` → `(1,10)`.

## Advanced

**7.** Build a from-scratch 2-layer net: `W1 (4x1), b1, W2 (1x4), b2` as NumPy arrays; forward: `z1 = W1@x+b1; a1=relu(z1); z2=W2@a1+b2`; backward: manually apply the chain rule for each weight's gradient; update with `W -= lr * grad`. Confirm loss decreases over iterations on a toy linear-ish dataset.

**8.** Removing `zero_grad()` causes `.grad` to accumulate across batches — the loss curve will typically become erratic or diverge after a few batches, since the optimizer step uses a gradient that's the SUM of this batch's true gradient plus every previous batch's leftover gradient.

**9.** Reimplement the `best_val_loss`/`epochs_without_improvement`/`PATIENCE` logic from `../../ResNet18/train.py` in a standalone function; run both the original and your reimplementation on identical data/seeds and confirm they stop at the same epoch.
