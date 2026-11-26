# Mathematics and Statistics

Practical notebooks + full index: [`docs.md`](./docs.md).

**Status: reference material, complementary to your own work.** Your [`../Deep Learning/Mathematics/README.md`](../Deep%20Learning/Mathematics/README.md) is a genuinely thorough, original deep-dive into the *specific* slice of mathematics that appears inside neural networks. This folder is broader: the general data-science and statistics foundation (hypothesis testing, sampling, A/B testing) that your own notes don't cover, plus linear algebra/calculus/probability at a level useful before you specialize into the DL-specific version.

## What's here

| File | Covers | Relationship to your own notes |
|---|---|---|
| [`01-linear-algebra.md`](./01-linear-algebra.md) | Scalars, vectors, matrices, operations, rank, determinants, eigenvalues/eigenvectors, SVD, PCA | Overlaps with `../Deep Learning/Mathematics/README.md` sections 9-21; this file adds rank, determinants, and PCA as a worked application |
| [`02-calculus-and-optimization.md`](./02-calculus-and-optimization.md) | Derivatives, limits, chain rule, gradients, gradient descent variants | Overlaps with sections 22-39 of your own notes; this file is the condensed, ML-general version |
| [`03-probability.md`](./03-probability.md) | Events, conditional probability, independence, Bayes' theorem, random variables, expectation/variance | Overlaps with sections 40-50 |
| [`04-statistics-and-hypothesis-testing.md`](./04-statistics-and-hypothesis-testing.md) | Descriptive statistics, sampling, the Central Limit Theorem, confidence intervals, hypothesis testing, p-values, Type I/II errors, correlation vs. regression, A/B testing | **New** — not covered in your own DL-math notes at all |
| [`05-distributions.md`](./05-distributions.md) | Normal, Bernoulli, Binomial, Poisson, Uniform, Exponential | Grounded directly in your own [`../Sourse/pandes.py`](../Sourse/pandes.py) (binomial and uniform distributions already in use) |

## Prerequisites

High-school algebra.

## Practice

[`../Exercises/mathematics-statistics.md`](../Exercises/mathematics-statistics.md).
