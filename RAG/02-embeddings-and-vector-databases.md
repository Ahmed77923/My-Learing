# Embeddings and Vector Databases

## Introduction

[`01-ingestion-and-chunking.md`](./01-ingestion-and-chunking.md) produces a collection of text chunks. This file covers turning each chunk into a vector that captures its meaning, and storing those vectors so that "find the chunks most similar in meaning to this query" is a fast, scalable operation rather than a linear scan over every chunk's text.

## Prerequisites

[`../LLMs/01-tokenization-and-embeddings.md`](../LLMs/01-tokenization-and-embeddings.md) (embeddings, contextual vs. static), [`01-ingestion-and-chunking.md`](./01-ingestion-and-chunking.md).

## Core Concepts

### Embedding models for retrieval

[`../LLMs/01-tokenization-and-embeddings.md`](../LLMs/01-tokenization-and-embeddings.md) noted that sentence/document embeddings are usually produced by pooling a transformer's contextual token embeddings, or by a model specifically trained for this purpose:

```python
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")
chunk_embedding = model.encode("Residual connections let gradients flow through many layers.")
query_embedding = model.encode("Why do skip connections help training deep networks?")
```

A model trained specifically to produce good sentence embeddings (like `sentence-transformers` models) is typically trained with a **contrastive objective**: pull embeddings of semantically similar sentence pairs close together in vector space, push embeddings of unrelated pairs apart — this is a deliberately different training objective from an LLM's next-token prediction ([`../LLMs/04-pretraining-finetuning-and-alignment.md`](../LLMs/04-pretraining-finetuning-and-alignment.md)), chosen specifically because it directly optimizes for the property retrieval actually needs: semantic similarity being reflected as geometric closeness.

### Vector similarity — the three measures, compared

Given two embedding vectors $a$ and $b$:

$$
\text{Cosine similarity} = \frac{a \cdot b}{\|a\| \, \|b\|} \qquad
\text{Euclidean distance} = \|a - b\| = \sqrt{\sum_i (a_i - b_i)^2} \qquad
\text{Dot product} = a \cdot b
$$

```text
Cosine similarity: measures the ANGLE between vectors, ignoring magnitude entirely.
                    Range [-1, 1]; 1 = identical direction. The standard default for text
                    embeddings, because embedding MAGNITUDE often doesn't carry meaningful
                    information (two paraphrases of the same idea should be "similar" regardless
                    of their vectors' raw lengths) — cosine similarity correctly ignores that.

Euclidean distance: measures straight-line distance in the vector space. Sensitive to magnitude —
                    two vectors pointing the same direction but of different lengths are
                    considered far apart, which is usually NOT what you want for text similarity.

Dot product:        combines both angle AND magnitude. Equivalent to cosine similarity only when
                    both vectors are normalized to unit length (‖a‖ = ‖b‖ = 1) — many embedding
                    models output pre-normalized vectors specifically so dot product and cosine
                    similarity become interchangeable and dot product (cheaper to compute, no
                    division) can be used as a faster drop-in.
```

**The practical rule this leads to:** check whether your embedding model's outputs are normalized. If they are, dot product is a cheap, exact stand-in for cosine similarity. If they aren't, use cosine similarity directly, or normalize the vectors yourself first — using raw dot product on unnormalized embeddings will incorrectly favor longer vectors regardless of actual semantic similarity.

### Vector databases — why not just a Python list and a loop

```python
import numpy as np

def naive_search(query_vec, chunk_vecs, k=5):
    similarities = [cosine_similarity(query_vec, v) for v in chunk_vecs]
    top_k_indices = np.argsort(similarities)[::-1][:k]
    return top_k_indices
```

This naive linear scan is $O(N)$ per query, comparing against every single stored vector — completely fine for a few thousand chunks (and a legitimate, educational way to build [Project 1 in the RAG curriculum](../Projects/07-rag-project-curriculum.md) from scratch), but it doesn't scale to millions of chunks where a sub-second response time matters. A **vector database** (Pinecone, Weaviate, Chroma, Qdrant, or a vector extension on an existing database like `pgvector` for PostgreSQL) solves this with **approximate nearest neighbor (ANN)** indexing.

### Indexing — trading exactness for speed

The core idea behind ANN indexes (e.g. HNSW — Hierarchical Navigable Small World graphs, one of the most common): build a graph/tree structure over the stored vectors at insertion time that lets a query efficiently narrow down to a *small, likely-relevant* candidate set without comparing against every stored vector — at the cost of occasionally missing the single mathematically-closest vector in exchange for dramatically better query speed at scale.

```text
Exact search (naive scan):   always finds the TRUE top-k, O(N) per query
Approximate search (ANN):    finds a very-likely-correct top-k, sub-linear (often ~O(log N)) per query,
                              with a small, usually negligible, chance of missing the true best match
```

This exactness-vs-speed trade-off is directly analogous to [`../SQL/04-database-design-and-optimization.md`](../SQL/04-database-design-and-optimization.md)'s B-tree indexes trading storage/write cost for faster reads — same underlying engineering principle (precompute structure to make reads faster), applied to a similarity-search problem instead of an equality/range-lookup problem.

### A minimal vector database query, conceptually

```python
# Using Chroma as a concrete, simple example
import chromadb

client = chromadb.Client()
collection = client.create_collection("docs")

collection.add(
    documents=["Residual connections fix the degradation problem.", "..."],
    embeddings=[model.encode("Residual connections fix the degradation problem.").tolist(), ...],
    metadatas=[{"source": "ResNet18/ResNet18.ipynb"}, ...],
    ids=["chunk-1", ...],
)

results = collection.query(
    query_embeddings=[model.encode("Why do skip connections help training?").tolist()],
    n_results=5,
)
```

Notice `metadatas` directly carries forward [`01-ingestion-and-chunking.md`](./01-ingestion-and-chunking.md)'s metadata discussion — most vector databases let you filter on metadata fields *in combination with* vector similarity in a single query, which is exactly how you'd implement "search only within documents from this source" (the same idea as a SQL `WHERE` clause, as noted in that file).

## Common Misconceptions

- **"Any similarity measure works equally well for text embeddings."** Using raw dot product on unnormalized vectors (instead of cosine similarity, or normalizing first) is a real, common bug that silently biases results toward longer vectors rather than more semantically similar ones.
- **"A vector database guarantees finding the mathematically closest match."** Most use approximate nearest neighbor search by default for speed — exact search is available in most systems but is explicitly a different, slower mode, not the default assumption.
- **"Vector databases replace traditional databases."** They're specialized for similarity search over embeddings; structured, exact, relational queries (exactly what [`../SQL/README.md`](../SQL/README.md) covers) are often still handled by a traditional database alongside the vector store, frequently via metadata filtering that bridges both.

## Summary

Embedding models trained with a contrastive objective turn text into vectors where semantic similarity becomes geometric closeness; cosine similarity is the standard comparison measure for text (ignoring magnitude, which usually doesn't carry meaning); vector databases use approximate nearest neighbor indexing to make similarity search over large collections fast, trading a small amount of exactness for large speed gains.

## Next

[`03-retrieval-strategies.md`](./03-retrieval-strategies.md) — using this similarity search as one input to a broader, more robust retrieval strategy.

## Practice

[`../Exercises/rag.md`](../Exercises/rag.md). Project: [Project 1 — basic semantic search from scratch](../Projects/07-rag-project-curriculum.md) (build the naive version above yourself, by hand, before reaching for a vector database library).
