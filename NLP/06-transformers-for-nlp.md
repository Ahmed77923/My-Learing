# Transformers for NLP

## Introduction

[`04-deep-learning-for-nlp.md`](./04-deep-learning-for-nlp.md) ended with attention bolted onto an RNN to fix long-range dependency problems, but RNNs still process tokens sequentially — slow to train, hard to parallelize. The 2017 "Attention Is All You Need" paper asked: what if attention is the *entire* mechanism, with no recurrence at all? The answer is the **Transformer**, and it is the architecture underneath essentially every modern NLP system and every LLM in [`../LLMs/`](../LLMs/README.md). This file covers it at the depth needed to understand NLP tasks; [`../LLMs/02-transformer-architecture.md`](../LLMs/02-transformer-architecture.md) goes further into the specifics that matter for large-scale language modeling.

## Prerequisites

[`04-deep-learning-for-nlp.md`](./04-deep-learning-for-nlp.md) (attention), [`../Deep Learning/01-neural-network-foundations.md`](../Deep%20Learning/01-neural-network-foundations.md) (softmax, matrix multiplication as a layer).

## Core Concepts

### Self-attention — attention applied within one sequence

[`04`](./04-deep-learning-for-nlp.md)'s attention let a *decoder* look at an *encoder's* outputs. **Self-attention** applies the same idea *within* a single sequence: every token attends to every other token in the same sequence (including itself) to build a representation that incorporates relevant context from anywhere in the sequence, regardless of distance.

For each token, three vectors are computed by multiplying its embedding by three learned weight matrices:

$$
Q = XW_Q, \quad K = XW_K, \quad V = XW_V
$$

$$
\text{Attention}(Q, K, V) = \text{softmax}\left(\frac{QK^T}{\sqrt{d_k}}\right)V
$$

```text
Query (Q):  "what am I looking for?"           — this token's request
Key (K):    "what do I contain?"               — every token's advertisement of its content
Value (V):  "what do I actually offer?"        — every token's actual content to be aggregated
```

$QK^T$ computes a similarity score between every pair of tokens' query and key vectors (a dot product — see [`../Mathematics-Statistics/01-linear-algebra.md`](../Mathematics-Statistics/01-linear-algebra.md)); dividing by $\sqrt{d_k}$ (the key dimension) keeps the scores from growing too large as dimensionality increases, which would otherwise push the softmax into a near one-hot, hard-to-train regime (the same numerical-stability concern as [`../Deep Learning/Mathematics/README.md` section 61](../Deep%20Learning/Mathematics/README.md)). The softmax turns scores into a probability distribution over "how much attention to pay to each other token," and the final matrix multiplication with $V$ aggregates each token's representation as a weighted sum of every token's value vector, weighted by that attention distribution.

**Why this fixes the RNN's core limitation:** every token can attend directly to every other token in a single operation — no sequential dependency, no information bottleneck from forcing everything through one hidden state passed step by step, and (crucially for training speed) every token's attention computation can run in parallel.

### Multi-head attention

Instead of computing one attention operation, compute several ("heads") in parallel, each with its own learned $W_Q, W_K, W_V$, then concatenate their outputs:

```text
Head 1 might learn to attend to syntactic relationships (subject-verb agreement)
Head 2 might learn to attend to coreference (which pronoun refers to which noun)
```

No one explicitly assigns heads these roles — this specialization, when it emerges, is a learned byproduct of training, discovered by inspecting trained models' attention patterns after the fact, not designed in up front.

### Positional encoding — why it's needed at all

Self-attention, as described above, has no inherent notion of token *order* — it's a function over a *set* of tokens, not a sequence (swapping two tokens' positions would produce a correspondingly swapped, but otherwise identical, result). Since word order obviously matters for meaning, the transformer adds a **positional encoding** vector to each token's embedding before attention, injecting position information explicitly:

$$
PE_{(pos, 2i)} = \sin\left(\frac{pos}{10000^{2i/d}}\right), \qquad PE_{(pos, 2i+1)} = \cos\left(\frac{pos}{10000^{2i/d}}\right)
$$

The original transformer paper used these fixed sine/cosine functions at different frequencies specifically so that the *relative* distance between two positions is encoded in a consistent way regardless of absolute position, and so the model could in principle generalize to sequence lengths longer than anything seen in training. Many modern models instead use **learned** positional embeddings (a trainable lookup table, just like word embeddings), which can perform better in practice but doesn't have that length-generalization property for free.

### Encoder, decoder, and encoder-decoder architectures

```text
Encoder-only (e.g. BERT):          reads the whole input bidirectionally, produces contextual
                                     representations — good for classification, NER, extractive QA
Decoder-only (e.g. GPT):            reads left-to-right only (causal/masked self-attention — each
                                     token can only attend to EARLIER tokens), generates text one
                                     token at a time — good for open-ended generation
Encoder-decoder (e.g. the original  encoder reads the source, decoder generates the target,
  Transformer, T5):                 attending back to the encoder's output — good for translation,
                                     summarization: tasks that transform one sequence into another
```

**The crucial architectural difference between BERT-style and GPT-style self-attention:** BERT's encoder lets every token attend to every other token, both before and after it in the sequence (bidirectional) — appropriate because BERT isn't *generating* text, just building a representation of text it already fully has. GPT's decoder uses **causal masking**: when computing attention for token $t$, positions after $t$ are masked out (forced to zero attention weight) — this is required for generation to make sense at all, since at generation time, the tokens after the current position don't exist yet.

### BERT, in a bit more detail

BERT (Bidirectional Encoder Representations from Transformers) is pretrained with a **masked language modeling** objective: randomly hide ~15% of input tokens and train the model to predict them from the surrounding (bidirectional) context — this is a self-supervised task, needing no manual labels, generated automatically from any large text corpus. The resulting contextual embeddings are then **fine-tuned** (see [`../LLMs/04-pretraining-finetuning-and-alignment.md`](../LLMs/04-pretraining-finetuning-and-alignment.md)) on a specific downstream task (classification, NER, extractive QA) by adding a small task-specific output layer on top.

### GPT, in a bit more detail

GPT (Generative Pretrained Transformer) is pretrained with **next-token prediction**: given all previous tokens, predict the next one. This objective is directly generative by construction — a model trained this way can produce text one token at a time, each new token conditioned on everything generated so far. [`../LLMs/`](../LLMs/README.md) covers this family in much greater depth, since this exact objective is the foundation of every modern LLM.

### Hugging Face Transformers — using these models in practice

```python
from transformers import pipeline

classifier = pipeline("sentiment-analysis")
classifier("This repository turned out better than I expected.")
# [{'label': 'POSITIVE', 'score': 0.999...}]
```

The Hugging Face `transformers` library provides pretrained BERT/GPT-family models (and thousands of fine-tuned variants) behind a consistent, high-level API — the `pipeline` abstraction above hides tokenization, model loading, and output post-processing behind one function call, which is the fastest path to using a transformer without implementing attention yourself. See [`07-libraries-nltk-spacy-sklearn-gensim-hf.md`](./07-libraries-nltk-spacy-sklearn-gensim-hf.md) for more, and [`../LLMs/08-running-and-deploying-llms.md`](../LLMs/08-running-and-deploying-llms.md) for using it with much larger, generative models.

## Common Misconceptions

- **"Self-attention automatically knows word order."** It doesn't — positional encoding is a separate, necessary addition, not an inherent property of attention.
- **"BERT and GPT are the same architecture, just trained differently."** Their self-attention is structurally different (bidirectional vs. causally masked) — this isn't just a training detail, it's why BERT can't naturally generate text left-to-right and GPT can't naturally use future context the way BERT does.
- **"More attention heads is strictly better."** Each head splits the same total model dimension, so more heads with no other architectural change means each head gets a narrower slice to work with — there's a real trade-off, not a free improvement.

## Summary

Self-attention lets every token directly incorporate context from every other token, computed in parallel rather than sequentially; positional encoding restores the word-order information attention alone discards; encoder-only (BERT), decoder-only (GPT), and encoder-decoder architectures are the three structural variants, matched to understanding-focused, generation-focused, and transformation-focused tasks respectively.

## Next

[`../LLMs/README.md`](../LLMs/README.md) — scaling the decoder-only (GPT-style) branch of this architecture up dramatically, with the full pretraining → fine-tuning → alignment → deployment pipeline.

## Practice

[`../Exercises/nlp.md`](../Exercises/nlp.md) — transformers section. Project: [Project 8 — transformer-based text classification](../Projects/06-nlp-project-curriculum.md).
