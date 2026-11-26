# Time Series

**Status: reference material**, though your own `YOLO/yolo-webcam/outputs/performance.csv` (timestamped FPS/latency data) and `mlflow`'s step-indexed metrics are both real, already-existing time series data in this repository.

## What's here

| File | Covers |
|---|---|
| [`01-fundamentals-and-decomposition.md`](./01-fundamentals-and-decomposition.md) | What makes time series different from other data, trend/seasonality/noise decomposition, stationarity |
| [`02-classical-models-arima-ets.md`](./02-classical-models-arima-ets.md) | ARIMA, exponential smoothing (ETS), when classical models are the right choice |
| [`03-ml-and-dl-for-forecasting.md`](./03-ml-and-dl-for-forecasting.md) | Feature-based ML forecasting, and when/why to reach for deep learning (RNNs, transformers) instead |

## Prerequisites

[`../Mathematics-Statistics/04-statistics-and-hypothesis-testing.md`](../Mathematics-Statistics/04-statistics-and-hypothesis-testing.md), [`../Machine-Learning/README.md`](../Machine-Learning/README.md).

## Practice

[`../Exercises/time-series.md`](../Exercises/time-series.md) — includes an exercise forecasting your own `YOLO/yolo-webcam/outputs/performance.csv`.
