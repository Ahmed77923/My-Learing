# Model Evaluation and Tuning

## Introduction

"My model got 95% accuracy" can mean "my model is excellent" or "my model learned nothing and the dataset is 95% one class" — accuracy alone cannot distinguish these. This file covers the metrics that can, grounded in the exact sklearn functions your own `ResNet18/train.py` already calls (`classification_report`, `confusion_matrix`) and the cross-validation machinery `Sourse/DataCampTask.py` uses (`GridSearchCV`).

## Prerequisites

[`02-classic-algorithms.md`](./02-classic-algorithms.md).

## Core Concepts

### The confusion matrix

For binary classification, every prediction falls into one of four buckets:

| | Predicted Positive | Predicted Negative |
|---|---|---|
| **Actual Positive** | True Positive (TP) | False Negative (FN) |
| **Actual Negative** | False Positive (FP) | True Negative (TN) |

```python
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay

cm = confusion_matrix(test_results["labels"], test_results["predictions"], labels=list(range(NUM_CLASSES)))
ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=CLASS_NAMES).plot(...)
```

This is `ResNet18/train.py` verbatim (extended to 10 classes instead of 2 — the same TP/FP/FN/TN logic generalizes to an N×N grid, one row/column per class). The confusion matrix is the single most informative evaluation artifact for a classifier, because it shows *which* classes get confused with *which others* — a single accuracy number can't tell you that your model confuses "cat" and "dog" specifically, but a glance at the confusion matrix immediately does.

### Precision, recall, and F1

$$
\text{Precision} = \frac{TP}{TP + FP} \qquad \text{Recall} = \frac{TP}{TP + FN} \qquad F_1 = 2 \cdot \frac{\text{Precision} \cdot \text{Recall}}{\text{Precision} + \text{Recall}}
$$

```text
Precision: "Of everything I labeled positive, how much was actually positive?"
           → matters when false positives are costly (e.g., flagging a legitimate transaction as fraud)

Recall:    "Of everything that was actually positive, how much did I catch?"
           → matters when false negatives are costly (e.g., missing an actual disease case)

F1:        harmonic mean of the two — a single number when you care about both roughly equally
```

```python
print(classification_report(
    test_results["labels"], test_results["predictions"],
    labels=list(range(NUM_CLASSES)), target_names=CLASS_NAMES, digits=4, zero_division=0,
))
```

`ResNet18/train.py` prints exactly this `classification_report`, which gives precision/recall/F1 *per class*, not just one overall number — essential for CIFAR-10, since if the model is much worse at "cat" than "truck," a single accuracy figure would hide that entirely.

**Why accuracy alone is dangerous — the exact scenario:** imagine a dataset that's 95% "no disease," 5% "disease." A model that *always* predicts "no disease" scores 95% accuracy while catching exactly zero actual disease cases (recall = 0 on the positive class). This is called the **class imbalance** problem, and it's precisely why medical/fraud/safety-critical systems report precision and recall per class, never accuracy alone.

### Cross-validation (revisited, generalized)

[`02-classic-algorithms.md`](./02-classic-algorithms.md) introduced k-fold cross-validation inside `GridSearchCV`. The general technique, independent of grid search:

```text
Split training data into k folds (commonly k=5)
For each fold i:
    train on the other k-1 folds
    evaluate on fold i
Average the k evaluation scores
```

This uses *every* training example as a validation example exactly once across the k rounds, giving a far more stable estimate of generalization than a single train/validation split — a single split's score can swing noticeably just from which examples happened to land in which half.

### Hyperparameter tuning — grid search and its limits

```python
searcher = GridSearchCV(lr, {'C': [0.001, 0.01, 0.1, 1, 10]})
```

Grid search exhaustively tries every combination in the provided grid. It's simple and guaranteed to find the best combination *within the grid you specified*, but scales poorly: tuning 2 hyperparameters with 5 values each is 25 combinations; 4 hyperparameters with 5 values each is 625. **Random search** (sample random combinations instead of trying all of them) and **Bayesian optimization** (use past results to intelligently pick the next combination to try) are the standard answers to that scaling problem, though neither appears in your current files.

## Technical Details — why `best_params_` isn't automatically the final answer

`searcher.best_params_` reflects the best *average cross-validation* score, which is an estimate, not a guarantee, of test-set performance. The correct final step (which `DataCampTask.py` performs implicitly through `searcher.best_estimator_`) is always: pick hyperparameters using cross-validation on the *training* set only, then get one final, honest number by evaluating on the untouched test set exactly once.

## Common Misconceptions

- **"A model with 99% accuracy is almost certainly good."** Not on an imbalanced dataset — always check the per-class precision/recall before trusting an aggregate accuracy number.
- **"You should tune hyperparameters by checking test-set performance for different values."** That's **test-set leakage** — you'd be implicitly fitting your choice of hyperparameters to the test set, making the final reported number optimistic and dishonest. Tune only against cross-validation or a separate validation set.
- **"Precision and recall can both be maximized simultaneously without trade-off."** They usually trade off against each other (e.g., lowering a classification threshold raises recall but lowers precision) — F1 and precision-recall curves exist specifically to reason about that trade-off.

## Summary

Confusion matrices show *where* a classifier fails; precision/recall/F1 quantify failure modes accuracy alone hides, especially under class imbalance; cross-validation gives an honest, low-variance way to compare models and tune hyperparameters without ever touching the test set until the final check.

## Practice

[`../Exercises/machine-learning.md`](../Exercises/machine-learning.md) — evaluation section.

## Next

[`../Deep Learning/README.md`](../Deep%20Learning/README.md) — these same evaluation ideas (precision/recall/confusion matrices, train/val/test discipline) carry over unchanged once models become neural networks.
