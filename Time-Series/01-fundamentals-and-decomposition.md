# Time Series Fundamentals and Decomposition

## Introduction

### What makes time series genuinely different from other data

Every model in [`../Machine-Learning/README.md`](../Machine-Learning/README.md) assumes training examples are **independent and identically distributed (i.i.d.)** — shuffling the rows of `heart.csv` changes nothing about what a model can learn from it. A time series violates that assumption directly and fundamentally: **order matters**, and nearby points in time are typically correlated with each other (today's FPS reading is informative about tomorrow's, in a way that one random patient's data says nothing about another's). This single difference is why time series needs its own dedicated techniques rather than being handled by ordinary [`../Machine-Learning/README.md`](../Machine-Learning/README.md) models applied naively.

## Prerequisites

[`../Mathematics-Statistics/04-statistics-and-hypothesis-testing.md`](../Mathematics-Statistics/04-statistics-and-hypothesis-testing.md).

## Core Concepts

### Decomposition: trend, seasonality, and residual (noise)

```text
Observed series  =  Trend  +  Seasonality  +  Residual (noise)

Trend:        the long-term direction (consistently increasing, decreasing, or flat over time)
Seasonality:  a regular, repeating pattern at a FIXED, known period (daily, weekly, yearly)
Residual:     whatever's left after removing trend and seasonality — ideally close to random noise
```

```python
from statsmodels.tsa.seasonal import seasonal_decompose
import pandas as pd

perf = pd.read_csv("YOLO/yolo-webcam/outputs/performance.csv", parse_dates=["timestamp"])
perf = perf.set_index("timestamp")
decomposition = seasonal_decompose(perf["inference_fps"], model="additive", period=30)
decomposition.plot()
```

Applied to your own FPS-over-time data: a **trend** component would reveal whether FPS is gradually degrading across a long session (e.g. from thermal throttling); if frames were logged with some regular periodic pattern (unlikely here, but the general concept), **seasonality** would capture it; the **residual** is whatever random, frame-to-frame fluctuation is left over once those systematic patterns are removed.

### Stationarity — the concept that determines which models apply at all

A series is **stationary** if its statistical properties (mean, variance) don't change over time. Many classical forecasting models (ARIMA, next file) explicitly assume stationarity — applying them to a clearly trending, non-stationary series without first addressing that trend produces unreliable forecasts.

```text
Non-stationary: FPS steadily declining over a session (changing mean over time)
Stationary:      FPS fluctuating around a constant average with roughly constant variance,
                 once any trend has been removed
```

**Differencing** is the standard technique for removing a trend to achieve stationarity: instead of modeling the raw series $x_t$, model the *change* between consecutive points, $x_t - x_{t-1}$ — a series with a smooth upward trend often becomes much closer to stationary once you look at its differences instead of its raw values.

### Autocorrelation — quantifying "how much does the past predict the present"

The **autocorrelation function (ACF)** measures how correlated a series is with a lagged version of itself:

$$
\text{ACF}(k) = \text{correlation}(x_t, x_{t-k})
$$

A high autocorrelation at lag 1 means yesterday's value is a strong predictor of today's — directly informing how far back a forecasting model needs to "look" to capture the series' actual dependency structure, and is the diagnostic tool used to choose ARIMA's order parameters in [`02-classical-models-arima-ets.md`](./02-classical-models-arima-ets.md).

## Technical Details — why shuffling a train/test split (as in ordinary ML) is wrong for time series

[`../Machine-Learning/01-foundations-and-workflow.md`](../Machine-Learning/01-foundations-and-workflow.md)'s `train_test_split` randomly shuffles rows into train/test sets — doing this on a time series would let the model "peek" at future information during training (a training example from *after* a given test example's timestamp would leak future-dependent information backward). The correct approach is a **chronological split**: train on the earliest portion of the series, test on the most recent portion, exactly mimicking the real forecasting situation of predicting genuinely unseen future values from genuinely past-only data.

## Common Misconceptions

- **"Any time-ordered data needs special time series techniques."** Only when nearby observations are actually correlated in a way that matters for the task — if consecutive rows are truly independent despite having timestamps, ordinary i.i.d. methods can still be appropriate.
- **"Stationarity means the series never changes."** It means specific *statistical properties* (mean, variance) are stable over time — the series itself can still fluctuate constantly around that stable mean.
- **"A standard random train/test split is fine for time series, same as any other ML problem."** It causes data leakage from the future into training — always split chronologically for time series.

## Summary

Time series data violates the i.i.d. assumption underlying most ML techniques because order and temporal correlation matter; decomposition separates a series into trend, seasonality, and residual noise; stationarity determines which classical models apply, with differencing as the standard fix for a non-stationary trend; splits must be chronological, never randomly shuffled.

## Next

[`02-classical-models-arima-ets.md`](./02-classical-models-arima-ets.md).

## Practice

[`../Exercises/time-series.md`](../Exercises/time-series.md) — decompose your own `YOLO/yolo-webcam/outputs/performance.csv`.
