# The Python Data Stack: NumPy, Pandas, Matplotlib/Seaborn, scikit-learn

## Introduction

This is the specific library stack every notebook in this repository actually runs on. Knowing each library's role — and where one hands off to the next — is as important as knowing any single library's API in depth.

## Prerequisites

[`01-fundamentals.md`](./01-fundamentals.md) through [`03-advanced-concurrency-and-performance.md`](./03-advanced-concurrency-and-performance.md).

## Core Concepts

### NumPy — the foundation everything else sits on

```python
import numpy as np

a = np.array([[1, 2], [3, 4]])
a.shape           # (2, 2)
a @ a             # matrix multiplication
a.mean(axis=0)    # mean down each column
```

NumPy's `ndarray` is the ancestor of PyTorch's `tensor` ([`../Deep Learning/03-pytorch-fundamentals.md`](../Deep%20Learning/03-pytorch-fundamentals.md)) — same shape conventions, same broadcasting rules ([`../Deep Learning/Mathematics/README.md` section 68](../Deep%20Learning/Mathematics/README.md)), no autograd or GPU support. Your own `Sourse/pandes.py` uses `scipy.stats` (built on NumPy) directly for probability distributions — NumPy/SciPy is where you'd reach for numerical work that doesn't need a learned model at all.

### Pandas — tabular data

```python
import pandas as pd

df = pd.read_csv("YOLO/yolo-webcam/outputs/detections.csv")
df.groupby("class_name")["confidence"].mean()
df[df["confidence"] > 0.8]
```

This is directly usable on your own real `YOLO/yolo-webcam/outputs/detections.csv` file, and it's exactly the shape of analysis your own `YOLO/yolo-webcam/anaysis/note.ipynb` performs (`class_analysis = (...)`, grouping and summarizing detection data). Pandas' `.groupby()` is the in-Python equivalent of SQL's `GROUP BY` ([`../SQL/02-joins-and-aggregation.md`](../SQL/02-joins-and-aggregation.md)) — same conceptual operation, different tool, and `mlflow.search_runs()` ([`../MLOps/02-experiment-tracking-with-mlflow.md`](../MLOps/02-experiment-tracking-with-mlflow.md)) deliberately returns a pandas DataFrame specifically so these same filtering/grouping tools work on experiment data too.

### Matplotlib and Seaborn — visualization

```python
import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(steps, loss)
ax.set_title("Training Loss")
fig.savefig("loss_curve.png", dpi=150)
```

This is your own `mlflow/mlflow_master_learning_notebook.ipynb`'s figure-logging cell, and the same library `ResNet18/train.py` uses for its confusion matrix (`ConfusionMatrixDisplay(...).plot(...)`, [`../Machine-Learning/03-model-evaluation-and-tuning.md`](../Machine-Learning/03-model-evaluation-and-tuning.md)). Seaborn is built on top of Matplotlib, trading some low-level control for better statistical-plot defaults (e.g. `sns.heatmap()` for a correlation matrix, `sns.boxplot()` for distribution comparisons) — reach for plain Matplotlib when you need precise control, Seaborn when a standard statistical chart type covers what you need faster.

### scikit-learn — where it all connects

Every classic ML concept in [`../Machine-Learning/README.md`](../Machine-Learning/README.md) is implemented via scikit-learn, which itself takes NumPy arrays or pandas DataFrames as input directly:

```python
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression

X = df.drop("target", axis=1).values   # pandas -> NumPy, implicitly
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)
model = LogisticRegression().fit(X_train, y_train)
```

This is the exact chain your own `Sourse/DataCampTask.py` runs: `pandas.read_csv` → NumPy arrays under the hood → `sklearn.model_selection.train_test_split` → `sklearn.linear_model.LogisticRegression`.

## Technical Details — the complete data stack, as one pipeline

```text
Raw data (CSV, images, SQL query result)
      │
      ▼  pd.read_csv / pd.read_sql (bridges SQL — ../SQL/ — into Python)
Pandas DataFrame  — clean, filter, groupby, feature engineer
      │
      ▼  .values, or sklearn/PyTorch accepting DataFrames/Series directly
NumPy array / PyTorch tensor
      │
      ▼
scikit-learn model  OR  PyTorch model (../Deep Learning/)
      │
      ▼
Matplotlib/Seaborn — visualize results, confusion matrices, loss curves
```

Every notebook in this repository is some instance of this exact pipeline — recognizing it as one repeating shape, rather than memorizing each library in isolation, is the fastest way to get comfortable moving between them.

## Common Misconceptions

- **"Pandas and NumPy are redundant — just pick one."** Pandas is built on NumPy and adds labeled axes, heterogeneous column types, and SQL-like operations (`groupby`, `merge`) that raw NumPy arrays don't have — they serve different layers of the same pipeline, not competing choices.
- **"Seaborn is a completely separate plotting library from Matplotlib."** It's a layer on top of Matplotlib — every Seaborn plot can be further customized with raw Matplotlib calls (`ax.set_xlabel(...)`, etc.), because under the hood it IS Matplotlib.
- **"scikit-learn and PyTorch solve the same problems."** scikit-learn targets classical ML ([`../Machine-Learning/`](../Machine-Learning/README.md)); PyTorch targets deep learning ([`../Deep Learning/`](../Deep%20Learning/README.md)) — overlapping ecosystem position, genuinely different model families underneath.

## Summary

NumPy is the numerical foundation; Pandas adds labeled, SQL-like tabular operations on top of it; Matplotlib/Seaborn visualize whatever you've computed; scikit-learn is where classical ML models consume all of the above. This is the one pipeline shape repeating across nearly every notebook in this repository.

## Practice

[`../Exercises/python.md`](../Exercises/python.md) — data stack section.
