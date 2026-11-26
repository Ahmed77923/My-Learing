# Classic Algorithms: Logistic Regression, Regularization, and SVMs

**Status: repo-grounded**, directly from [`../Sourse/DataCampTask.py`](../Sourse/DataCampTask.py).

## Introduction

Before deep learning, these are the workhorses of applied machine learning, and they're still the right default for small/medium tabular datasets — faster to train, easier to interpret, and often just as accurate as a neural network on data like `heart.csv`.

## Prerequisites

[`01-foundations-and-workflow.md`](./01-foundations-and-workflow.md).

## Core Concepts

### Logistic Regression

Despite the name, logistic regression is a **classification** algorithm. It computes a linear score, then squashes it through the sigmoid function into a probability:

$$
p = \sigma(w \cdot x + b) = \frac{1}{1 + e^{-(w \cdot x + b)}}
$$

```python
lr = LogisticRegression(solver='liblinear', penalty="l1")
```

This is `DataCampTask.py`'s model. `liblinear` is the optimization algorithm used internally to fit $w$ and $b$; it's required here specifically because it's one of the few sklearn solvers that supports L1 penalties.

### L1 vs. L2 regularization — why it matters which one you pick

Both penalize large weights by adding a term to the loss being minimized:

$$
\text{L1: } L + \lambda \sum_i |w_i| \qquad \text{L2: } L + \lambda \sum_i w_i^2
$$

The practical difference: **L1 pushes many weights exactly to zero** (sparse solutions — effectively performing feature selection as a side effect of training), while **L2 shrinks weights toward zero but rarely to exactly zero** (keeps all features, just dampened). `DataCampTask.py` exploits this directly:

```python
best_lr = searcher.best_estimator_
coefs = best_lr.coef_
print("Number of selected features:", np.count_nonzero(coefs))
```

Counting *nonzero* coefficients only makes sense because L1 was used — this line would be meaningless (every coefficient would be some tiny nonzero number) with L2.

### `GridSearchCV` — choosing the regularization strength

```python
searcher = GridSearchCV(lr, {'C': [0.001, 0.01, 0.1, 1, 10]})
searcher.fit(X_train, y_train)
print("Best CV params", searcher.best_params_)
```

`C` is the *inverse* of regularization strength ($C = 1/\lambda$) — small `C` means strong regularization (more weights pushed to zero), large `C` means weak regularization (closer to unregularized logistic regression). `GridSearchCV` doesn't just try each value on the training set once — it performs **k-fold cross-validation** internally for every candidate value: split the training data into k folds, train on k−1, validate on the held-out fold, rotate, average. This gives a far more reliable estimate of which `C` generalizes best than a single train/validation split would, because every fold gets a turn as the validation set.

**Common misconception:** `GridSearchCV` does not look at the test set at all during this search — `X_test`/`y_test` stays completely untouched until the very end, exactly like [`01-foundations-and-workflow.md`](./01-foundations-and-workflow.md)'s point about honest evaluation.

### One-vs-Rest vs. Softmax (multinomial) for multi-class problems

Logistic regression is naturally binary (two classes). `DataCampTask.py` compares two ways of extending it to multiple classes:

```python
lr_ovr = LogisticRegression(multi_class='ovr')
lr_mn = LogisticRegression(multi_class='multinomial')
```

```text
One-vs-Rest (OVR):     train K separate binary classifiers, one per class
                        ("is it class 1 vs. everything else?", "is it class 2 vs. everything else?", ...)
                        then pick the class whose classifier is most confident

Softmax/Multinomial:   train ONE model that directly outputs a probability distribution
                        over all K classes simultaneously, via the softmax function
                        (the exact same softmax from ../Deep Learning/01-neural-network-foundations.md)
```

OVR is simpler and scales to any binary classifier, but its per-class probabilities aren't guaranteed to be mutually consistent (they don't have to sum to 1 across classifiers, since each was trained independently). Softmax regression produces one coherent joint distribution by construction. This exact same OVR-vs-softmax distinction reappears, unchanged, as the output layer choice in neural network multi-class classifiers — it isn't logistic-regression-specific.

### Support Vector Machines (SVM)

```python
svm = SVC(kernel="linear")
svm.fit(X, y)
```

An SVM finds the decision boundary (hyperplane) that maximizes the **margin** — the distance to the nearest training points of each class, called **support vectors**. `DataCampTask.py` demonstrates exactly why they're called that:

```python
X_small = X[svm.support_]
y_small = y[svm.support_]
svm_small = SVC(kernel="linear")
svm_small.fit(X_small, y_small)
```

Retraining on *only* the support vectors produces the same decision boundary as training on the full dataset — because every other point was already correctly classified with margin to spare, and removing them doesn't change where the maximum-margin boundary sits. This is the core insight behind SVMs: most training points are irrelevant to the final decision boundary once it's found; only the closest, "hardest" points on each side actually determine it.

**The kernel trick (why `kernel="linear"` is a choice, not the only option):** a linear kernel can only separate classes with a straight line/hyperplane. Non-linear kernels (`"rbf"`, `"poly"`) implicitly map data into a higher-dimensional space where a straight-line separator in that space corresponds to a curved boundary in the original space — without ever explicitly computing the high-dimensional coordinates, which is what makes the trick computationally feasible.

## Common Misconceptions

- **"Logistic regression is linear, so it can't be very good."** On tabular, roughly-linearly-separable problems it's often competitive with much more complex models, and vastly more interpretable (you can literally read off each feature's coefficient as its learned importance/direction).
- **"SVMs need all the training data to make predictions."** Only the support vectors matter at prediction time — `DataCampTask.py` demonstrates this directly by retraining on the reduced set and getting the same boundary.
- **"OVR and softmax always give similar results."** They can diverge meaningfully when classes overlap, since OVR's independent per-class decisions don't enforce the same global consistency softmax does.

## Summary

Logistic regression + regularization is your default, interpretable baseline; L1 vs. L2 is a sparsity-vs-shrinkage choice; OVR vs. softmax is how you extend binary classifiers to multi-class; SVMs find the maximum-margin boundary using only the hardest-to-classify points.

## Next

[`03-model-evaluation-and-tuning.md`](./03-model-evaluation-and-tuning.md) — how to actually judge whether any of these models are good, beyond raw accuracy.

## Practice

[`../Exercises/machine-learning.md`](../Exercises/machine-learning.md).
