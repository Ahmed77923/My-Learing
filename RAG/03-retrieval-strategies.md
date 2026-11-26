# Retrieval Strategies

## Introduction

Pure vector similarity search ([`02-embeddings-and-vector-databases.md`](./02-embeddings-and-vector-databases.md)) is a strong default, but it has real, specific weaknesses. This file covers the fuller toolkit real RAG systems use: keyword search as a complement (not a replacement) to semantic search, hybrid approaches combining both, and reranking/query expansion techniques that improve on a single-pass retrieval.

## Prerequisites

[`02-embeddings-and-vector-databases.md`](./02-embeddings-and-vector-databases.md).

## Core Concepts

### Semantic search's real weakness

Embedding-based (semantic) search excels at matching *meaning* even across different wording ("car" and "automobile"). But it can underperform on queries containing exact identifiers, codes, or rare proper nouns — a product SKU, a specific error code, a person's uncommon name — because an embedding model trained on general semantic similarity has no special reason to treat an exact string match as more important than semantically-similar-but-wrong matches. This is precisely the gap keyword search fills.

### Keyword search and BM25

Keyword search (also called lexical search) matches on actual term overlap, with **BM25** (Best Match 25) as the standard modern scoring function — an improved, more principled version of the TF-IDF idea from [`../NLP/02-text-representation.md`](../NLP/02-text-representation.md):

$$
\text{BM25}(q, d) = \sum_{t \in q} \text{IDF}(t) \cdot \frac{f(t, d) \cdot (k_1 + 1)}{f(t, d) + k_1 \cdot \left(1 - b + b \cdot \frac{|d|}{\text{avgdl}}\right)}
$$

Don't memorize this formula — understand what it's correcting for relative to plain TF-IDF: it saturates the benefit of repeated term frequency (a term appearing 20 times isn't 20x as relevant as appearing once — the formula's $f(t,d)$ term diminishes in marginal benefit as it grows) and it normalizes for document length (a term appearing twice in a short document is more significant than appearing twice in a very long one — the $|d|/\text{avgdl}$ term accounts for this). This is exactly why BM25, not plain TF-IDF, is the standard in modern search systems including most RAG keyword-search components.

```text
Semantic search: good at MEANING, weaker at exact identifiers/rare terms
BM25/keyword:    good at EXACT terms, blind to meaning (synonyms score zero overlap)
```

### Hybrid search

Run both semantic and keyword search, then combine their results — typically via **Reciprocal Rank Fusion (RRF)**, which combines two ranked lists by summing each document's reciprocal rank position from each list, rather than trying to directly combine two differently-scaled scores (a cosine similarity of 0.8 and a BM25 score of 12 aren't on comparable scales, so naively averaging them would be meaningless):

$$
\text{RRF}(d) = \sum_{\text{list} \in \{semantic, keyword\}} \frac{1}{k + \text{rank}_{\text{list}}(d)}
$$

where $k$ is a small constant (commonly 60) that dampens the impact of very low ranks. This directly fixes the semantic-search weakness above: a document containing an exact rare identifier will rank highly in the keyword list even if its embedding similarity is mediocre, and RRF lets that keyword-list ranking meaningfully boost its combined score.

### Reranking

Initial retrieval (semantic, keyword, or hybrid) typically returns a larger candidate set (e.g. top 50) cheaply; a **reranker** — usually a more expensive but more accurate cross-encoder model that jointly processes the (query, candidate) pair together rather than comparing precomputed embeddings — then re-scores and re-sorts just that smaller candidate set, and only the final top-k (e.g. top 5) proceeds to generation.

```text
Embedding similarity (02):  encode query and document SEPARATELY, compare the two vectors.
                            Fast (precomputed document embeddings), less precise.

Cross-encoder reranking:    encode the query AND document TOGETHER in one forward pass, letting
                            attention directly relate query tokens to document tokens.
                            Slower (can't precompute — must run per query/candidate pair at query
                            time), but meaningfully more accurate at judging true relevance.
```

**Why you don't just use a cross-encoder for the entire corpus directly:** running a cross-encoder over every single chunk in a large corpus, for every query, is far too slow — the two-stage pattern (cheap broad retrieval, then expensive precise reranking on a small candidate set) gets most of the accuracy benefit of cross-encoders at a fraction of the compute cost of applying them everywhere.

### Query expansion and multi-query retrieval

A user's literal query wording might not match how the relevant information is actually phrased in your documents. Two mitigations:

```text
Query expansion:    generate additional related terms/phrasings for the original query (via an
                   LLM, or a thesaurus/synonym source) and search with the expanded query,
                   widening what can match.

Multi-query:       use an LLM to generate SEVERAL different phrasings/sub-questions of the
                   original query, retrieve separately for each, then combine/deduplicate the
                   results. Particularly useful for a single ambiguous or multi-part question
                   ("compare X and Y" naturally decomposes into "about X" and "about Y").
```

Both techniques directly use the LLM prompting skills from [`../LLMs/06-prompting-and-tool-use.md`](../LLMs/06-prompting-and-tool-use.md) — asking a model to rephrase or decompose a query is itself a prompting task, run as a preprocessing step before retrieval, separate from the final answer-generation step.

## Technical Details — a complete retrieval pipeline, assembled

```text
User query
    │
    ├──────────────┬──────────────┐
    ▼              ▼              ▼
Semantic search  BM25 search   (optional: multi-query expansion first)
    │              │
    └──────┬───────┘
           ▼
   Combine via RRF (hybrid)
           ▼
   Top-50 candidates
           ▼
   Cross-encoder reranking
           ▼
   Top-5 final chunks → passed to generation (04-generation-and-citations.md)
```

[Project 6 in the RAG curriculum](../Projects/07-rag-project-curriculum.md) builds exactly this pipeline, end to end.

## Common Misconceptions

- **"Semantic search is strictly better than keyword search, so keyword search is obsolete."** They fail on different, complementary classes of query — hybrid search exists precisely because neither alone is sufficient for all query types.
- **"Reranking and retrieval do the same job, just applied twice."** Retrieval optimizes for speed over a huge corpus; reranking optimizes for accuracy over a small candidate set the first stage already narrowed down — different tools for different stages of the same problem.
- **"More retrieval stages always improve final answer quality."** Each additional stage (expansion, hybrid fusion, reranking) adds latency and complexity — whether it's worth it is an empirical question for your specific corpus and query patterns, verified via [`05-evaluation.md`](./05-evaluation.md), not assumed automatically.

## Summary

Semantic search and keyword/BM25 search fail on different query types and are best combined via hybrid search (RRF); reranking trades extra per-query compute for meaningfully better relevance judgments on a narrowed candidate set; query expansion and multi-query retrieval address queries whose literal wording doesn't match how relevant information is phrased in the source documents.

## Next

[`04-generation-and-citations.md`](./04-generation-and-citations.md) — what happens once the right chunks have actually been retrieved.

## Practice

[`../Exercises/rag.md`](../Exercises/rag.md). Project: [Project 6 — hybrid retrieval with reranking](../Projects/07-rag-project-curriculum.md).
