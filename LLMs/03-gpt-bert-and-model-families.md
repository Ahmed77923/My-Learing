# GPT, BERT, and Model Families

## Introduction

[`../NLP/06-transformers-for-nlp.md`](../NLP/06-transformers-for-nlp.md) introduced the encoder-only/decoder-only/encoder-decoder split at a conceptual level. This file goes deeper into what that choice implies in practice, and introduces context windows and model scale — the two properties that most determine what an LLM can actually be used for.

## Prerequisites

[`02-transformer-architecture.md`](./02-transformer-architecture.md), [`../NLP/06-transformers-for-nlp.md`](../NLP/06-transformers-for-nlp.md).

## Core Concepts

### Decoder-only LLMs — why this family dominates modern LLMs specifically

Nearly every well-known modern LLM (the GPT family, LLaMA, Mistral, and most others) is decoder-only. The reason is the training objective it enables: **next-token prediction** on raw, unlabeled text is a training signal available in effectively unlimited quantity (any text corpus at all), which is exactly what makes pretraining at massive scale ([`04-pretraining-finetuning-and-alignment.md`](./04-pretraining-finetuning-and-alignment.md)) feasible. BERT's masked-language-modeling objective also uses unlabeled text, but a decoder-only model's objective is simultaneously its *pretraining* objective and its *actual deployed use case* (generating text, one token at a time) — there's no architectural mismatch between how it was trained and how it's used, which simplifies the entire pipeline.

### Why BERT-style models are still used, just for different jobs

Encoder-only models remain the right choice for tasks that need a single, fixed-size, bidirectional understanding of a complete input rather than open-ended generation: classification, NER, extractive QA ([`../NLP/05-advanced-nlp-tasks.md`](../NLP/05-advanced-nlp-tasks.md)), and — importantly for later in this repository — producing high-quality embeddings for retrieval ([`../RAG/02-embeddings-and-vector-databases.md`](../RAG/02-embeddings-and-vector-databases.md)) is frequently done with encoder-style models, *not* decoder-only LLMs, because bidirectional context tends to produce better representations for similarity/retrieval purposes than causally-masked (left-to-right only) representations do.

### The context window

A transformer's self-attention computes pairwise interactions between every pair of tokens in the input — this means compute and memory for attention scale roughly quadratically with sequence length, which is precisely why every LLM has a hard limit on how many tokens it can process at once: the **context window**.

```text
Context window of 8,000 tokens means:
  (prompt tokens) + (conversation history) + (any retrieved documents, see ../RAG/) +
  (the response being generated) must ALL fit within 8,000 tokens combined.
```

**The practical consequence that matters most for RAG and agents:** a long conversation, or a large retrieved document set, can silently exceed the context window — when that happens, something has to be truncated (usually the oldest conversation turns, or the least relevant retrieved chunks), and if you don't manage this deliberately, you can lose exactly the information you needed. This is a direct, load-bearing concern in [`../RAG/01-ingestion-and-chunking.md`](../RAG/01-ingestion-and-chunking.md) (why chunk size matters) and in agent design ([`../AI-Agents/README.md`](../AI-Agents/README.md), memory management).

**Techniques for longer context** (at a conceptual level — implementation varies by model): modified attention patterns that don't compute every pairwise interaction (sparse/local attention), and positional encoding schemes designed to generalize beyond the lengths seen during training (e.g. RoPE, Rotary Position Embeddings) — these are active research areas, and context window sizes have grown substantially across model generations as a direct result.

### Model scale, and what actually grows with it

```text
Parameters:    total count of learnable weights (embedding tables, attention matrices,
               feed-forward layers, as computed in 02-transformer-architecture.md)
Training data: total tokens the model was pretrained on
Compute:       total FLOPs spent on training (roughly, parameters × data × a constant)
```

Empirically (this is sometimes called a "scaling law"), model quality on next-token prediction tends to improve smoothly and predictably as all three of these are scaled up together — this predictability is part of why large labs invest in ever-larger pretraining runs: the relationship between compute spent and resulting capability is, within limits, foreseeable in advance, unlike many other ML modeling decisions.

### Open-source vs. closed/proprietary models — a real practical distinction

```text
Closed/API-only:  you send a request to a hosted endpoint, get a response back. No access to
                  weights, can't run locally, can't fine-tune the base weights yourself
                  (though some providers offer managed fine-tuning).

Open-weight:      the trained weights are downloadable; you can run the model yourself
                  (locally or on your own infrastructure), inspect it, and fine-tune it directly.
                  See 08-running-and-deploying-llms.md for concretely doing this with Ollama/HF.
```

This distinction matters for privacy (sending sensitive data to a third-party API vs. keeping everything local), cost structure (per-token API billing vs. your own compute), and customizability (fine-tuning your own copy vs. working within whatever customization an API provider exposes).

## Common Misconceptions

- **"A bigger context window means the model 'remembers' better."** It means more tokens *fit* in a single request — it says nothing about whether the model attends to distant tokens as effectively as nearby ones (there's real, measured evidence that models can attend unevenly across a long context, sometimes called the "lost in the middle" effect).
- **"BERT is obsolete now that GPT-style LLMs exist."** For many classification/retrieval/embedding tasks, encoder-style models remain simpler, cheaper, and often *better suited* than using a much larger decoder-only LLM for the same job.
- **"Open-weight models are always worse than the best closed models."** The gap varies by task and has narrowed substantially over time for many use cases — "open vs. closed" and "better vs. worse" are two separate axes, not the same choice.

## Summary

Decoder-only models dominate modern LLMs because next-token prediction is simultaneously their training objective and their deployed function; encoder-only models remain the right tool for classification, NER, and embeddings. Context window size is a hard, architecturally-rooted constraint with direct consequences for RAG and agents; model scale (parameters, data, compute) predictably correlates with capability.

## Next

[`04-pretraining-finetuning-and-alignment.md`](./04-pretraining-finetuning-and-alignment.md) — how a model actually gets from "predicts the next token" to "follows instructions helpfully."

## Practice

[`../Exercises/llms.md`](../Exercises/llms.md) — model families section.
