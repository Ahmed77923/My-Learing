# Deep Learning for NLP: Sequence Models

## Introduction

[`03-traditional-ml-for-nlp.md`](./03-traditional-ml-for-nlp.md)'s bag-of-words approaches throw away word order entirely. Many language tasks genuinely need order and long-range context ("The movie, despite a slow first act and a budget that clearly ran out before the finale, was still the best thing I saw all year" — the sentiment word "best" is far from the negative-sounding setup, and a BoW model has no mechanism to track that relationship across the sentence). This file covers the sequence models built specifically to carry information across a sequence of tokens.

## Prerequisites

[`../Deep Learning/README.md`](../Deep%20Learning/README.md) (forward/backward propagation), [`02-text-representation.md`](./02-text-representation.md).

## Core Concepts

### Why feed-forward networks aren't enough for sequences

A plain feed-forward network ([`../Deep Learning/01-neural-network-foundations.md`](../Deep%20Learning/01-neural-network-foundations.md)) takes a fixed-size input and has no built-in notion of "earlier" vs. "later" — you'd have to pick a fixed maximum sentence length and pad/truncate everything to it, and the network would treat position 1 and position 50 as fundamentally different input slots rather than "the same kind of thing, just earlier or later in the sequence."

### Recurrent Neural Networks (RNNs)

An RNN processes a sequence one token at a time, maintaining a **hidden state** that's updated at each step and carries information forward:

$$
h_t = \tanh(W_h h_{t-1} + W_x x_t + b)
$$

```text
x1 → [RNN cell] → h1 ─┐
                       ├→ x2 → [RNN cell] → h2 ─┐
                                                 ├→ x3 → [RNN cell] → h3 → ... 
```

The same weights ($W_h$, $W_x$) are reused at every time step (**parameter sharing across time**, analogous to a CNN's filter being reused across spatial positions — see [`../Computer-Vision/01-image-fundamentals-and-cnns.md`](../Computer-Vision/01-image-fundamentals-and-cnns.md)). This is what lets an RNN handle sequences of any length with a fixed number of parameters.

### The vanishing gradient problem, for sequences specifically

Training an RNN uses **backpropagation through time**: unroll the recurrence across all time steps and apply the chain rule backward through that whole unrolled chain, exactly as in [`../Deep Learning/01-neural-network-foundations.md`](../Deep%20Learning/01-neural-network-foundations.md), just with "layers" now meaning "time steps." The problem: a long sequence (say, 100 words) unrolls into something like a 100-layer network, and the same vanishing-gradient issue that motivated [ResNet's residual connections](../Computer-Vision/03-architectures-resnet18.md) shows up here too — gradients from a loss at step 100 shrink exponentially by the time they reach step 1, so a plain RNN effectively "forgets" information from early in a long sequence by the time it reaches the end.

### LSTM — fixing vanishing gradients with gates

The Long Short-Term Memory (LSTM) cell adds a separate **cell state** and three learned **gates** that explicitly control what information to keep, discard, or output at each step:

```text
Forget gate: how much of the OLD cell state to keep vs. discard
Input gate:  how much of the NEW candidate information to add
Output gate: how much of the (updated) cell state to expose as this step's hidden output
```

The cell state update includes an additive term (not purely multiplicative, the way a plain RNN's recurrence is) — this additive path is structurally similar in spirit to ResNet's residual connection: it gives gradients a path to flow backward through many time steps without being forced through a repeated multiplication that shrinks them at every single step.

### GRU — a simplified LSTM

The Gated Recurrent Unit merges the LSTM's three gates into two (an update gate and a reset gate) and drops the separate cell state, using only the hidden state. It's computationally cheaper and often performs comparably to an LSTM — in practice, which one wins is empirical and dataset-dependent, not something you can confidently predict from architecture alone.

### What RNNs/LSTMs were used for, and their real limitation

```text
Text classification:  read the whole sequence, use the final hidden state as a summary
Sequence labeling:     (NER, POS tagging — 05-advanced-nlp-tasks.md) produce one output per input token
Sequence-to-sequence:  (translation, summarization) an encoder RNN reads the input,
                       a decoder RNN generates the output, one token at a time
```

**The limitation that mattered most:** RNNs process tokens strictly sequentially — token 50 can't be computed until token 49's hidden state exists. This makes RNNs slow to train on long sequences (no parallelism across the sequence dimension) and, in practice, still imperfect at capturing very long-range dependencies even with LSTM/GRU gating. This exact limitation is what directly motivated the **attention mechanism**, and then the transformer architecture that abandoned recurrence entirely.

### The attention mechanism — the pivotal idea

Instead of forcing all the information about a long input sequence through one fixed-size hidden state (passed step by step), **attention** lets a decoder step look back at *every* encoder position directly and learn how much to weight each one for the current output step:

$$
\text{context}_t = \sum_i \alpha_{t,i} \, h_i, \qquad \alpha_{t,i} = \text{softmax}_i(\text{score}(s_t, h_i))
$$

where $s_t$ is the decoder's current state, $h_i$ are all encoder hidden states, and $\alpha_{t,i}$ are the learned attention weights (summing to 1 across $i$, via softmax — the same softmax from [`../Deep Learning/01-neural-network-foundations.md`](../Deep%20Learning/01-neural-network-foundations.md)). This was originally introduced *on top of* RNN encoder-decoder models specifically to address the long-range dependency problem — and the next file, [`06-transformers-for-nlp.md`](./06-transformers-for-nlp.md), covers the architecture that emerged when researchers asked "what if we removed the RNN entirely and relied on attention alone?"

## Common Misconceptions

- **"LSTMs completely solve the vanishing gradient problem."** They substantially mitigate it, not eliminate it — extremely long sequences can still be challenging, which is part of why attention-based architectures ultimately displaced RNNs for most large-scale NLP.
- **"Attention was invented for transformers."** It predates transformers — it was first popularized as an add-on to RNN encoder-decoder models for machine translation; transformers (next file) are what you get by making attention the *entire* mechanism and discarding recurrence.
- **"GRUs are strictly a worse, simplified LSTM."** They're a different trade-off (fewer parameters, faster, sometimes comparable accuracy) — not strictly worse in practice.

## Summary

```text
RNN  → sequential hidden state, suffers from vanishing gradients over long sequences
LSTM → gates + an additive cell-state path, substantially mitigates vanishing gradients
GRU  → simplified LSTM, fewer gates, comparable performance in many cases
Attention → lets a model look back at the whole input directly, without routing everything
            through one sequential hidden state — the idea that leads directly into transformers
```

## Next

[`06-transformers-for-nlp.md`](./06-transformers-for-nlp.md) — removing recurrence entirely and building purely on attention. ([`05-advanced-nlp-tasks.md`](./05-advanced-nlp-tasks.md) covers the task landscape these models are applied to, and can be read before or after `06`.)

## Practice

[`../Exercises/nlp.md`](../Exercises/nlp.md) — sequence modeling section.
