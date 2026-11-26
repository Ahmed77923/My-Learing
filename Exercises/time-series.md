# Time Series Exercises

No solutions file — check your results against [`../Time-Series/`](../Time-Series/README.md).

## Beginner

1. Decompose your own `../YOLO/yolo-webcam/outputs/performance.csv`'s `inference_fps` column into trend, seasonality, and residual using `seasonal_decompose`.
2. Check whether that series is stationary (plot it, and/or run a formal stationarity test) and explain your conclusion.
3. Compute and plot the autocorrelation function (ACF) for the same series up to lag 10.

## Intermediate

4. Fit an ARIMA model to the FPS series (choose `p, d, q` using the ACF/PACF from exercise 3) and forecast the next 10 readings.
5. Fit a Holt-Winters exponential smoothing model to the same series and compare its forecast against ARIMA's.
6. Split the series chronologically (80/20) and evaluate both models' forecast error (RMSE) on the held-out 20% — report which performed better.

## Advanced

7. Build the lag-feature Random Forest forecaster from [`../Time-Series/03-ml-and-dl-for-forecasting.md`](../Time-Series/03-ml-and-dl-for-forecasting.md) on the same series, and compare its chronologically-evaluated error against both classical models from exercises 4–5.
8. Deliberately evaluate one of your models using a RANDOM (not chronological) train/test split, and show how its reported error differs (likely looking artificially better) from the correct chronological evaluation — explain why.
9. Train a small LSTM forecaster on the series and compare its performance and training effort against the simpler approaches — write a conclusion about whether the added complexity was justified for this specific, small dataset.
