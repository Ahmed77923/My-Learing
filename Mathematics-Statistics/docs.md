# Mathematics and Statistics

See [`README.md`](./README.md) for the full overview and how this relates to
[`../Deep Learning/Mathematics/README.md`](../Deep%20Learning/Mathematics/README.md).

## Theory

- [`01-linear-algebra.md`](./01-linear-algebra.md)
- [`02-calculus-and-optimization.md`](./02-calculus-and-optimization.md)
- [`03-probability.md`](./03-probability.md)
- [`04-statistics-and-hypothesis-testing.md`](./04-statistics-and-hypothesis-testing.md)
- [`05-distributions.md`](./05-distributions.md)

## Practical Implementation

- [`linear_algebra.ipynb`](./linear_algebra.ipynb) — vectors, matrices, dot products, matmul
  (manual vs. NumPy), rank, determinant, eigenvalues/eigenvectors, PCA.
- [`calculus_and_gradient_descent.ipynb`](./calculus_and_gradient_descent.ipynb) — numerical vs.
  analytic derivatives, gradient descent from scratch (1D and 2D linear regression), chain rule,
  comparison to `scipy.optimize`.
- [`probability_simulations.ipynb`](./probability_simulations.ipynb) — Law of Large Numbers,
  independence, Bayes' theorem, all verified by simulation against theory.
- [`distributions.ipynb`](./distributions.ipynb) — Normal, Bernoulli, Binomial, Poisson, Uniform,
  Exponential: sampled, plotted against theoretical pmf/pdf, and fit to data.
- [`statistics_and_hypothesis_testing.ipynb`](./statistics_and_hypothesis_testing.ipynb) —
  descriptive stats, CLT by simulation, confidence intervals, t-tests, correlation vs. regression.
- [`projects/ab_testing_simulation.ipynb`](./projects/ab_testing_simulation.ipynb) — a full A/B
  test: simulate, two-proportion z-test, confidence interval on the lift, power analysis.

## Exercises

[`../Exercises/mathematics-statistics.md`](../Exercises/mathematics-statistics.md). Each notebook
also has its own in-notebook `Exercises`/`Challenge` sections.
