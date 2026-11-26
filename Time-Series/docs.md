# Time Series

See [`README.md`](./README.md) for the full overview.

## Theory

- [`01-fundamentals-and-decomposition.md`](./01-fundamentals-and-decomposition.md)
- [`02-classical-models-arima-ets.md`](./02-classical-models-arima-ets.md)
- [`03-ml-and-dl-for-forecasting.md`](./03-ml-and-dl-for-forecasting.md)

## Practical Implementation

- [`fundamentals_and_decomposition.ipynb`](./fundamentals_and_decomposition.ipynb) — synthetic
  trend+seasonality+noise series, additive vs. multiplicative decomposition, ADF stationarity
  test, differencing, ACF/PACF.
- [`classical_models_arima_ets.ipynb`](./classical_models_arima_ets.ipynb) — Holt-Winters (ETS)
  and an AIC-selected ARIMA, forecast with confidence intervals, MAE/RMSE/MAPE evaluation.
- [`ml_dl_forecasting.ipynb`](./ml_dl_forecasting.ipynb) — forecasting reframed as supervised
  learning (lag/rolling/calendar features) with a Random Forest, plus a from-scratch-trained
  PyTorch LSTM, compared against the classical baselines on an identical holdout.
- [`projects/sales_forecasting_project.ipynb`](./projects/sales_forecasting_project.ipynb) —
  end-to-end: a messier series with a holiday spike and an injected/handled missing-data gap,
  decomposition, model selection (ETS vs. RF), a bootstrap uncertainty band, and a written
  deployment recommendation.

## Exercises

[`../Exercises/time-series.md`](../Exercises/time-series.md). Each notebook also has its own
in-notebook `Exercises`/`Challenge` sections.
