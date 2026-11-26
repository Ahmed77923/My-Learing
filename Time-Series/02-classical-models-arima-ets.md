# Classical Time Series Models: ARIMA and Exponential Smoothing

## Introduction

This file covers the two classical forecasting approaches that remain strong, fast baselines — often hard to beat on genuinely simple series, and the right starting point before reaching for the heavier machine learning or deep learning approaches in [`03-ml-and-dl-for-forecasting.md`](./03-ml-and-dl-for-forecasting.md).

## Prerequisites

[`01-fundamentals-and-decomposition.md`](./01-fundamentals-and-decomposition.md) (stationarity, autocorrelation, differencing).

## Core Concepts

### ARIMA — AutoRegressive Integrated Moving Average

ARIMA combines three components, each addressing a different aspect of a series' structure, denoted ARIMA(p, d, q):

```text
AR (p): AutoRegressive  — predict x_t as a weighted combination of the p PREVIOUS values:
        x_t = c + φ1*x_{t-1} + φ2*x_{t-2} + ... + φp*x_{t-p} + error

I (d):  Integrated       — how many times the series needs to be DIFFERENCED
        (01-fundamentals-and-decomposition.md) to become stationary before modeling

MA (q): Moving Average   — predict x_t using a weighted combination of the q PREVIOUS
        forecast ERRORS, not previous raw values:
        x_t = c + θ1*e_{t-1} + θ2*e_{t-2} + ... + θq*e_{t-q} + error
```

```python
from statsmodels.tsa.arima.model import ARIMA

model = ARIMA(perf["inference_fps"], order=(2, 1, 1))   # p=2, d=1, q=1
fit = model.fit()
forecast = fit.forecast(steps=10)
```

**Choosing $p$ and $q$ is precisely where [`01-fundamentals-and-decomposition.md`](./01-fundamentals-and-decomposition.md)'s autocorrelation function comes back in directly:** the ACF (and its partial-autocorrelation variant, PACF) show at which lags the series has significant self-correlation, which is the standard diagnostic used to choose reasonable starting values for $p$ and $q$ rather than guessing them blindly — $d$ is chosen by checking stationarity (e.g. via a formal statistical test) after each round of differencing until it's achieved.

### Exponential Smoothing (ETS)

Instead of modeling explicit autoregressive/moving-average terms, exponential smoothing forecasts as a weighted average of past observations, with weights that **decay exponentially** the further back in time you go — recent observations matter more, but older ones are never fully discarded, just increasingly discounted:

$$
\hat x_{t+1} = \alpha x_t + (1-\alpha) \hat x_t, \qquad 0 < \alpha < 1
$$

```text
Simple exponential smoothing:   handles a series with no trend or seasonality
Holt's method:                   adds a trend component
Holt-Winters (full ETS):          adds BOTH a trend AND a seasonal component — directly
                                  parallel to 01-fundamentals-and-decomposition.md's
                                  trend+seasonality+residual decomposition, but used
                                  generatively for forecasting rather than just descriptively
```

```python
from statsmodels.tsa.holtwinters import ExponentialSmoothing

model = ExponentialSmoothing(perf["inference_fps"], trend="add", seasonal=None)
fit = model.fit()
forecast = fit.forecast(steps=10)
```

### ARIMA vs. ETS — when each is the better default

```text
ARIMA: more flexible, explicitly models autocorrelation structure directly, needs the series
       made stationary first (differencing) — generally preferred when a series has complex,
       less regular autocorrelation patterns that need p/q terms to capture well.
ETS:    simpler, more interpretable, naturally handles trend and seasonality without needing
       an explicit differencing step first — often the better, simpler default for series
       with clear, regular trend/seasonal structure and no complex residual autocorrelation.
```

## Technical Details — evaluating a forecast correctly

Forecast accuracy metrics reuse [`../Machine-Learning/03-model-evaluation-and-tuning.md`](../Machine-Learning/03-model-evaluation-and-tuning.md)'s regression metrics (MAE, RMSE — the exact same formulas `ResNet18/train.py`'s classification metrics are conceptually parallel to, just for continuous forecasts instead of discrete classes), but **evaluated on a chronologically held-out future segment**, per [`01-fundamentals-and-decomposition.md`](./01-fundamentals-and-decomposition.md)'s chronological-split requirement — never on randomly held-out points scattered throughout the series, which would let the model "cheat" by interpolating between known neighboring points rather than genuinely forecasting forward.

## Common Misconceptions

- **"ARIMA's p, d, q parameters should be maximized for best fit."** Larger values risk overfitting the specific noise in the training window rather than capturing real, generalizable structure — model selection criteria (like AIC/BIC) or out-of-sample validation should guide the choice, not simply picking the values that fit the training data best.
- **"Exponential smoothing 'forgets' old data entirely once enough time has passed."** The exponential decay means old observations' influence shrinks toward (but never mathematically reaches) exactly zero — it's a soft, continuous discounting, not a hard cutoff.
- **"Classical models are obsolete now that deep learning forecasting exists."** For many genuinely simple, well-behaved series, ARIMA/ETS match or beat deep learning approaches with far less data and compute required — [`03-ml-and-dl-for-forecasting.md`](./03-ml-and-dl-for-forecasting.md) covers exactly when the added complexity of ML/DL approaches actually pays off.

## Summary

ARIMA models autoregressive and moving-average structure explicitly, requiring stationarity (via differencing) first; exponential smoothing forecasts via exponentially-decaying weighted averages and naturally extends to trend (Holt) and seasonality (Holt-Winters); both remain strong, interpretable baselines worth trying before reaching for heavier approaches.

## Next

[`03-ml-and-dl-for-forecasting.md`](./03-ml-and-dl-for-forecasting.md).

## Practice

[`../Exercises/time-series.md`](../Exercises/time-series.md) — fit an ARIMA model to your own `YOLO/yolo-webcam/outputs/performance.csv` and forecast the next 10 readings.
