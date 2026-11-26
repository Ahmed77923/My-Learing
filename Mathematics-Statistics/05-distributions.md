# Probability Distributions

**Status: repo-grounded** for the Binomial and Uniform sections, from your own [`../Sourse/pandes.py`](../Sourse/pandes.py).

## Introduction

A probability distribution describes how probability is spread across a random variable's possible values. Different real-world processes naturally produce different distribution *shapes* — recognizing which shape fits a given situation is most of the practical skill here.

## Prerequisites

[`03-probability.md`](./03-probability.md).

## Core Concepts

### Uniform Distribution — your own worked example

```python
from scipy.stats import uniform

min_time, max_time = 0, 30
wait_dist = uniform(loc=min_time, scale=max_time - min_time)

prob_less_5 = wait_dist.cdf(5)             # P(wait < 5 minutes)
prob_between_10_20 = wait_dist.cdf(20) - wait_dist.cdf(10)
```

This is `Sourse/pandes.py`, unedited — modeling a wait time as uniformly distributed between 0 and 30 minutes. Every value in the range is **equally likely**; the `.cdf()` (cumulative distribution function) call answers "what's the probability the value is *at most* this number" — subtracting two CDF values, as in `prob_between_10_20`, gives the probability of landing in a specific interval, because $P(10 \le X \le 20) = P(X \le 20) - P(X \le 10)$.

### Binomial Distribution — your own worked example

```python
from scipy.stats import binom

deals = binom.rvs(n=3, p=0.3, size=52)        # simulate 52 weeks, 3 attempts/week, 30% success
prob_le_1 = binom.cdf(1, 3, 0.3)              # P(close ≤ 1 deal, out of 3 attempts)
won_30pct = 52 * 0.30                          # Expected value = n × p
```

This is `Sourse/pandes.py`, modeling a salesperson's weekly deal-closing. The Binomial distribution models **the number of successes in $n$ independent trials, each with success probability $p$**:

$$
P(X = k) = \binom{n}{k} p^k (1-p)^{n-k}, \qquad E[X] = np, \qquad \text{Var}(X) = np(1-p)
$$

Your own comment in that file (`won_30pct = 52 * 0.30`) is computing $E[X] = np$ directly — the expected number of successful deals across 52 weeks at a 30% per-attempt success rate, exactly the expectation formula from [`03-probability.md`](./03-probability.md).

### Bernoulli Distribution

The special case of Binomial with $n = 1$ — a single trial, success or failure (e.g. one email is spam or not, [`../NLP/03-traditional-ml-for-nlp.md`](../NLP/03-traditional-ml-for-nlp.md)'s binary classification target). Every binary classification label in this entire repository is, statistically, modeling a Bernoulli random variable.

### Poisson Distribution

Models the number of events occurring in a fixed interval of time or space, when events happen independently at a constant average rate $\lambda$:

$$
P(X = k) = \frac{\lambda^k e^{-\lambda}}{k!}, \qquad E[X] = \text{Var}(X) = \lambda
$$

A natural fit for "how many detections does YOLO find per frame, on average, in a scene with roughly constant object density" ([`../Computer-Vision/04-yolo-and-realtime-detection.md`](../Computer-Vision/04-yolo-and-realtime-detection.md)) — not something your current files explicitly model statistically, but a reasonable extension exercise over your own `YOLO/yolo-webcam/outputs/detections.csv`.

### Exponential Distribution

Models the *time between* events in a Poisson process (continuous analog of the geometric distribution) — e.g. time between consecutive car arrivals at an intersection, if arrivals follow a Poisson process. Characterized by the **memoryless property**: the probability of waiting an additional $t$ minutes doesn't depend on how long you've already waited — a distinctive, counterintuitive property worth knowing specifically because it's unusual (most real-world "waiting time" intuitions assume the opposite, that waiting longer makes the next arrival more imminent).

### Normal (Gaussian) Distribution

$$
f(x) = \frac{1}{\sigma\sqrt{2\pi}} e^{-\frac{(x-\mu)^2}{2\sigma^2}}
$$

The most important distribution in statistics, both because many real phenomena are approximately Normal and because of the Central Limit Theorem ([`04-statistics-and-hypothesis-testing.md`](./04-statistics-and-hypothesis-testing.md)): sample means tend toward Normal regardless of the underlying population's own distribution. Neural network weight initialization (not covered elsewhere in this repository's files, but standard practice) commonly draws from a Normal (or related) distribution specifically to keep initial activations in a well-behaved numerical range.

## Technical Details — matching a real-world process to a distribution, as a checklist

```text
Fixed number of yes/no trials, fixed success probability?        → Binomial (n=1: Bernoulli)
Counting events in a fixed time/space window, constant rate?     → Poisson
Time BETWEEN events in that same constant-rate process?          → Exponential
Every value in a known range equally likely?                     → Uniform
Sum/average of many small, independent random effects?           → Normal (via the CLT)
```

## Common Misconceptions

- **"The Exponential distribution's memoryless property matches real waiting-time intuition."** It deliberately doesn't — most real queues (buses, service lines) aren't memoryless in practice (waiting longer often does change your expectation of imminent arrival), which is exactly why checking a distribution's assumptions against the real process matters before applying it.
- **"Binomial and Poisson are interchangeable for 'counting' problems."** Binomial needs a fixed, known number of trials $n$; Poisson is for counting events in a continuous interval with no natural fixed "number of trials" — picking the wrong one misrepresents the actual random process.

## Summary

Each named distribution encodes a specific generative assumption about a real-world process (fixed trials, constant-rate events, time between events, equally-likely range, sum of many small effects) — your own `Sourse/pandes.py` already demonstrates two of these (Uniform, Binomial) applied to realistic business scenarios, which is the right habit to continue: always ask what generative process a distribution is assuming before using it.

## Practice

[`../Exercises/mathematics-statistics.md`](../Exercises/mathematics-statistics.md) — distributions section.
