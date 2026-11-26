# Tokenization and Embeddings at LLM Scale

## Introduction

[`../NLP/01-fundamentals-and-preprocessing.md`](../NLP/01-fundamentals-and-preprocessing.md) covered word-level tokenization and its problems (huge vocabularies, out-of-vocabulary words). LLMs need a tokenization scheme that scales to internet-size, multilingual, typo-ridden, code-containing text without either exploding the vocabulary or failing on unseen words — **subword tokenization** is the answer every modern LLM uses.

## Prerequisites

[`../NLP/01-fundamentals-and-preprocessing.md`](../NLP/01-fundamentals-and-preprocessing.md), [`../NLP/02-text-representation.md`](../NLP/02-text-representation.md) (static embeddings, as contrast).

## Core Concepts

### Why subword tokenization, specifically

```text
Word-level tokenization:  vocabulary must cover every word ever seen → either huge (millions of
                           entries, most rarely used) or riddled with "unknown word" tokens for
                           anything novel (typos, new slang, rare names, foreign words)

Character-level:          tiny vocabulary (one entry per character), but sequences become VERY
                           long (a 10-word sentence becomes ~50+ characters), and the model has to
                           relearn "these characters form a word" from scratch, wasting capacity

Subword (BPE, WordPiece):  middle ground — common whole words stay as single tokens ("the", "is"),
                           rare/unseen words get split into meaningful, reusable pieces
                           ("tokenization" → "token" + "ization")
```

### Byte Pair Encoding (BPE) — how the vocabulary is actually built

BPE builds its vocabulary from data, not from a hand-written dictionary:

```text
1. Start with a vocabulary of individual characters (or bytes).
2. Count every adjacent pair of symbols across the training corpus.
3. Merge the single MOST FREQUENT pair into one new symbol; add it to the vocabulary.
4. Repeat steps 2-3 a fixed number of times (the target vocabulary size, e.g. 50,000).
```

```text
Starting corpus (toy example): "low low low lower lowest"
Initial symbols: l, o, w, e, r, s, t, (space)
Most frequent pair: "l","o" → merge into "lo"
Next most frequent: "lo","w" → merge into "low"
... eventually "low" becomes one token, "er"/"est" become learnable suffixes ...
```

This is why a real BPE tokenizer splits "tokenization" into something like `["token", "ization"]` — "token" was frequent enough in the training corpus to earn its own merged symbol, and "ization" is a common enough suffix to also become one, even though "tokenization" itself might be rare as a whole word.

**Why this fixes the out-of-vocabulary problem completely:** in the worst case, a BPE tokenizer can always fall back to splitting a totally novel word down to individual characters/bytes it has never failed to cover — there is no "unknown token" catastrophe the way there is for word-level vocabularies, because the vocabulary is built from sub-word pieces that compose, with single bytes as the ultimate fallback.

### Tokens and token IDs

A trained tokenizer is a fixed mapping between subword strings and integer IDs:

```python
from transformers import AutoTokenizer

tokenizer = AutoTokenizer.from_pretrained("gpt2")
tokens = tokenizer.tokenize("Tokenization splits text.")
# ['Token', 'ization', 'Ġsplits', 'Ġtext', '.']
ids = tokenizer.encode("Tokenization splits text.")
# [30642, 1634, 30778, 2420, 13]
```

(`Ġ` is GPT-2's tokenizer's internal marker for "preceded by a space" — a detail of how it handles whitespace, not a typo.) Every operation an LLM performs — reading a prompt, generating a response — operates on these integer IDs, never on raw text directly; text is encoded to IDs before the model sees it, and generated IDs are decoded back to text afterward.

### Why vocabulary size and tokenization efficiency matter practically

A model's context window (next file, and [`03-gpt-bert-and-model-families.md`](./03-gpt-bert-and-model-families.md)) is measured in *tokens*, not characters or words — and tokenization efficiency varies by language and content type. English prose might average ~1.3 tokens per word; code or non-English text can tokenize much less efficiently (more tokens per "unit of content"), meaning the *same* context window holds meaningfully less actual content depending on what language/format you're feeding the model. This is a very real, practical cost consideration, not just a technical curiosity — API pricing for LLMs ([`08-running-and-deploying-llms.md`](./08-running-and-deploying-llms.md)) is typically billed per token.

### Embeddings — from token ID to vector

Once text is a sequence of token IDs, each ID is looked up in a learned **embedding table** — a matrix of shape `(vocab_size, embedding_dim)` — to get its initial dense vector representation, exactly the dense-embedding idea from [`../NLP/02-text-representation.md`](../NLP/02-text-representation.md), but now learned end-to-end as part of the whole model's training rather than via a separate Word2Vec-style pretraining step.

**The crucial difference from Word2Vec/GloVe:** this *initial* embedding is static (one vector per token ID, just like Word2Vec), but it immediately gets transformed by every subsequent self-attention layer ([`../NLP/06-transformers-for-nlp.md`](../NLP/06-transformers-for-nlp.md)) into a **contextual** representation that depends on the surrounding tokens. By the time you reach the output of a deep transformer, "bank" in "river bank" and "bank account" have become genuinely different vectors — this is the core property that makes transformer-derived embeddings so much more useful than static word embeddings for the retrieval tasks in [`../RAG/03-retrieval-strategies.md`](../RAG/03-retrieval-strategies.md).

### Sentence/document embeddings, for retrieval

A whole sentence or document's embedding, for tasks like semantic search ([`../RAG/02-embeddings-and-vector-databases.md`](../RAG/02-embeddings-and-vector-databases.md)), is typically derived by pooling the contextual token embeddings — averaging them, or taking a dedicated `[CLS]`-style token's final representation, or using a model specifically trained for this purpose (a "sentence embedding model," e.g. from the `sentence-transformers` library). This is worth flagging now because it's the exact bridge into RAG: an embedding model, under the hood, is a transformer producing contextual embeddings, just used for a different downstream purpose than next-token prediction.

## Common Misconceptions

- **"Tokens are words."** They're frequently sub-word pieces — "tokenization" might be 2+ tokens, "the" is 1 token, a rare technical term might be 4+ tokens. Never assume a 1:1 token-to-word correspondence when reasoning about context window limits or API costs.
- **"A bigger vocabulary is always better."** Larger vocabularies mean a larger (and more expensive) embedding table and output layer, and diminishing returns past a point — vocabulary size is a deliberate design trade-off (commonly 30K–100K+ for modern LLMs), not "as large as possible."
- **"Embeddings only matter for RAG."** Every single token processed by any transformer, including a plain chatbot with no retrieval at all, goes through embeddings first — RAG just explicitly *reuses* that same embedding machinery for a second, retrieval-focused purpose.

## Summary

Subword tokenization (BPE) solves the out-of-vocabulary problem by building a data-driven vocabulary of reusable pieces; tokens are converted to IDs, then to initial embeddings via a lookup table, which self-attention immediately transforms into contextual representations — the foundation both for generation and, reused later, for retrieval.

## Next

[`02-transformer-architecture.md`](./02-transformer-architecture.md) — the full architecture these embeddings flow through.

## Practice

[`../Exercises/llms.md`](../Exercises/llms.md) — tokenization section.
