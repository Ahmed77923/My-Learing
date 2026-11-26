# Statistics and Hypothesis Testing

## Introduction

**This file covers ground your own notes don't yet touch at all.** [`../Deep Learning/Mathematics/README.md`](../Deep%20Learning/Mathematics/README.md) focuses on the math inside neural networks; the statistical inference machinery here — confidence intervals, hypothesis testing, A/B testing — is general data-science infrastructure for deciding, rigorously, whether an observed difference in data is real or just noise.

## Prerequisites

[`03-probability.md`](./03-probability.md).

## Core Concepts

### Descriptive statistics, briefly

```text
Mean:    average value              Median: middle value (robust to outliers)
Mode:    most frequent value        Percentile: value below which a given % of data falls
```

Your own [`../Deep Learning/Mathematics/README.md` section 1`](../Deep%20Learning/Mathematics/README.md)'s `info.ipynb` cell computing `df.kurt()` (kurtosis — a measure of how heavy a distribution's tails are relative to a normal distribution) on a dataset with an outlier is already a hands-on demonstration of why descriptive statistics beyond mean/variance matter: the "outliers" column in that example has the same mean-ish behavior as "normal" until you look at higher-order statistics like kurtosis, which reveals the outlier's disproportionate influence.

### Sampling and the Central Limit Theorem

You almost never observe an entire population — you observe a **sample** and infer properties of the population from it. The **Central Limit Theorem (CLT)** is what makes this inference mathematically tractable: regardless of the population's own distribution shape, the distribution of the *sample mean* (across many repeated samples) approaches a Normal distribution as sample size grows, with:

$$
\text{mean of sample means} = \mu, \qquad \text{standard deviation of sample means} = \frac{\sigma}{\sqrt{n}}
$$

**Why this is the single most important fact in classical statistics:** it means you can use Normal-distribution-based methods (confidence intervals, hypothesis tests) on sample *means* even when the underlying individual data points are not themselves Normally distributed — the CLT guarantees the *mean's* sampling distribution becomes approximately Normal regardless, given enough samples.

### Confidence intervals

A 95% confidence interval for a population mean, computed from a sample, is a range such that — if you repeated this exact sampling-and-interval-construction procedure many times — about 95% of the resulting intervals would contain the true population mean. It does **not** mean "95% probability the true mean is in this specific interval" (the true mean is a fixed number, not random — the randomness is in which interval you happened to get from your specific sample).

### Hypothesis testing

```text
1. State a null hypothesis (H0): the "nothing interesting is happening" baseline
   (e.g. "this new model's accuracy is THE SAME as the old model's")
2. State an alternative hypothesis (H1): what you suspect might actually be true
   (e.g. "the new model's accuracy is DIFFERENT from the old model's")
3. Collect data, compute a test statistic
4. Compute a p-value: IF H0 were actually true, what's the probability of seeing
   a result at least this extreme, just by chance?
5. If the p-value is below a chosen threshold (commonly 0.05), REJECT H0
```

### p-values and statistical significance — what they actually mean

A p-value of 0.03 means: "if there were truly no real difference, there'd be a 3% chance of seeing a difference this large (or larger) purely by random sampling variation." It does **not** mean "there's a 97% chance the effect is real," and it says nothing at all about how *large* or *practically important* the effect is — a tiny, practically meaningless difference can still be "statistically significant" with a large enough sample size.

### Type I and Type II errors

```text
Type I error (false positive):  reject H0 when H0 was actually true
                                ("the new model isn't really better, but you concluded it was")
Type II error (false negative): fail to reject H0 when H0 was actually false
                                ("the new model IS really better, but you failed to detect it")
```

This is the exact same precision/recall-style trade-off from [`../Machine-Learning/03-model-evaluation-and-tuning.md`](../Machine-Learning/03-model-evaluation-and-tuning.md), applied to statistical decisions instead of classifier predictions — lowering your significance threshold (e.g. requiring p < 0.01 instead of p < 0.05) reduces Type I errors but increases Type II errors, the same kind of trade-off as adjusting a classification threshold.

### Correlation vs. regression, and the thing both get confused with causation

```text
Correlation:  a single number (-1 to 1) summarizing how two variables move together
Regression:   models one variable AS A FUNCTION OF another (or several) — see
              ../Machine-Learning/02-classic-algorithms.md's logistic regression for the
              classification analog of this same underlying linear-modeling idea
```

**Correlation (or even a fitted regression relationship) does not establish causation.** Two variables can be correlated because one causes the other, because both are caused by a third factor, or by pure coincidence in a specific sample — distinguishing these requires experimental design (controlled, randomized conditions), not just observed statistical association.

### A/B testing — hypothesis testing applied to a real product decision

```text
Randomly split users into group A (current version) and group B (new version)
Measure a metric (click-through rate, conversion rate) in each group
Run a hypothesis test: is the observed difference in that metric larger than what random
  sampling variation alone would plausibly produce?
If yes (statistically significant AND practically meaningful) → ship the change
```

This is the practical, product-facing application of everything else in this file — the exact same p-value/significance machinery, aimed at a business decision instead of a scientific claim.

## Common Misconceptions

- **"A p-value of 0.04 means there's a 96% chance the effect is real."** A p-value is a statement about how surprising the data would be *if the null hypothesis were true* — it is not the probability that the null hypothesis (or its alternative) is true.
- **"Statistical significance means the effect matters practically."** A large enough sample can make even a tiny, practically irrelevant effect statistically significant — always check effect size alongside significance, not significance alone.
- **"Correlation strongly implies causation if the correlation coefficient is high."** No correlation coefficient, however large, by itself rules out confounding variables or reverse causation.

## Summary

The CLT justifies using Normal-based inference on sample means from non-Normal populations; confidence intervals and hypothesis tests quantify and bound the uncertainty in conclusions drawn from sample data; p-values measure surprise under the null hypothesis, not the probability of truth; A/B testing is this whole framework applied directly to product decisions.

## Next

[`05-distributions.md`](./05-distributions.md).

## Practice

[`../Exercises/mathematics-statistics.md`](../Exercises/mathematics-statistics.md).
