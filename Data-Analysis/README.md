# Data Analysis

**Status: reference material**, though every technique here is directly runnable against real data already in this repository (`YOLO/yolo-webcam/outputs/*.csv`, `ResNet18/data/cifar-10-batches-py`).

## What's here

| File | Covers |
|---|---|
| [`01-data-cleaning-and-eda.md`](./01-data-cleaning-and-eda.md) | Data collection, cleaning, missing values, outliers, data types, exploratory data analysis |
| [`02-feature-engineering-and-visualization.md`](./02-feature-engineering-and-visualization.md) | Feature engineering, data visualization principles |
| [`03-business-analytics-and-dashboards.md`](./03-business-analytics-and-dashboards.md) | Statistical analysis, business analytics, KPIs, data storytelling, dashboard design |

## Why this sits between SQL and Machine Learning

SQL ([`../SQL/README.md`](../SQL/README.md)) gets data *out* of a database; data analysis is what you do with it once it's in Python — before any model gets trained ([`../Machine-Learning/README.md`](../Machine-Learning/README.md)), you need to actually understand the data: its quality, its distributions, its relationships.

## Prerequisites

[`../Python/04-data-stack-numpy-pandas-viz-sklearn.md`](../Python/04-data-stack-numpy-pandas-viz-sklearn.md), basic statistics from [`../Mathematics-Statistics/04-statistics-and-hypothesis-testing.md`](../Mathematics-Statistics/04-statistics-and-hypothesis-testing.md).

## Practice

[`../Exercises/data-analysis.md`](../Exercises/data-analysis.md).
