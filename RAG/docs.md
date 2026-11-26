# RAG — Retrieval-Augmented Generation

This folder teaches RAG from first principles and then builds a real, fully local, from-scratch RAG system — no hosted LLM API key and no multi-GB model downloads are available in this environment, so every component (embeddings, vector store, retrieval, reranking, generation) is implemented honestly with classical/from-scratch techniques rather than faked.

## Theory

- [00 — Why RAG and Architecture](./00-why-rag-and-architecture.md)
- [01 — Ingestion and Chunking](./01-ingestion-and-chunking.md)
- [02 — Embeddings and Vector Databases](./02-embeddings-and-vector-databases.md)
- [03 — Retrieval Strategies](./03-retrieval-strategies.md)
- [04 — Generation and Citations](./04-generation-and-citations.md)
- [05 — Evaluation](./05-evaluation.md)
- [06 — Advanced RAG and Deployment](./06-advanced-rag-and-deployment.md)

## Practical Implementation

| Notebook | What it builds |
|---|---|
| [`rag.ipynb`](./rag.ipynb) | A complete basic RAG pipeline from scratch: load → clean → chunk → embed → store → retrieve → construct context → generate → cite sources. |
| [`embeddings.ipynb`](./embeddings.ipynb) | TF-IDF embeddings in depth, and cosine similarity implemented by hand and checked against scikit-learn. |
| [`chunking.ipynb`](./chunking.ipynb) | Fixed-size, overlapping, and sentence-based chunking compared on the same documents. |
| [`vector_database.ipynb`](./vector_database.ipynb) | A hand-built `VectorStore` (indexing, cosine search, metadata filtering, full CRUD). |
| [`retrieval.ipynb`](./retrieval.ipynb) | Semantic (TF-IDF), keyword, BM25-from-scratch, and hybrid retrieval, compared head-to-head. |
| [`reranking.ipynb`](./reranking.ipynb) | A lexical-overlap reranker applied after initial retrieval, with a concrete before/after example. |
| [`evaluation.ipynb`](./evaluation.ipynb) | Precision@K, Recall@K, MRR, context relevance, and a faithfulness check, all from scratch against a hand-labeled query set. |
| [`projects/pdf_rag.ipynb`](./projects/pdf_rag.ipynb) | An end-to-end document-QA project over real PDFs: extract → chunk → embed → store → retrieve → answer with sources. |

## Why TF-IDF instead of neural embeddings?

Production RAG systems typically use a dense neural embedding model (e.g. `sentence-transformers`). That library isn't installed here and downloading a model isn't appropriate for this environment, so these notebooks use `TfidfVectorizer` as a real, honest, classical embedding — not a fake stand-in. The theory docs above describe where a dense embedding model would slot in instead.

## Why an extractive answer instead of a real LLM call?

No LLM API key is configured in this repository. Instead of pretending to call one, the notebooks implement an **extractive synthesizer**: it selects and combines the most relevant sentences from the retrieved chunks and cites exactly which chunk each sentence came from. `rag.ipynb` explains, in a markdown cell, exactly where a real call to the Anthropic or OpenAI API (via an environment-variable key, never hardcoded) would replace this step in production.

## Cross-subject capstone

[`../MLOps/projects/rag_service_capstone.ipynb`](../MLOps/projects/rag_service_capstone.ipynb) takes this exact retrieval + extractive-answer pattern, condensed, and serves it behind a FastAPI endpoint with every request logged as an MLflow run — RAG, FastAPI, and MLOps composed into one small system.

## Exercises

- [RAG Exercises](../Exercises/rag.md)
- [RAG Exercise Solutions](../Exercises/solutions/rag-solutions.md)
