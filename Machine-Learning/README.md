# Machine Learning

**Status: repo-grounded.** Built from your own [`../Sourse/DataCampTask.py`](../Sourse/DataCampTask.py) (L1-regularized logistic regression, `GridSearchCV`, multi-class classification, SVM) and [`../Sourse/pandes.py`](../Sourse/pandes.py) (probability distributions applied to business scenarios).

## What's here

| File | Covers | Grounded in |
|---|---|---|
| [`01-foundations-and-workflow.md`](./01-foundations-and-workflow.md) | Supervised/unsupervised/reinforcement learning, train/test split, the end-to-end sklearn workflow | `DataCampTask.py`'s `train_test_split` + `GridSearchCV` pipeline |
| [`02-classic-algorithms.md`](./02-classic-algorithms.md) | Logistic regression, L1/L2 regularization, one-vs-rest vs. softmax multinomial classification, Support Vector Machines | `DataCampTask.py` in full |
| [`03-model-evaluation-and-tuning.md`](./03-model-evaluation-and-tuning.md) | Precision, recall, F1, confusion matrix, cross-validation, hyperparameter tuning | `DataCampTask.py`'s `GridSearchCV`, `ResNet18/train.py`'s `classification_report`/`confusion_matrix` (same sklearn functions, different model family) |

## Why this comes after Mathematics-Statistics and before Deep Learning

Machine learning is the general discipline of learning patterns from data; deep learning (next stage) is one specific, powerful family within it (models built from differentiable, layered functions trained by gradient descent). Everything in [`../Deep Learning/`](../Deep%20Learning/README.md) is machine learning, but not everything here involves a neural network — logistic regression and SVMs, the two models your own `DataCampTask.py` actually uses, don't.

## Prerequisites

Python, linear algebra, probability/statistics. See [`../00_Roadmap/prerequisite-map.md`](../00_Roadmap/prerequisite-map.md).

## Practice

[`../Exercises/machine-learning.md`](../Exercises/machine-learning.md).
