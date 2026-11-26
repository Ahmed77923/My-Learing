# Inference and Sampling

## Introduction

[`02-transformer-architecture.md`](./02-transformer-architecture.md) ended with a softmax producing a probability distribution over the *next* token. This file covers what actually happens from there: how one token gets chosen, how that feeds back in to generate the next one, and the parameters you control to shape that process.

## Prerequisites

[`02-transformer-architecture.md`](./02-transformer-architecture.md), [`03-gpt-bert-and-model-families.md`](./03-gpt-bert-and-model-families.md) (context window).

## Core Concepts

### Autoregressive generation

```text
1. Feed the prompt's tokens through the model → get a probability distribution over the next token.
2. Sample (see below) one token from that distribution.
3. Append the chosen token to the sequence.
4. Feed the EXTENDED sequence back through the model → get a new distribution for the token after that.
5. Repeat until a stop condition (a special end-of-sequence token, or a max-length limit).
```

This is why generation is inherently sequential and token-by-token — each new token's prediction depends on every token generated so far, including ones the model itself just produced. This also directly explains why longer generations take proportionally longer: it's not one forward pass, it's one forward pass *per output token* (though optimizations like KV-caching avoid recomputing attention for already-processed tokens from scratch each step).

### Greedy decoding — the simplest, usually worst, choice

Always pick the single highest-probability next token. Deterministic, but prone to repetitive, bland output — greedy decoding has no mechanism to recover from a locally-optimal-but-globally-poor choice, and tends to fall into repetition loops ("the the the...") on some models/prompts.

### Temperature

Before sampling, the raw output scores (**logits**) are divided by a temperature $T$ before the softmax:

$$
P(x_i) = \frac{e^{z_i / T}}{\sum_j e^{z_j / T}}
$$

```text
T → 0:    distribution sharpens toward the single highest-probability token (approaches greedy)
T = 1:    the model's "natural," unmodified probability distribution
T → ∞:    distribution flattens toward uniform — every token becomes nearly equally likely (near-random)
```

**Why this matters practically:** low temperature (e.g. 0.1–0.3) is right for tasks needing consistency and correctness (code generation, factual extraction, the kind of structured output in [`06-prompting-and-tool-use.md`](./06-prompting-and-tool-use.md)); higher temperature (e.g. 0.7–1.0) is right for tasks wanting variety and creativity (brainstorming, creative writing) — there is no single "best" temperature, only a best temperature *for a given task's actual requirements*.

### Top-k sampling

Restrict sampling to only the $k$ highest-probability tokens (re-normalize their probabilities to sum to 1, then sample from just that restricted set). This prevents an extremely unlikely, nonsensical token from ever being chosen just because temperature flattened the distribution enough to give it a nonzero chance — a direct, blunt cutoff on how far into the "unlikely tail" sampling is allowed to reach.

### Top-p (nucleus) sampling

Instead of a fixed count $k$, restrict sampling to the smallest set of tokens whose cumulative probability exceeds a threshold $p$ (e.g. 0.9):

```text
Sorted probabilities: [0.4, 0.3, 0.15, 0.08, 0.04, 0.03, ...]
Cumulative:            [0.4, 0.7, 0.85, 0.93, ...]
p = 0.9 → keep the first 4 tokens (cumulative just crossed 0.9), discard the rest
```

**Why top-p is often preferred over a fixed top-k:** the "right" number of plausible next tokens genuinely varies by context — sometimes only 2 tokens are remotely reasonable (very constrained continuations), sometimes 50 are (very open-ended ones). A fixed $k$ can't adapt to that; top-p's threshold naturally includes few tokens when the model is confident and many when it's uncertain, which better matches the actual shape of the distribution at each step.

### Combining temperature, top-k, and top-p

These three are typically applied together, not as alternatives: temperature reshapes the distribution's overall sharpness, then top-k and/or top-p truncate which tokens are even eligible to be sampled from that reshaped distribution. Most LLM APIs expose all three as independent, combinable parameters.

### Context window, revisited at the inference level

Every token fed in (system prompt + conversation history + any retrieved context, see [`../RAG/`](../RAG/README.md)) and every token generated consumes space in the same fixed context window ([`03-gpt-bert-and-model-families.md`](./03-gpt-bert-and-model-families.md)). A request that exceeds the window typically either gets rejected outright or has its oldest content silently truncated, depending on the API/tooling — this is a hard, architecturally-rooted constraint you have to actively manage, not a soft guideline.

## Technical Details — why generation can't just "jump to the best full sentence"

It might seem like the model should search for the single most probable *entire sequence*, not just the most probable *next token* at each step greedily. In principle this is true, and techniques like **beam search** (keep several candidate partial sequences in parallel, extend each, prune to the best few at every step) approximate this better than pure greedy or pure sampling — but an exhaustive search over all possible sequences is computationally impossible (the number of possible sequences grows exponentially with length), so every practical decoding strategy is some approximation, trading search thoroughness against compute cost.

## Common Misconceptions

- **"Temperature 0 means the model is deterministic and always correct."** It means deterministic, not correct — a confidently wrong next-token choice is still picked every time at temperature 0, just reliably so.
- **"Higher temperature always means lower quality."** It means more variety, with an increased chance of implausible output — whether that's "worse" depends entirely on whether the task values consistency (code) or diversity (brainstorming).
- **"Top-k and top-p are two names for the same thing."** Top-k fixes a count; top-p fixes a cumulative probability mass — they produce different effective token sets depending on how peaked or flat the distribution is at a given step.

## Summary

Generation is autoregressive — one token at a time, each conditioned on everything before it, including its own prior outputs. Temperature controls overall randomness, top-k and top-p control which part of the distribution is eligible for sampling, and the context window is a hard ceiling on how much of all of this (prompt, history, retrieved context, output) can coexist in one request.

## Next

[`06-prompting-and-tool-use.md`](./06-prompting-and-tool-use.md) — shaping what goes *into* the model, now that you understand what happens once it's in.

## Practice

[`../Exercises/llms.md`](../Exercises/llms.md) — sampling section: try the same prompt at several temperature/top-p settings and compare outputs directly.
