# Machine Learning Foundations and Workflow

## Introduction

### What is machine learning?

Machine learning is writing programs that improve their behavior from data rather than from explicit, hand-written rules. Instead of coding "if pixel pattern looks like X, label it cat," you show the algorithm thousands of labeled examples and it infers a decision rule itself.

### Why does it exist?

Many real problems (classifying images, predicting churn, detecting fraud) have decision boundaries too complex, too high-dimensional, or too poorly understood to hand-code directly, but are statistically learnable from enough examples.

### Where it's used

Your own `Sourse/DataCampTask.py` trains a logistic regression and an SVM on a heart-disease dataset (`heart.csv`) to predict a binary medical outcome — a textbook supervised learning problem.

## Prerequisites

[`../Mathematics-Statistics/README.md`](../Mathematics-Statistics/README.md) (probability and statistics especially), basic Python.

## Core Concepts

### Supervised, unsupervised, and reinforcement learning

```text
Supervised learning:    (X, y) pairs given → learn X → y
                         e.g. DataCampTask.py: patient features → has heart disease (yes/no)

Unsupervised learning:   only X given, no labels → find structure
                         e.g. clustering patients into groups without being told the groups

Reinforcement learning:  an agent takes actions in an environment and learns from reward signals
                         e.g. the agents in ../AI-Agents/README.md, trained to maximize a reward
```

Nearly everything else in this repository is supervised learning: image classification (ResNet18, YOLO), text classification (NLP), next-token prediction (LLMs, which is self-supervised — a special case where labels are generated automatically from the data itself, not hand-annotated).

### Train/test split

```python
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=0)
```

This is `DataCampTask.py` verbatim. The model only ever sees `X_train`/`y_train` during fitting; `X_test`/`y_test` is held back to measure how well it generalizes to data it hasn't memorized. `random_state=0` makes the split reproducible — without fixing it, re-running the script would silently produce a different split and therefore a different reported accuracy, making results impossible to compare across runs.

**Why this matters more than people expect:** reporting accuracy on data the model trained on tells you almost nothing about real-world performance — a sufficiently flexible model can memorize training data perfectly and still fail completely on new data. This is the same train/validation/test discipline covered for neural networks in [`../Deep Learning/02-training-dynamics-and-regularization.md`](../Deep%20Learning/02-training-dynamics-and-regularization.md).

### The standard sklearn workflow

Every sklearn model, regardless of algorithm, follows the same four-step contract:

```python
model = SomeEstimator(hyperparameters...)   # 1. instantiate, choosing hyperparameters
model.fit(X_train, y_train)                 # 2. fit — learn parameters from training data
predictions = model.predict(X_test)         # 3. predict — apply the learned model to new data
model.score(X_test, y_test)                 # 4. score — evaluate, usually accuracy by default
```

`DataCampTask.py` follows this exactly: `lr = LogisticRegression(...)`, then wraps it in `GridSearchCV(lr, ...)` which itself exposes the same `.fit()`/`.predict()` interface — this consistent API is why sklearn models are easy to swap for one another with minimal code changes, and why [`03-model-evaluation-and-tuning.md`](./03-model-evaluation-and-tuning.md)'s `GridSearchCV` can wrap *any* estimator generically.

### Features and the data matrix

```python
X = data.drop('target', axis=1)
y = data['target']
```

$X$ is conventionally an $(n\_samples, n\_features)$ matrix; $y$ is the target/label vector. Every row of $X$ is one example; every column is one measured attribute of that example. This shape convention is the same spirit as the `(N, C, H, W)` tensor convention in [`../Deep Learning/03-pytorch-fundamentals.md`](../Deep%20Learning/03-pytorch-fundamentals.md) — know what each axis represents, always.

## Technical Details — bias/variance, the concept underneath "generalization"

A model's test error can be decomposed conceptually into:

```text
Total error ≈ Bias² + Variance + Irreducible noise

High bias (underfitting):   model too simple to capture the true pattern
High variance (overfitting): model fits training-set noise, not just signal
```

This is the same underfitting/overfitting idea from [`../Deep Learning/02-training-dynamics-and-regularization.md`](../Deep%20Learning/02-training-dynamics-and-regularization.md), stated in its original statistical-learning-theory form. Regularization (L1/L2, covered next in [`02-classic-algorithms.md`](./02-classic-algorithms.md)) is a direct tool for trading a little bias for a lot less variance.

## Common Misconceptions

- **"A higher training accuracy always means a better model."** It can mean the opposite — see overfitting above.
- **"Machine learning always means neural networks."** Logistic regression, SVMs, decision trees, and k-means are all machine learning with no neural network in sight — your own `DataCampTask.py` never imports PyTorch.
- **"`random_state` doesn't matter if your code is 'correct'."** Without it, you can't tell whether a change actually improved the model or you just got a luckier split.

## Summary

ML is learning a function from labeled (or unlabeled, or reward-based) data; the sklearn workflow (instantiate → fit → predict → score) is the practical contract nearly every classical model follows; train/test splitting is how you honestly measure whether that function generalizes.

## Next

[`02-classic-algorithms.md`](./02-classic-algorithms.md) — the specific algorithms your `DataCampTask.py` actually uses.

## Practice

[`../Exercises/machine-learning.md`](../Exercises/machine-learning.md).
