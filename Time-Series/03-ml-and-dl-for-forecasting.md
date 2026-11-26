# Machine Learning and Deep Learning for Forecasting

## Introduction

[`02-classical-models-arima-ets.md`](./02-classical-models-arima-ets.md)'s models work directly on a single series' own past values. This file covers two further approaches: reframing forecasting as an ordinary supervised ML problem via feature engineering, and reaching for deep learning when a problem's scale or complexity genuinely exceeds what classical models handle well.

## Prerequisites

[`02-classical-models-arima-ets.md`](./02-classical-models-arima-ets.md), [`../Machine-Learning/README.md`](../Machine-Learning/README.md).

## Core Concepts

### Reframing forecasting as a supervised ML problem

The key trick: turn past values into explicit **features**, and the problem becomes an ordinary regression task any [`../Machine-Learning/README.md`](../Machine-Learning/README.md) model can handle directly:

```python
import pandas as pd

perf = pd.read_csv("YOLO/yolo-webcam/outputs/performance.csv", parse_dates=["timestamp"])

# Lag features — this frame's FPS as a function of recent past frames' FPS
for lag in [1, 2, 3]:
    perf[f"fps_lag_{lag}"] = perf["inference_fps"].shift(lag)

perf["rolling_mean_5"] = perf["inference_fps"].rolling(window=5).mean()
perf["hour"] = perf["timestamp"].dt.hour

perf = perf.dropna()
X = perf[["fps_lag_1", "fps_lag_2", "fps_lag_3", "rolling_mean_5", "hour"]]
y = perf["inference_fps"]
```

```python
from sklearn.ensemble import RandomForestRegressor

split_point = int(len(X) * 0.8)   # CHRONOLOGICAL split, per 01-fundamentals-and-decomposition.md
X_train, X_test = X[:split_point], X[split_point:]
y_train, y_test = y[:split_point], y[split_point:]

model = RandomForestRegressor(n_estimators=100).fit(X_train, y_train)
```

This directly applies [`../Data-Analysis/02-feature-engineering-and-visualization.md`](../Data-Analysis/02-feature-engineering-and-visualization.md)'s feature engineering (lag features, rolling statistics) to turn temporal structure into ordinary tabular features, then reuses any [`../Machine-Learning/README.md`](../Machine-Learning/README.md) model unchanged — the "time series-ness" of the problem is handled entirely by *feature construction*, not by the model itself needing to understand time.

**The genuine advantage of this approach:** unlike ARIMA, which only sees one series' own history, this framing can easily incorporate **external features** (weather, day-of-week, a marketing campaign flag) as additional columns — exactly like adding more features to any regression problem, which pure classical time series models have no natural way to do.

### Deep learning for forecasting — when it's actually justified

RNNs/LSTMs ([`../NLP/04-deep-learning-for-nlp.md`](../NLP/04-deep-learning-for-nlp.md)) and transformers ([`../NLP/06-transformers-for-nlp.md`](../NLP/06-transformers-for-nlp.md)) were originally built for sequences of text, but a time series is also just a sequence — the same architectures apply directly:

```python
import torch.nn as nn

class FPSForecastLSTM(nn.Module):
    def __init__(self, hidden_size=32):
        super().__init__()
        self.lstm = nn.LSTM(input_size=1, hidden_size=hidden_size, batch_first=True)
        self.fc = nn.Linear(hidden_size, 1)

    def forward(self, x):          # x: (batch, sequence_length, 1)
        _, (h_n, _) = self.lstm(x)
        return self.fc(h_n[-1])     # predict the next value from the final hidden state
```

**When this complexity is actually justified, honestly:** deep learning for forecasting pays off with large amounts of data, many related series to learn shared patterns across simultaneously (e.g. forecasting demand for thousands of products at once, sharing one model), or genuinely complex nonlinear dependencies classical models can't capture — for a single, moderately-sized series like your own `performance.csv`, ARIMA/ETS or the feature-based ML approach above will very likely perform comparably with far less complexity, data, and tuning effort.

## Technical Details — why chronological evaluation matters even more here

A model with enough capacity (a large Random Forest, a deep LSTM) can **memorize** idiosyncratic patterns in a training window that don't generalize — this risk is structurally identical to [`../Deep Learning/02-training-dynamics-and-regularization.md`](../Deep%20Learning/02-training-dynamics-and-regularization.md)'s overfitting discussion, just with an added time series-specific trap: a randomly shuffled validation split (instead of the correct chronological one) can make an overfit, memorizing model look deceptively good, because it's effectively being tested on points it could partially interpolate between known neighbors, rather than genuinely forecast forward in time.

## Common Misconceptions

- **"A more complex model (Random Forest, LSTM) is automatically a better forecaster than ARIMA."** Model complexity should match data complexity and volume — a simple series with limited data is frequently forecast better, and far more cheaply, by ARIMA/ETS than by a complex ML/DL model prone to overfitting on too little data.
- **"Lag features and rolling statistics are a workaround, not 'real' time series modeling."** This is a legitimate, widely-used, often very effective technique — it simply moves the "time series" reasoning into feature engineering rather than into the model's own internal structure.
- **"Deep learning forecasting models don't need a chronological train/test split, since they're 'smarter.'** The data-leakage risk from a random split applies identically regardless of model sophistication — chronological evaluation is a property of the *problem* (forecasting genuinely unseen future values), not the model.

## Summary

Lag features and rolling statistics let you forecast using ordinary ML models, with the added benefit of easily incorporating external features classical models can't use; deep learning (RNN/LSTM/transformer) forecasting is justified by data volume and cross-series complexity, not by default; chronological evaluation remains mandatory regardless of which modeling approach is used.

## Practice

[`../Exercises/time-series.md`](../Exercises/time-series.md) — build the lag-feature Random Forest forecaster above against your own `performance.csv` and compare its chronologically-evaluated error against the ARIMA model from [`02-classical-models-arima-ets.md`](./02-classical-models-arima-ets.md).
