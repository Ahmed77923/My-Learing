# Feature Engineering and Data Visualization

## Introduction

Raw columns are rarely the best representation for either human understanding or a model's actual performance. **Feature engineering** transforms raw data into more useful inputs; **visualization** is how a human actually perceives patterns that a table of numbers hides.

## Prerequisites

[`01-data-cleaning-and-eda.md`](./01-data-cleaning-and-eda.md).

## Core Concepts

### Feature engineering

```python
df["box_area"] = (df["x2"] - df["x1"]) * (df["y2"] - df["y1"])      # derived from raw columns
df["is_small_object"] = df["box_area"] < df["box_area"].quantile(0.25)
df["hour"] = pd.to_datetime(df["timestamp"]).dt.hour                 # extract a useful component
```

Notice `df["box_area"]` and `df["center_x"]`/`df["center_y"]` are already present in your own `YOLO/yolo-webcam/main.py` output — your own code already performs feature engineering by computing `box_width`, `box_height`, `center_x`, `center_y` from the raw `x1, y1, x2, y2` coordinates, specifically because "box area" or "box center" are more directly useful for downstream analysis than four raw corner coordinates are.

**Encoding categorical variables for a model** (building toward [`../Machine-Learning/README.md`](../Machine-Learning/README.md)):

```python
pd.get_dummies(df["class_name"])     # one-hot encoding: one binary column per category
df["class_name"].astype("category").cat.codes   # label encoding: one integer per category
```

**Why the choice between these two matters:** one-hot encoding doesn't impose any false ordering between categories (no category is treated as "larger" than another); label encoding does impose an arbitrary numeric order, which can mislead a model that interprets numeric distance as meaningful (e.g. a linear model would treat category `2` as "between" categories `1` and `3`, which is meaningless for an unordered category like `class_name`). Tree-based models are generally more robust to this than linear models, but the distinction is worth knowing regardless of model choice.

### Scaling and normalization

```python
from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)   # mean 0, std 1 per feature — the standardization from
                                       # ../Mathematics-Statistics/04-statistics-and-hypothesis-testing.md
```

This matters directly for models sensitive to feature *scale* (distance-based models like SVMs, [`../Machine-Learning/02-classic-algorithms.md`](../Machine-Learning/02-classic-algorithms.md); gradient-descent-trained models in general) — a feature ranging 0–1,000,000 would dominate a feature ranging 0–1 in any distance or gradient calculation purely due to scale, not actual importance, unless both are brought to comparable ranges first.

### Data visualization — matching chart type to the question

```text
Distribution of ONE variable:        histogram, box plot
Relationship between TWO numeric:    scatter plot
Comparison across categories:        bar chart
Change over time:                    line chart
Correlation across MANY variables:   heatmap
```

```python
import matplotlib.pyplot as plt
import seaborn as sns

sns.histplot(df["confidence"], bins=30)
sns.scatterplot(data=df, x="box_area", y="confidence", hue="class_name")
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="Blues")
```

**Why picking the right chart type is a correctness question, not just an aesthetic one:** a line chart implies an ordered, continuous progression (appropriate for `timestamp` on the x-axis); using one for unordered categorical data visually implies a trend that doesn't actually exist, actively misleading a reader. This is the same underlying principle as [`../Machine-Learning/02-classic-algorithms.md`](../Machine-Learning/02-classic-algorithms.md)'s point about label-encoding imposing false order — visualization and encoding share this exact failure mode.

### A worked example, directly on your own data

```python
import pandas as pd
import matplotlib.pyplot as plt

perf = pd.read_csv("YOLO/yolo-webcam/outputs/performance.csv")
perf["timestamp"] = pd.to_datetime(perf["timestamp"])

fig, ax = plt.subplots(figsize=(10, 4))
ax.plot(perf["timestamp"], perf["inference_fps"])
ax.set_title("YOLO Inference FPS Over the Session")
ax.set_xlabel("Time")
ax.set_ylabel("FPS")
```

This is a direct, immediately runnable visualization of your own `YOLO/yolo-webcam/outputs/performance.csv` — exactly the kind of chart that would reveal whether FPS degraded over a session (thermal throttling? memory pressure building up?) in a way the raw CSV rows alone wouldn't make visible at a glance.

## Common Misconceptions

- **"One-hot and label encoding are interchangeable."** They impose different (or no) ordering assumptions — picking the wrong one for a given model type can quietly hurt performance without any error being raised.
- **"More decimal places and more chart elements make a visualization more rigorous."** Clarity, not density, is usually the goal — a chart cluttered with unnecessary detail often communicates *less* effectively than a simpler one.
- **"Scaling is only necessary for neural networks."** Distance-based classical models (SVM, k-NN, k-means) are equally sensitive to feature scale — this isn't a deep-learning-specific concern.

## Summary

Feature engineering derives more directly useful columns from raw data (as your own `YOLO/yolo-webcam/main.py` already does for bounding boxes); encoding and scaling choices carry real, model-affecting assumptions, not just formatting preferences; visualization type should be chosen to match the actual structure of the question being asked, not applied by default.

## Next

[`03-business-analytics-and-dashboards.md`](./03-business-analytics-and-dashboards.md).

## Practice

[`../Exercises/data-analysis.md`](../Exercises/data-analysis.md) — reproduce the FPS-over-time chart above against your own `YOLO/yolo-webcam/outputs/performance.csv`.
