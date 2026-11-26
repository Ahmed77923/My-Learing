# Advanced RAG, Frameworks, and Deployment

## Introduction

Everything in [`00`](./00-why-rag-and-architecture.md)–[`05`](./05-evaluation.md) is "standard" RAG, built from first principles. This file covers more sophisticated architectures, where frameworks like LangChain and LlamaIndex actually fit (as implementations of patterns you now already understand), and what changes when a validated RAG system goes to production.

## Prerequisites

[`00`](./00-why-rag-and-architecture.md) through [`05-evaluation.md`](./05-evaluation.md), all in full.

## Core Concepts

### Agentic RAG

Standard RAG always retrieves once, then generates. **Agentic RAG** gives the LLM a *choice*: using the function-calling pattern from [`../LLMs/06-prompting-and-tool-use.md`](../LLMs/06-prompting-and-tool-use.md), expose retrieval itself as a callable tool, and let the model decide *whether* retrieval is even needed for a given query, and whether to retrieve *again* with a refined query if the first attempt's results look insufficient.

```text
Standard RAG:  Query → always retrieve → always generate from retrieved context
Agentic RAG:   Query → LLM decides: "do I need to look something up?"
                        → if yes: call retrieval tool (possibly more than once, refining the
                          query based on what the first retrieval returned)
                        → generate final answer once satisfied with the retrieved information
```

This directly addresses a real limitation of standard RAG: not every query needs retrieval ("what's 2+2" doesn't), and some queries need *multiple rounds* of retrieval to answer well (a multi-part question, or one where the first retrieval attempt turns out to be insufficient and the model needs to search again with a refined query). This is the direct bridge into [`../AI-Agents/README.md`](../AI-Agents/README.md), where retrieval becomes just one tool among several an agent can choose to use.

### Graph RAG

Standard RAG retrieves independent chunks. **Graph RAG** additionally builds (or uses an existing) **knowledge graph** — entities as nodes, relationships as edges, extracted via the information-extraction techniques in [`../NLP/05-advanced-nlp-tasks.md`](../NLP/05-advanced-nlp-tasks.md) — and retrieves by traversing relationships between entities, not just by vector similarity between isolated text chunks.

**Why this matters for a specific class of question:** "what connects X and Y" or "summarize everything related to this entity across the whole corpus" are poorly served by chunk-level similarity search (the relevant information might be scattered across many chunks with no single chunk summarizing the full relationship), but are a natural fit for graph traversal, which can follow explicit, extracted relationships directly instead of relying on text similarity to happen to surface everything relevant.

### Multimodal RAG

Extends retrieval and generation beyond text — retrieving and reasoning over images, tables, or diagrams alongside (or instead of) text chunks, using multimodal embedding models (which encode images and text into a *shared* vector space, so a text query can retrieve a relevant image and vice versa) and multimodal LLMs capable of reasoning over retrieved images directly. A direct, concrete motivating example from this very repository: retrieving the architecture diagram image in `ResNet18/image.png` or the IoU/NMS diagrams in `YOLO/IoU.png`/`YOLO/NMS.png` in response to a question about those concepts, not just retrieving text chunks that happen to mention them.

### Performance optimization

```text
Caching:            cache embeddings for frequently-repeated or identical queries; cache full
                    answers for genuinely repeated questions (with care around staleness if the
                    underlying documents change).
Batching:           embed multiple chunks/queries in one batched model call rather than one at a
                    time, exploiting the same GPU-parallelism benefits described for batch size
                    in ../Deep Learning/02-training-dynamics-and-regularization.md.
Async retrieval:    run semantic search, keyword search, and (if used) reranking concurrently
                    where they don't depend on each other's output, rather than strictly
                    sequentially.
Smaller/faster models for non-final steps: use a smaller, cheaper embedding/reranking model for
                    the broad first-pass retrieval, reserving the most capable (and most
                    expensive) LLM call for the final generation step only.
```

### Where frameworks (LangChain, LlamaIndex) actually fit

Having built the ingestion, embedding, retrieval, and generation logic from first principles across this folder, a framework like LangChain or LlamaIndex is recognizable as exactly that same pipeline, pre-built and composable:

```python
# Conceptually, using LlamaIndex — the same pipeline from 00-why-rag-and-architecture.md's diagram,
# expressed through a framework instead of hand-written code:
from llama_index.core import VectorStoreIndex, SimpleDirectoryReader

documents = SimpleDirectoryReader("./docs").load_data()   # parsing (01)
index = VectorStoreIndex.from_documents(documents)         # chunking + embedding + vector store (01, 02)
query_engine = index.as_query_engine()                      # retrieval + prompt construction + generation (03, 04)
response = query_engine.query("Why do residual connections help training?")
```

**The correct way to use this, given everything in this folder:** every step the framework is doing behind this short code — parsing, chunking strategy, embedding model choice, similarity measure, prompt template — is a specific, inspectable decision you now know how to reason about and override, because you built the unabstracted version first in [Projects 1–7 of the RAG curriculum](../Projects/07-rag-project-curriculum.md). Using the framework without that background means being unable to debug it when a specific result looks wrong, since you'd have no model of what's actually happening underneath the convenience API.

### Production RAG — what changes

Beyond the core pipeline: request logging (which chunks were retrieved, what was generated, for later review — same as [`../MLOps/03-model-deployment-and-monitoring.md`](../MLOps/03-model-deployment-and-monitoring.md)), continuous evaluation (periodically re-running [`05-evaluation.md`](./05-evaluation.md)'s test set as documents and models change), incremental re-ingestion (new/updated documents re-chunked and re-embedded without reprocessing the entire corpus — see [`01-ingestion-and-chunking.md`](./01-ingestion-and-chunking.md)'s pipeline discipline), and the same API-serving and testing discipline from [`../FastAPI/README.md`](../FastAPI/README.md) wrapping the whole thing.

## Common Misconceptions

- **"Agentic RAG is strictly better than standard RAG, so always use it."** It adds real latency (an extra LLM call just to decide whether/how to retrieve) and complexity — appropriate when query complexity genuinely varies, overkill for a narrow, consistently-structured use case.
- **"Graph RAG replaces vector-based RAG."** They answer different question shapes well (relationship-traversal questions vs. semantic-similarity questions) — many production systems combine both rather than picking one exclusively.
- **"Learning LangChain/LlamaIndex is the same as learning RAG."** This entire folder exists to make sure that's not how you learn it — the framework is a productivity tool over concepts you should already understand independently of it.

## Summary

Agentic RAG lets an LLM decide when and how to retrieve; Graph RAG retrieves via relationship traversal instead of chunk similarity; multimodal RAG extends retrieval beyond text; performance optimization (caching, batching, async, tiered model sizes) matters once a system is handling real traffic. Frameworks implement all of the preceding files' concepts as reusable components — valuable once you understand what they're doing underneath, risky if used as a substitute for that understanding.

## Practice

[`../Exercises/rag.md`](../Exercises/rag.md) — advanced section. Full curriculum, including the final production project: [`../Projects/07-rag-project-curriculum.md`](../Projects/07-rag-project-curriculum.md) (Project 7 — FastAPI RAG service, Project 8 — production RAG with monitoring).

## Next

[`../AI-Agents/README.md`](../AI-Agents/README.md) — generalizing agentic RAG's "LLM decides when to use a tool" pattern beyond retrieval alone.
