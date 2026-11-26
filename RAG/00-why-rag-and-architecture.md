# Why RAG, and Its Architecture

## Introduction

### The limitation that RAG exists to solve

[`../LLMs/07-evaluation-safety-and-limitations.md`](../LLMs/07-evaluation-safety-and-limitations.md) named two structural LLM limitations directly relevant here: a **knowledge cutoff** (the model only knows what was in its training data up to some date) and **hallucination** (fluent, confident, but unverified or false output). Fine-tuning ([`../LLMs/04-pretraining-finetuning-and-alignment.md`](../LLMs/04-pretraining-finetuning-and-alignment.md)) could in principle teach a model new facts, but it's slow, expensive, needs retraining every time the underlying information changes, and still doesn't give you a way to verify which specific source backs a given claim.

### What RAG actually is

**Retrieval-Augmented Generation**: before asking an LLM to answer a question, first *retrieve* relevant text from a knowledge source you control (your own documents, a database, a wiki), then *insert* that retrieved text into the prompt as context, and ask the LLM to answer *using that provided context*. The model's knowledge cutoff stops mattering for anything in your retrieved documents, and — critically — you can now point to exactly which retrieved passage a claim came from.

## Prerequisites

[`../LLMs/06-prompting-and-tool-use.md`](../LLMs/06-prompting-and-tool-use.md), [`../LLMs/07-evaluation-safety-and-limitations.md`](../LLMs/07-evaluation-safety-and-limitations.md).

## Core Concepts

### The full RAG architecture

```mermaid
flowchart TD
    subgraph Ingestion [Ingestion Pipeline — build the knowledge base, done ahead of time]
        A[Raw documents] --> B[Parse & clean]
        B --> C[Chunk into passages]
        C --> D[Embed each chunk]
        D --> E[(Vector database)]
    end

    subgraph QueryTime [Query time — happens per user question]
        Q[User question] --> QE[Embed the question]
        QE --> R[Retrieve top-k similar chunks]
        E -.indexed chunks.-> R
        R --> CTX[Construct context from retrieved chunks]
        CTX --> P[Construct prompt: question + context]
        P --> LLM[LLM generates answer]
        LLM --> ANS[Answer + citations]
    end
```

Two genuinely separate phases, running on different schedules: **ingestion** happens once (or periodically, whenever your documents change) and is relatively expensive but infrequent; **retrieval + generation** happens on every single user query and needs to be fast. This separation is the first architectural decision every RAG system makes, and it's why [`01-ingestion-and-chunking.md`](./01-ingestion-and-chunking.md) and [`03-retrieval-strategies.md`](./03-retrieval-strategies.md) are different files about different concerns, not one pipeline.

### Why RAG specifically fights hallucination, mechanically

Without retrieval, an LLM answering "What does the README say about the helmet-detection project's ethics section?" has to rely entirely on whatever it memorized during pretraining — for anything about your own private repository, that's nothing at all, so it would have to either refuse or hallucinate a plausible-sounding but fabricated answer. With retrieval, the actual text of `YOLO/README.md`'s ethics section is placed directly into the prompt, and the model's job changes from "recall a fact from training" to "summarize/answer using text that's right here in front of you" — a fundamentally easier and more verifiable task, and one an instruction-tuned model ([`../LLMs/04`](../LLMs/04-pretraining-finetuning-and-alignment.md)) is specifically good at.

**What RAG does not fix:** the model can still misread or misrepresent the retrieved text, or the retrieval step can fail to find the actually-relevant passage in the first place (covered as failure modes in [`05-evaluation.md`](./05-evaluation.md)) — RAG reduces one major category of hallucination (unfounded factual claims) but does not make an LLM infallible.

### When RAG is the right tool, and when it isn't

```text
RAG fits well:    questions answerable from a defined, inspectable set of documents; information
                  that changes over time (so baking it into fine-tuned weights would go stale);
                  needing citations/source attribution for trust or compliance reasons.

RAG fits poorly:  tasks needing a learned SKILL or STYLE rather than factual recall (teaching a
                  model to write in a specific voice is a fine-tuning problem, not a retrieval
                  problem); very broad, general reasoning with no clear document source to
                  retrieve from.
```

RAG and fine-tuning are not mutually exclusive — a model can be both instruction-tuned/aligned ([`../LLMs/04`](../LLMs/04-pretraining-finetuning-and-alignment.md)) *and* used with RAG at inference time; they solve different problems (how the model behaves/reasons, vs. what specific facts it has access to right now).

## Common Misconceptions

- **"RAG is a way to fine-tune a model on your documents."** No weights change at all in basic RAG — it's entirely a prompting-time technique: retrieve, then include in context. Compare this directly to [`../LLMs/04-pretraining-finetuning-and-alignment.md`](../LLMs/04-pretraining-finetuning-and-alignment.md)'s fine-tuning, which *does* change weights.
- **"RAG eliminates hallucination entirely."** It substantially reduces *unfounded* factual claims by grounding generation in real text, but a model can still misinterpret retrieved content, or generate an answer when retrieval actually failed to find anything relevant — this is exactly why [`05-evaluation.md`](./05-evaluation.md) exists as a dedicated topic.
- **"More retrieved context is always better."** Context windows are finite ([`../LLMs/03-gpt-bert-and-model-families.md`](../LLMs/03-gpt-bert-and-model-families.md)), and irrelevant retrieved chunks can actively distract or confuse generation rather than helping — this is exactly why [`03-retrieval-strategies.md`](./03-retrieval-strategies.md)'s reranking step exists.

## Summary

RAG retrieves relevant text from a controlled knowledge source and inserts it into the LLM's prompt at query time, directly addressing the knowledge-cutoff and hallucination problems by letting the model answer from real, current, verifiable source text instead of from memorized training data alone.

## Next

[`01-ingestion-and-chunking.md`](./01-ingestion-and-chunking.md) — building the knowledge base this architecture retrieves from.

## Practice

[`../Exercises/rag.md`](../Exercises/rag.md). Project: [Project 1 — basic semantic search from scratch](../Projects/07-rag-project-curriculum.md).
