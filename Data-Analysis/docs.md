# Data Analysis

**Status: repo-grounded.** The notebooks below work on real data already produced by [`../YOLO/yolo-webcam/main.py`](../YOLO/yolo-webcam/main.py) — the detection and performance logs in [`../YOLO/yolo-webcam/outputs/`](../YOLO/yolo-webcam/outputs/) — instead of a synthetic or downloaded dataset.

## Theory

| File | Covers |
|---|---|
| [`01-data-cleaning-and-eda.md`](./01-data-cleaning-and-eda.md) | Data collection, cleaning, missing values, outliers, data types, exploratory data analysis |
| [`02-feature-engineering-and-visualization.md`](./02-feature-engineering-and-visualization.md) | Feature engineering, data visualization principles |
| [`03-business-analytics-and-dashboards.md`](./03-business-analytics-and-dashboards.md) | Statistical analysis, business analytics, KPIs, data storytelling, dashboard design |

## Practical Implementation

- [Data Cleaning & EDA](./data_cleaning_and_eda.ipynb) — load the real YOLO webcam logs, inspect, handle missing values and outliers, full EDA.
- [Feature Engineering & Visualization](./feature_engineering_and_visualization.ipynb) — derive new features from the detection logs and visualize relationships.
- [Business Analytics & Dashboards](./business_analytics_and_dashboards.ipynb) — KPIs, business questions, and a multi-panel dashboard built from the session data.
- [Project: KPI Dashboard](./projects/kpi_dashboard_project.ipynb) — end-to-end session report combining cleaning, feature engineering, and a final dashboard with recommendations.

## Exercises

See [`../Exercises/data-analysis.md`](../Exercises/data-analysis.md) for standalone practice tasks.

## Prerequisites

[`../Python/04-data-stack-numpy-pandas-viz-sklearn.md`](../Python/04-data-stack-numpy-pandas-viz-sklearn.md), basic statistics from [`../Mathematics-Statistics/04-statistics-and-hypothesis-testing.md`](../Mathematics-Statistics/04-statistics-and-hypothesis-testing.md).
