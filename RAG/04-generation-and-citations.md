# Context Construction, Generation, and Citations

## Introduction

Retrieval ([`03-retrieval-strategies.md`](./03-retrieval-strategies.md)) produces a ranked set of relevant chunks. This file covers the last mile: assembling those chunks into a prompt, generating an answer, and — critically for trust and verifiability — attaching citations back to the actual source chunks.

## Prerequisites

[`03-retrieval-strategies.md`](./03-retrieval-strategies.md), [`../LLMs/06-prompting-and-tool-use.md`](../LLMs/06-prompting-and-tool-use.md).

## Core Concepts

### Context construction

Simply concatenating retrieved chunks isn't enough — how they're assembled affects answer quality:

```python
def build_context(chunks: list[dict]) -> str:
    parts = []
    for i, chunk in enumerate(chunks, start=1):
        parts.append(f"[Source {i}: {chunk['metadata']['source']}]\n{chunk['text']}")
    return "\n\n".join(parts)
```

Labeling each chunk with a numbered source marker (`[Source 1: ...]`) up front is what makes citations possible later — the LLM can refer back to "Source 1" in its answer, and you can map that marker directly to the metadata from [`01-ingestion-and-chunking.md`](./01-ingestion-and-chunking.md) and [`02-embeddings-and-vector-databases.md`](./02-embeddings-and-vector-databases.md). **Ordering matters too**: some research suggests placing the most relevant chunks either first or last in the context (rather than buried in the middle) improves how much the model actually attends to and uses them — a direct, practical consequence of the "lost in the middle" effect mentioned in [`../LLMs/03-gpt-bert-and-model-families.md`](../LLMs/03-gpt-bert-and-model-families.md).

### Prompt construction

```python
SYSTEM_PROMPT = """You are a helpful assistant that answers questions using ONLY the provided sources.
If the sources don't contain enough information to answer, say so explicitly instead of guessing.
Cite the source number(s) you used for each claim, like [Source 1]."""

def build_prompt(question: str, context: str) -> str:
    return f"""Sources:
{context}

Question: {question}

Answer the question using only the sources above. Cite sources for each claim."""
```

Notice the system prompt explicitly instructs the model to **refuse or hedge when the sources are insufficient**, rather than falling back to its own (unverifiable, possibly hallucinated) general knowledge. This single instruction is one of the highest-leverage things you can do to reduce hallucination in a RAG system — without it, a model will often answer confidently from its pretraining knowledge even when none of the retrieved sources actually support the answer, defeating much of the point of retrieving in the first place.

### Generation

Once the prompt is built, generation is exactly [`../LLMs/05-inference-and-sampling.md`](../LLMs/05-inference-and-sampling.md)'s autoregressive process — nothing RAG-specific happens mechanically at this step. The RAG-specific design choice is usually a **low temperature** (favoring faithfulness to the provided sources over creative variation), consistent with that file's guidance that low temperature suits tasks needing consistency and correctness over creativity.

### Citations and source attribution

```python
import re

def extract_citations(answer: str, sources: list[dict]) -> list[dict]:
    cited_numbers = {int(n) for n in re.findall(r"\[Source (\d+)\]", answer)}
    return [sources[i - 1] for i in cited_numbers if 0 < i <= len(sources)]
```

This parses the model's own `[Source N]` markers back out of its generated answer, mapping them to the actual source metadata (document name, section) collected during ingestion. **This is the single feature that most distinguishes a trustworthy RAG system from a plain chatbot**: a user (or an automated check, see [`05-evaluation.md`](./05-evaluation.md)) can follow a citation back to the actual source text and verify the claim themselves, rather than having to simply trust the model's assertion.

**A real limitation worth naming directly:** nothing *guarantees* the model's cited source number actually supports the claim next to it — the model can cite a source incorrectly, or cite a real source for a claim that source doesn't actually contain (a specific, narrower form of hallucination: correct-looking attribution, incorrect content). This is exactly what **faithfulness** evaluation in [`05-evaluation.md`](./05-evaluation.md) checks for, and why citations are a strong trust-building mechanism, not a complete, airtight correctness guarantee on their own.

### Handling "I don't know" gracefully

A well-designed RAG system should have a clear, deliberate path to answering "the available sources don't address this" rather than always producing *some* answer regardless of whether retrieval actually succeeded. This requires both the prompt instruction shown above, and — ideally — a retrieval-quality check (e.g., if even the top retrieved chunk's similarity score is very low, as from [`02-embeddings-and-vector-databases.md`](./02-embeddings-and-vector-databases.md), that's itself a signal the knowledge base likely doesn't cover this question, worth surfacing before generation even runs).

## Common Misconceptions

- **"If the model cites a source, the claim next to it is definitely supported by that source."** Citation presence and citation correctness are two different things to verify — see the faithfulness discussion above and in [`05-evaluation.md`](./05-evaluation.md).
- **"A RAG system should always produce a confident-sounding answer."** A system explicitly designed and prompted to say "the sources don't cover this" when retrieval genuinely fails is *more* trustworthy, not less capable — confidently answering beyond what the sources support is exactly the hallucination risk RAG is meant to reduce.
- **"Context order doesn't matter, only content does."** Placement within the context window can measurably affect how much weight a model gives different chunks — worth testing directly for any given model rather than assuming it's a non-issue.

## Summary

Context construction labels retrieved chunks so they can be cited; prompt construction explicitly instructs the model to answer only from provided sources and to hedge when they're insufficient; citation extraction maps the model's own source references back to real metadata, giving users a way to verify claims — though citation presence alone doesn't guarantee citation correctness, which is what evaluation exists to check.

## Next

[`05-evaluation.md`](./05-evaluation.md) — systematically measuring whether all of this is actually working.

## Practice

[`../Exercises/rag.md`](../Exercises/rag.md). Projects: [Project 3 — PDF question-answering](../Projects/07-rag-project-curriculum.md), [Project 4 — RAG with citations](../Projects/07-rag-project-curriculum.md).
