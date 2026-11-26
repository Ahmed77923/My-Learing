# Mathematics & Statistics Exercises

Solutions: [`solutions/mathematics-statistics-solutions.md`](./solutions/mathematics-statistics-solutions.md).

## Beginner

1. By hand, compute the dot product and matrix multiplication for two small (2×2) matrices, then verify with NumPy.
2. Compute the derivative of $f(x) = 3x^2 + 2x$ by hand, then verify numerically by computing $\frac{f(x+h)-f(x)}{h}$ for a small $h$.
3. Using `scipy.stats.binom`, replicate `../Sourse/pandes.py`'s deal-closing simulation with a DIFFERENT success probability (0.45 instead of 0.3) and report the new expected value.

## Intermediate

4. Implement PCA from scratch (covariance matrix + eigendecomposition, no `sklearn.decomposition.PCA`) on a small toy dataset, and verify your result matches `sklearn`'s PCA on the same data.
5. Run a two-sample hypothesis test (e.g. a t-test) comparing two groups of synthetic data you generate with known different means, and confirm the p-value correctly rejects the null hypothesis.
6. Compute a 95% confidence interval for a sample mean by hand (using the formula and the Central Limit Theorem), then verify against `scipy.stats`.

## Advanced

7. Construct the disease-testing Bayes' theorem example from [`../Mathematics-Statistics/03-probability.md`](../Mathematics-Statistics/03-probability.md) with DIFFERENT numbers (your own choice of disease prevalence and test accuracy) and compute the true positive-result probability.
8. Simulate Type I and Type II error rates empirically: run 1,000 simulated hypothesis tests where you KNOW the null hypothesis is true, and separately 1,000 where you know it's false, and report the empirical error rates at a 0.05 significance threshold.
9. Fit both an ARIMA model's AR term and a simple linear regression to the same short synthetic series, and explain in writing why they produce different forecasts.
