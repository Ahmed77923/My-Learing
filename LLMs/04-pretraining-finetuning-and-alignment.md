# Pretraining, Fine-Tuning, and Alignment

## Introduction

A freshly pretrained LLM is good at one specific thing — predicting the statistically likely next token — and that is not automatically the same thing as "being a helpful assistant." This file covers the full pipeline that takes a base model from raw next-token prediction to something that follows instructions, refuses harmful requests, and behaves the way products like chat assistants need it to.

## Prerequisites

[`03-gpt-bert-and-model-families.md`](./03-gpt-bert-and-model-families.md).

## Core Concepts

### Pretraining and next-token prediction

Pretraining trains the full transformer ([`02-transformer-architecture.md`](./02-transformer-architecture.md)) on a next-token prediction objective over a massive, largely unlabeled text corpus:

$$
\mathcal{L} = -\sum_{t} \log P(x_t \mid x_1, \ldots, x_{t-1})
$$

— minimize the (cross-entropy, see [`../Deep Learning/01-neural-network-foundations.md`](../Deep%20Learning/01-neural-network-foundations.md)) negative log-probability the model assigns to the *actual* next token, given everything before it, averaged over every position in every training document. This is **self-supervised**: no human ever labels "the correct next word" — the label is just whatever word actually came next in real text, which is why pretraining can scale to effectively the entire readable internet as training data.

**What this objective produces, and what it doesn't:** a model that's extremely good at producing plausible-sounding continuations of text — but "plausible continuation of an internet document" is not the same objective as "correct, helpful answer to a user's question." A base model asked a question is just as likely to continue with *more questions* (because that's a plausible continuation of a document containing a question) as to answer it. This gap is exactly what the rest of this pipeline exists to close.

### Fine-tuning

Fine-tuning continues training a pretrained model on a smaller, more specific dataset, adjusting its weights (fully or partially — see LoRA below) toward a narrower task or behavior than raw next-token prediction on generic text. This is the exact same concept as [`../Computer-Vision/03-architectures-resnet18.md`](../Computer-Vision/03-architectures-resnet18.md)'s transfer learning, just applied to language models instead of image classifiers — and the same feature-extraction-vs-full-fine-tuning spectrum applies here too.

### Instruction tuning

A specific, important kind of fine-tuning: train on (instruction, desired response) pairs — "Summarize this text" → a good summary; "Write a Python function that..." → correct code — so the model learns the *behavior pattern* of following an instruction and producing a direct, on-task response, rather than merely continuing text plausibly. This is the single biggest step in turning a base model into something that behaves like an assistant rather than an autocomplete engine.

### RLHF — Reinforcement Learning from Human Feedback

```text
1. Collect human preference data: for a given prompt, humans compare two model outputs
   and indicate which is better.
2. Train a REWARD MODEL to predict that human preference score from a (prompt, response) pair.
3. Use reinforcement learning (commonly PPO) to fine-tune the LLM to produce responses
   that the reward model scores highly — i.e., optimize the LLM's outputs against a learned
   proxy for "what humans actually prefer," rather than against next-token prediction accuracy.
```

RLHF directly targets qualities that are hard to specify as a simple loss function — helpfulness, harmlessness, tone — by learning them implicitly from human comparisons rather than trying to hand-write a differentiable objective for "be helpful."

### DPO — Direct Preference Optimization

RLHF's three-stage pipeline (train a reward model, then run RL against it) is complex and can be unstable to train. **DPO** reformulates the same preference-learning goal as a single, more directly optimizable loss computed straight from the preference pairs, without training a separate reward model or running full reinforcement learning. In practice, DPO is often simpler to implement and tune while achieving comparable alignment results to RLHF — a meaningful, widely-adopted simplification of the same underlying goal (make the model's outputs match human preferences).

### LoRA — Low-Rank Adaptation

Full fine-tuning updates *every* parameter in a model that might have tens of billions of them — expensive in compute and memory, and you need a full separate copy of the weights per fine-tuned variant. **LoRA** instead freezes the original pretrained weights entirely and injects small, trainable low-rank matrices alongside specific layers (commonly the attention projections):

$$
W' = W_{\text{frozen}} + \underbrace{BA}_{\text{low-rank}, \ B \in \mathbb{R}^{d \times r},\ A \in \mathbb{R}^{r \times d},\ r \ll d}
$$

Only $A$ and $B$ (far fewer parameters than $W$, since $r$ is small — commonly 4 to 64) are trained; $W_{\text{frozen}}$ never changes. This dramatically cuts the number of trainable parameters and the memory needed to fine-tune (no need to store optimizer state for the full weight matrix), while empirically matching full fine-tuning's quality closely for many tasks. The direct analogy to [`../Computer-Vision/03-architectures-resnet18.md`](../Computer-Vision/03-architectures-resnet18.md): LoRA is architecturally closer to "partial fine-tuning," but instead of freezing/unfreezing whole existing layers, it adds small new trainable components alongside frozen ones.

### QLoRA — LoRA plus quantization

QLoRA combines LoRA with **quantization** (next) of the frozen base model: load the large pretrained model's weights in a compressed, lower-precision format (commonly 4-bit) to drastically cut memory usage, then apply LoRA's small trainable low-rank matrices (kept at higher precision for training stability) on top. This is what makes fine-tuning a large model feasible on a single consumer GPU rather than requiring a multi-GPU server.

### Quantization

Model weights are normally stored as 32-bit or 16-bit floating point numbers. **Quantization** represents them with fewer bits (commonly 8-bit integers, or 4-bit for aggressive compression), trading a small amount of numerical precision for a large reduction in memory footprint and often faster inference:

```text
FP32 (32 bits/weight) → FP16/BF16 (16 bits) → INT8 (8 bits) → INT4 (4 bits)
     largest, most precise                                    smallest, least precise
```

This is the single most important technique for running large models on limited hardware (consumer GPUs, even CPUs) — [`08-running-and-deploying-llms.md`](./08-running-and-deploying-llms.md) covers this concretely with Ollama, which quantizes models by default for exactly this reason.

## Technical Details — the full pipeline, assembled

```text
Massive raw text corpus
      ↓  (next-token prediction, self-supervised)
Pretrained base model           ← good at plausible continuation, not instruction-following
      ↓  (instruction tuning: (instruction, response) pairs)
Instruction-tuned model          ← follows instructions directly
      ↓  (RLHF or DPO: human preference data)
Aligned / "chat" model           ← matches human preferences for helpfulness, tone, safety
      ↓  (optional: LoRA/QLoRA fine-tuning on a specific domain/task)
Specialized deployed model
```

Every public "chat" model you've ever used (the kind this entire repository's AI-stack discussion assumes) went through something resembling this full pipeline, not just the pretraining step.

## Common Misconceptions

- **"Fine-tuning and RLHF/DPO do the same job."** Fine-tuning (including instruction tuning) teaches *what* to do; RLHF/DPO further shape *how* to do it according to subtler human preferences that are hard to specify as direct training examples.
- **"LoRA produces a strictly worse model than full fine-tuning."** For many practical tasks it performs comparably, at a small fraction of the memory and compute cost — it's a genuine trade-off, not a free lunch, but not simply "worse."
- **"Quantization always meaningfully hurts output quality."** For many models, 8-bit (and often 4-bit) quantization produces output very close to the full-precision version, which is why it's the default for most local-inference tooling — meaningful degradation tends to show up more at the most aggressive compression levels or for less robust models.

## Summary

Pretraining teaches raw language modeling at massive scale; instruction tuning and RLHF/DPO teach the model to actually behave like a helpful, aligned assistant; LoRA/QLoRA and quantization are the practical techniques that make fine-tuning and running these models feasible without massive dedicated infrastructure.

## Next

[`05-inference-and-sampling.md`](./05-inference-and-sampling.md) — how a trained, aligned model actually generates text at request time.

## Practice

[`../Exercises/llms.md`](../Exercises/llms.md) — training pipeline section.
