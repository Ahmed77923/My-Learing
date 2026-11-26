# Data Analysis Exercises

No solutions file — check your work's reasoning against [`../Data-Analysis/`](../Data-Analysis/README.md).

## Beginner

1. Run the full EDA checklist from [`../Data-Analysis/01-data-cleaning-and-eda.md`](../Data-Analysis/01-data-cleaning-and-eda.md) against your own `../YOLO/yolo-webcam/outputs/detections.csv`.
2. Find and handle any missing values in that same file, explaining your choice (drop vs. impute) based on what you find.
3. Produce a bar chart of detection counts per class from that file.

## Intermediate

4. Engineer at least 2 new features from `../YOLO/yolo-webcam/outputs/detections.csv` beyond what `../YOLO/yolo-webcam/main.py` already computes.
5. Produce a correlation heatmap of all numeric columns in `performance.csv` and identify any strong (positive or negative) correlations.
6. Reproduce the FPS-over-time line chart from [`../Data-Analysis/02-feature-engineering-and-visualization.md`](../Data-Analysis/02-feature-engineering-and-visualization.md) and write a one-sentence conclusion about whether FPS degraded over the session.

## Advanced

7. Design (on paper or in a tool) a one-page KPI dashboard layout for `../YOLO/yolo-webcam/outputs/`, following [`../Data-Analysis/03-business-analytics-and-dashboards.md`](../Data-Analysis/03-business-analytics-and-dashboards.md)'s design principles.
8. Run a hypothesis test comparing average FPS in the first half vs. second half of a logged session, and report whether the difference is statistically significant.
9. Write a short (1-paragraph) data story leading with an insight from this data, following that same file's storytelling checklist.
