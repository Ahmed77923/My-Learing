# Probability

## Introduction

Probability formalizes reasoning under uncertainty — essential for understanding classification outputs (a softmax *is* a probability distribution, [`../Deep Learning/01-neural-network-foundations.md`](../Deep%20Learning/01-neural-network-foundations.md)), generative models, and the statistical testing in [`04-statistics-and-hypothesis-testing.md`](./04-statistics-and-hypothesis-testing.md).

## Prerequisites

None, though [`../Mathematics-Statistics/02-calculus-and-optimization.md`](./02-calculus-and-optimization.md) helps for continuous distributions.

## Core Concepts

### Events and basic probability

$$
0 \le P(A) \le 1, \qquad P(\text{certain event}) = 1, \qquad P(\text{impossible event}) = 0
$$

### Independent events

Two events are **independent** if knowing one occurred gives you no information about whether the other occurred: $P(A \cap B) = P(A) \cdot P(B)$. This is the exact assumption Naive Bayes ([`../NLP/03-traditional-ml-for-nlp.md`](../NLP/03-traditional-ml-for-nlp.md)) makes about words in a document — an assumption that's literally false for real language, but useful anyway, as that file explains.

### Conditional probability

$$
P(A \mid B) = \frac{P(A \cap B)}{P(B)}
$$

"The probability of $A$, given that we already know $B$ happened." This is the foundational concept behind every classifier's output: $P(\text{class} \mid \text{features})$ is exactly what a trained classifier estimates.

### Bayes' Theorem

$$
P(A \mid B) = \frac{P(B \mid A) \, P(A)}{P(B)}
$$

Bayes' theorem lets you flip a conditional probability around — critically useful because $P(B \mid A)$ is often much easier to estimate from data than $P(A \mid B)$ directly. Naive Bayes ([`../NLP/03-traditional-ml-for-nlp.md`](../NLP/03-traditional-ml-for-nlp.md)) is named for exactly this: it estimates $P(\text{words} \mid \text{class})$ from training data (easy — just count word frequencies per class) and uses Bayes' theorem to flip that into the actually-needed $P(\text{class} \mid \text{words})$.

```text
Worked example: a rare disease affects 1% of a population. A test is 95% accurate (both for
true positives and true negatives). Given a POSITIVE test result, what's the actual probability
of having the disease?

P(disease) = 0.01,  P(positive | disease) = 0.95,  P(positive | no disease) = 0.05

P(positive) = P(positive|disease)P(disease) + P(positive|no disease)P(no disease)
            = 0.95(0.01) + 0.05(0.99) = 0.0095 + 0.0495 = 0.059

P(disease | positive) = (0.95 × 0.01) / 0.059 ≈ 0.161
```

**The counterintuitive result worth internalizing:** despite a 95%-accurate test, a positive result only means a ~16% actual chance of having the disease — because the disease is rare, most positive results are false positives from the much larger healthy population. This exact reasoning is why [`../Machine-Learning/03-model-evaluation-and-tuning.md`](../Machine-Learning/03-model-evaluation-and-tuning.md) insists that accuracy alone is dangerous under class imbalance — this worked example is the mathematical reason why.

### Random variables

A random variable assigns a number to the outcome of a random process — **discrete** (countable outcomes, e.g. number of detections YOLO finds in a frame) or **continuous** (any value in a range, e.g. a model's confidence score). [`05-distributions.md`](./05-distributions.md) covers the specific named distributions random variables commonly follow.

### Expectation and variance

$$
E[X] = \sum_i x_i P(x_i) \quad \text{(discrete)}, \qquad \text{Var}(X) = E[(X - E[X])^2]
$$

Expectation is the long-run average value; variance measures spread around that average. Your own `Sourse/pandes.py` computes exactly this kind of expected value directly: `won_30pct = 52 * 0.30` is $E[X] = n \cdot p$ for a binomial random variable (covered fully in [`05-distributions.md`](./05-distributions.md)) — the expected number of successful deals out of 52 weekly attempts at a 30% success rate.

## Technical Details — where probability shows up across this repository

```text
Softmax output (../Deep Learning/01, ../NLP/06):  a probability distribution over classes
Dropout (../Deep Learning/02):                     each neuron independently "dropped" with probability p
Naive Bayes (../NLP/03):                           Bayes' theorem + conditional independence assumption
Sampling/temperature (../LLMs/05):                  sampling the next token FROM a probability distribution
RAG retrieval scores:                              not literally probabilities, but same comparison logic
```

## Common Misconceptions

- **"A 95%-accurate test means a positive result has a 95% chance of being correct."** The worked Bayes' theorem example above shows exactly why this is false when the condition being tested for is rare — always account for the base rate (prior probability), not just the test's own accuracy.
- **"Independence is usually a safe assumption to make about real-world features."** It's a strong, frequently-false simplifying assumption (as in Naive Bayes) — useful when it makes a model tractable and the resulting errors don't change the practically important outcome, not something to assume by default.

## Summary

Bayes' theorem lets you compute the probability you actually want from the probability you can more easily estimate from data; the disease-testing example demonstrates why base rates matter enormously and why accuracy alone misleads under class imbalance; expectation and variance summarize a random variable's central tendency and spread.

## Next

[`04-statistics-and-hypothesis-testing.md`](./04-statistics-and-hypothesis-testing.md).

## Practice

[`../Exercises/mathematics-statistics.md`](../Exercises/mathematics-statistics.md).
