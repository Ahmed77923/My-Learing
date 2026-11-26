# Data Cleaning and Exploratory Data Analysis

## Introduction

Before any model or chart is built, real data almost always has problems: missing values, wrong types, outliers, duplicates. **Exploratory Data Analysis (EDA)** is the systematic process of understanding a dataset's shape and quality *before* doing anything else with it — skipping it is how silent data-quality bugs end up baked invisibly into a trained model's behavior.

## Prerequisites

[`../Python/04-data-stack-numpy-pandas-viz-sklearn.md`](../Python/04-data-stack-numpy-pandas-viz-sklearn.md).

## Core Concepts

### Data collection — know your source's limitations first

Before cleaning anything, ask: how was this data collected, and what biases does that introduce? Your own `YOLO/README.md` project plan asks exactly this question explicitly — public helmet-detection datasets are mostly from India/Southeast Asia, which is a collection-source limitation that EDA alone won't reveal (you have to know where the data came from, not just look at its statistics) but that any analysis built on it should account for.

### Missing values

```python
import pandas as pd

df = pd.read_csv("YOLO/yolo-webcam/outputs/detections.csv")
df.isna().sum()                          # count missing values per column
df.dropna(subset=["confidence"])         # drop rows missing a critical column
df["confidence"].fillna(df["confidence"].median())   # or impute instead of dropping
```

```text
Dropping rows:    simple, safe when missingness is rare and random. Loses data, and can bias
                  results if missingness ISN'T random (e.g. low-confidence detections being
                  more likely to have a missing field due to how they were logged).
Imputation:        fills gaps with a reasonable estimate (mean/median/mode, or a model-based
                  prediction) — preserves row count, but can understate real variability if
                  overused, and can quietly introduce its own bias.
```

**The question that actually matters, before picking either:** is the data missing *randomly*, or is "missing" itself informative (e.g., a sensor failing specifically under certain conditions)? If missingness correlates with something you care about, both dropping and naive imputation can distort your conclusions — this is worth investigating, not assuming away.

### Outliers

```python
Q1, Q3 = df["confidence"].quantile([0.25, 0.75])
IQR = Q3 - Q1
outliers = df[(df["confidence"] < Q1 - 1.5*IQR) | (df["confidence"] > Q3 + 1.5*IQR)]
```

The IQR (interquartile range) method is a standard, distribution-agnostic way to flag extreme values. **The crucial judgment call outlier detection doesn't make for you:** is an outlier a data-entry error (fix or remove it) or a genuine, important rare event (keep it — it might be exactly the case you most need to understand)? Your own [`../Deep Learning/Mathematics/README.md`](../Deep%20Learning/Mathematics/README.md)'s `info.ipynb` kurtosis example demonstrates exactly this tension: one extreme value in a small dataset dramatically changes higher-order statistics, and whether that's a "problem to fix" or "the most important data point in the set" depends entirely on domain knowledge the statistics alone can't supply.

### Data types

```python
df.dtypes                              # check what pandas inferred for each column
df["timestamp"] = pd.to_datetime(df["timestamp"])   # fix a column read as plain text
df["class_id"] = df["class_id"].astype("category")    # tell pandas this is categorical, not numeric
```

A column of category codes stored as integers (`class_id` in `YOLO/yolo-webcam/outputs/detections.csv`) is categorical data, not a quantity you'd ever want to average — `df["class_id"].mean()` would run without error and produce a completely meaningless number if you forgot this distinction.

### Exploratory Data Analysis — a standard checklist

```python
df.shape                     # how many rows/columns
df.describe()                 # mean, std, min/max, quartiles for every numeric column
df["class_name"].value_counts()   # distribution of a categorical column — IMMEDIATELY reveals
                                    # class imbalance, directly relevant to
                                    # ../Machine-Learning/03-model-evaluation-and-tuning.md
df.corr(numeric_only=True)     # pairwise correlations between numeric columns
```

Running `df["class_name"].value_counts()` on your own `YOLO/yolo-webcam/outputs/detections.csv` would show you exactly which object classes dominate your detection log — directly actionable information if you were about to train or fine-tune a model on this distribution, since a heavily imbalanced class distribution needs the exact handling discussed in [`../Machine-Learning/03-model-evaluation-and-tuning.md`](../Machine-Learning/03-model-evaluation-and-tuning.md).

## Common Misconceptions

- **"Dropping missing values is always the safe default."** It's safe only when missingness is random and rare — otherwise it can systematically bias whatever you compute next.
- **"An outlier is always a mistake to remove."** Sometimes it's the single most informative data point — the kurtosis example above is a direct, concrete illustration of why.
- **"`df.describe()` alone is a complete EDA."** It only covers numeric columns' summary statistics — categorical distributions (`value_counts()`), missingness, and correlations all need separate, deliberate checks.

## Summary

EDA systematically surfaces a dataset's missingness, outliers, type mismatches, and distributions before any modeling begins; handling missing values and outliers both require a judgment call about *why* they occurred, which statistics alone can't answer — that requires knowing the data's actual source and collection process.

## Next

[`02-feature-engineering-and-visualization.md`](./02-feature-engineering-and-visualization.md).

## Practice

[`../Exercises/data-analysis.md`](../Exercises/data-analysis.md) — run this file's checklist against your own `YOLO/yolo-webcam/outputs/detections.csv`.
