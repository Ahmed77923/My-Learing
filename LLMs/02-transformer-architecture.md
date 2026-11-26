# The Transformer Architecture, in Full

## Introduction

[`../NLP/06-transformers-for-nlp.md`](../NLP/06-transformers-for-nlp.md) introduced self-attention, multi-head attention, and positional encoding. This file assembles those pieces into the complete transformer **block** that gets stacked dozens of times to build an actual LLM, and fills in the remaining pieces every real implementation needs: residual connections, layer normalization, and the feed-forward sublayer.

## Prerequisites

[`../NLP/06-transformers-for-nlp.md`](../NLP/06-transformers-for-nlp.md), [`01-tokenization-and-embeddings.md`](./01-tokenization-and-embeddings.md).

## Core Concepts

### One full transformer block

```text
Input embeddings (+ positional encoding)
      │
      ▼
┌─────────────────────────┐
│ Multi-Head Self-Attention│
└─────────────────────────┘
      │
      ▼
   Add residual connection (input + attention output)   ← same idea as ResNet, ../Computer-Vision/03
      │
      ▼
   Layer Normalization
      │
      ▼
┌─────────────────────────┐
│  Feed-Forward Network    │   (two Linear layers + an activation, applied per-position)
└─────────────────────────┘
      │
      ▼
   Add residual connection
      │
      ▼
   Layer Normalization
      │
      ▼
  Output (fed into the next stacked block)
```

A real LLM stacks this block dozens of times (GPT-3-scale models use 96 layers; smaller open models often use 12–32) — depth is exactly why the residual connections in this diagram are not optional: without them, training a network this deep would hit the same degradation and vanishing-gradient problems covered in [`../Computer-Vision/03-architectures-resnet18.md`](../Computer-Vision/03-architectures-resnet18.md) and [`../NLP/04-deep-learning-for-nlp.md`](../NLP/04-deep-learning-for-nlp.md), just in a transformer instead of a CNN or RNN.

### Residual connections in a transformer — the exact same idea, different architecture

$$
\text{output} = \text{LayerNorm}(x + \text{SelfAttention}(x))
$$

This is structurally identical to ResNet's $H(x) = F(x) + x$ from [`../Computer-Vision/03-architectures-resnet18.md`](../Computer-Vision/03-architectures-resnet18.md) — the attention sublayer only has to learn a useful *modification* to add to the input, not reconstruct the whole representation from scratch, and gradients have a direct path backward through the `+x` term regardless of how deep the stack gets.

### Layer normalization — why it's different from batch normalization

[`../Deep Learning/02-training-dynamics-and-regularization.md`](../Deep%20Learning/02-training-dynamics-and-regularization.md) covered batch normalization, which normalizes across the *batch* dimension for each feature. **Layer normalization** instead normalizes across the *feature* dimension, independently for each individual token/position:

$$
\text{LayerNorm}(x) = \gamma \cdot \frac{x - \mu}{\sqrt{\sigma^2 + \epsilon}} + \beta
$$

where $\mu$ and $\sigma^2$ are computed across that one token's feature vector, not across the batch. **Why transformers prefer this over batch norm:** sequence lengths vary across examples in a batch (sentences have different numbers of tokens), making a clean, consistent batch-dimension statistic awkward; layer norm's per-token computation sidesteps that entirely and doesn't depend on batch composition.

### The feed-forward sublayer

```python
import torch.nn as nn

feed_forward = nn.Sequential(
    nn.Linear(d_model, d_ff),     # expand, e.g. 768 -> 3072
    nn.GELU(),
    nn.Linear(d_ff, d_model),     # project back down, 3072 -> 768
)
```

Applied independently to each token position (no mixing across positions here — that's entirely attention's job). This sublayer is where a large fraction of a transformer's total parameters actually live (the expansion factor `d_ff / d_model` is commonly 4), and it's where most of the "knowledge" a pretrained model has memorized is generally believed to be stored, based on interpretability research examining what these layers activate on.

### Putting a complete decoder-only LLM together

```text
Token IDs
    │
    ▼
Embedding lookup + positional encoding
    │
    ▼
Transformer Block × N  (causal self-attention, as in ../NLP/06-transformers-for-nlp.md)
    │
    ▼
Final Layer Normalization
    │
    ▼
Linear projection to vocabulary size  (d_model -> vocab_size)
    │
    ▼
Softmax → probability distribution over the NEXT token
```

This final linear layer is often called the **language modeling head**, and in many implementations its weights are literally *tied* to the input embedding table (the same matrix, used both to look up input tokens and to project back to vocabulary-sized logits at the output) — a deliberate parameter-sharing choice that reduces total parameter count and tends to improve training.

## Technical Details — parameter count, and why scale matters

A rough parameter count for one transformer block: self-attention contributes $\approx 4 d_{model}^2$ parameters (the $W_Q, W_K, W_V$, and output projection matrices), and the feed-forward sublayer contributes $\approx 8 d_{model}^2$ (two linear layers with a 4x expansion). Multiply by the number of layers, add the embedding table ($vocab\_size \times d_{model}$), and you get the total parameter count — this arithmetic is literally why "scaling up" an LLM means increasing $d_{model}$, the number of layers, or both, and why it grows parameters roughly quadratically in $d_{model}$.

## Common Misconceptions

- **"Attention is the only thing that matters in a transformer; the feed-forward layers are just filler."** The feed-forward sublayers hold a large share of total parameters and a large share of what the model "knows" — attention mainly routes information between positions, the feed-forward layers do much of the actual per-position computation.
- **"Layer norm and batch norm are interchangeable."** They normalize along different axes, driven by a genuinely different motivation (variable sequence lengths), not a stylistic preference.
- **"The language modeling head is a completely separate set of learned weights from the embedding table."** In many architectures they're deliberately tied/shared — worth checking for any specific model you're inspecting, since it changes the actual parameter count.

## Next

[`03-gpt-bert-and-model-families.md`](./03-gpt-bert-and-model-families.md) — how this block is configured differently across model families, and what "context window" and "model scale" actually mean in practice.

## Practice

[`../Exercises/llms.md`](../Exercises/llms.md) — architecture section.
