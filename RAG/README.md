# RAG — Retrieval-Augmented Generation

**Status: new track, no repo grounding yet.** Builds directly on [`../LLMs/`](../LLMs/README.md) (especially [`07-evaluation-safety-and-limitations.md`](../LLMs/07-evaluation-safety-and-limitations.md)'s hallucination discussion, which is the entire motivation for this folder) and reuses [`../SQL/README.md`](../SQL/README.md) concepts for metadata filtering and [`../Machine-Learning/03-model-evaluation-and-tuning.md`](../Machine-Learning/03-model-evaluation-and-tuning.md) for evaluation methodology.

## What's here

| File | Covers |
|---|---|
| [`00-why-rag-and-architecture.md`](./00-why-rag-and-architecture.md) | Why pure LLMs are limited, what RAG is, the full architecture |
| [`01-ingestion-and-chunking.md`](./01-ingestion-and-chunking.md) | Data extraction, document parsing, cleaning, chunking strategies, chunk size/overlap, metadata |
| [`02-embeddings-and-vector-databases.md`](./02-embeddings-and-vector-databases.md) | Embedding models, vector similarity (cosine/Euclidean/dot product), vector databases, indexing |
| [`03-retrieval-strategies.md`](./03-retrieval-strategies.md) | Semantic search, keyword search, BM25, hybrid search, reranking, query expansion, multi-query retrieval |
| [`04-generation-and-citations.md`](./04-generation-and-citations.md) | Context construction, prompt construction, generation, citations and source attribution |
| [`05-evaluation.md`](./05-evaluation.md) | Retrieval metrics, generation metrics, faithfulness, context relevance, answer relevance, failure analysis |
| [`06-advanced-rag-and-deployment.md`](./06-advanced-rag-and-deployment.md) | Agentic RAG, Graph RAG, multimodal RAG, deployment, performance optimization |

## An important ground rule for this entire track

**Do not treat using LangChain or LlamaIndex as understanding RAG.** Every file in this folder teaches the underlying mechanism first — what a chunking strategy actually does to text, what a vector similarity score actually measures, what a reranker actually re-sorts and why — with implementation-level code, before any framework is mentioned. Frameworks are introduced in [`06-advanced-rag-and-deployment.md`](./06-advanced-rag-and-deployment.md) explicitly as tools that *simplify* an implementation you already understand, not as a replacement for understanding it.

## Prerequisites

[`../LLMs/README.md`](../LLMs/README.md) in full (especially tokenization/embeddings and prompting).

## Practice

[`../Exercises/rag.md`](../Exercises/rag.md). Full curriculum: [`../Projects/07-rag-project-curriculum.md`](../Projects/07-rag-project-curriculum.md) — 8 progressive projects from a from-scratch semantic search engine to a production RAG service with monitoring.
