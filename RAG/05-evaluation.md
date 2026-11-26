# RAG Evaluation

## Introduction

A RAG system has two separate subsystems — retrieval and generation — each of which can fail independently, and each needing its own evaluation methodology. "The final answer was wrong" doesn't tell you *which* subsystem to fix; this file covers the metrics that do.

## Prerequisites

[`04-generation-and-citations.md`](./04-generation-and-citations.md), [`../Machine-Learning/03-model-evaluation-and-tuning.md`](../Machine-Learning/03-model-evaluation-and-tuning.md) (precision/recall, as direct background).

## Core Concepts

### Why you must evaluate retrieval and generation separately

```text
Bad retrieval + good generation:  the LLM faithfully summarizes irrelevant chunks → confidently
                                   wrong answer, even though the LLM "did its job" correctly.
Good retrieval + bad generation:  the right chunks were retrieved, but the LLM ignored them or
                                   misread them → still a wrong answer, different root cause.
```

If you only measure final-answer correctness, both failure modes look identical from the outside — you need separate metrics for each stage to actually know what to fix, exactly the same diagnostic principle as [`../Machine-Learning/03-model-evaluation-and-tuning.md`](../Machine-Learning/03-model-evaluation-and-tuning.md)'s confusion matrix revealing *which* classes get confused, not just an aggregate accuracy number.

### Retrieval metrics

Reusing precision/recall from [`../Machine-Learning/03-model-evaluation-and-tuning.md`](../Machine-Learning/03-model-evaluation-and-tuning.md) and [`../Computer-Vision/02-object-detection-fundamentals.md`](../Computer-Vision/02-object-detection-fundamentals.md), applied to retrieved chunks instead of classified labels or detected boxes:

```text
Precision@k:  of the top-k retrieved chunks, what fraction are actually relevant to the query?
Recall@k:     of all the truly relevant chunks in the corpus, what fraction appear in the top-k?
MRR (Mean Reciprocal Rank):  for each query, 1/(rank of the first relevant result) — rewards
               relevant results appearing EARLY, not just somewhere in the top-k.
NDCG (Normalized Discounted Cumulative Gain):  like MRR, but accounts for multiple relevant
               results with different degrees of relevance, weighted by their rank position.
```

This requires a labeled evaluation set: (query, set of actually-relevant chunk IDs) pairs, built by domain review — the same up-front labeling cost as any supervised evaluation ([`../Machine-Learning/01-foundations-and-workflow.md`](../Machine-Learning/01-foundations-and-workflow.md)), just applied to retrieval relevance instead of classification labels.

### Generation metrics: faithfulness, context relevance, answer relevance

These three, together, are the standard decomposition for RAG-specific generation quality (used by evaluation frameworks like RAGAS):

```text
Context relevance:  given the query, how relevant is the RETRIEVED context, on its own?
                    (a pure retrieval-quality check, independent of what the LLM then does with it)

Faithfulness:       given the retrieved context and the generated answer, is every claim in the
                    answer actually SUPPORTED by the context — no unsupported additions, no
                    contradictions? This is the most direct hallucination check available in a
                    RAG system, and is often itself computed using an LLM-as-judge
                    (../LLMs/07-evaluation-safety-and-limitations.md) that's given the context
                    and answer and asked to verify each claim.

Answer relevance:   given the question and the generated answer, does the answer actually
                    address what was asked — independent of whether it's faithful to the
                    context? (A perfectly faithful but off-topic answer still fails this check.)
```

```text
High context relevance + high faithfulness + high answer relevance  → the system is working well
Low context relevance + high faithfulness                           → retrieval failed; the LLM
                                                                        faithfully used bad context
High context relevance + low faithfulness                           → retrieval succeeded; the
                                                                        LLM hallucinated anyway,
                                                                        despite having good sources
```

This three-way breakdown is exactly what makes debugging a RAG system tractable rather than an opaque "the answer was wrong, who knows why."

### Failure analysis

A practical evaluation workflow, built directly on the diagnostic breakdown above:

```text
1. Build a test set of realistic (question, expected answer or expected source) pairs.
2. Run the full pipeline; for every failure, check context relevance FIRST
   (did retrieval even find the right information?).
3. If retrieval failed: debug ingestion/chunking (01) or retrieval strategy (03) —
   try a different chunk size, add keyword search, add reranking.
4. If retrieval succeeded but the answer is still wrong: debug faithfulness
   (prompt construction, 04) — is the prompt clearly instructing the model to stick
   to the provided sources? Is context ordering burying the relevant chunk?
5. Re-run the SAME test set after any change, to confirm the fix actually helped
   and didn't regress something else (the same discipline as 04-training-dynamics...
   validation tracking, applied to a RAG pipeline instead of a training loop).
```

[Project 5 in the RAG curriculum](../Projects/07-rag-project-curriculum.md) is built specifically around constructing this kind of evaluation pipeline.

## Common Misconceptions

- **"If the final answer looks right, the system is working correctly."** A right-looking answer can mask a retrieval failure the model happened to paper over with its own general knowledge instead of the actual sources — exactly the failure mode faithfulness checking exists to catch, since "looks right" and "faithful to the given sources" are different properties.
- **"One aggregate RAG quality score is enough to track."** The retrieval/context-relevance/faithfulness/answer-relevance breakdown exists specifically because a single blended score can't tell you which subsystem to fix.
- **"LLM-as-judge faithfulness scoring is unnecessary if the model is well-prompted."** Even a well-prompted model can still occasionally include unsupported claims — faithfulness checking is a detection mechanism, prompting is a prevention mechanism, and you want both, not just one.

## Summary

Decompose RAG evaluation into retrieval metrics (precision/recall/MRR/NDCG against a labeled relevance set) and generation metrics (context relevance, faithfulness, answer relevance) specifically so that a wrong final answer can be traced to its actual root cause — a retrieval failure or a generation failure — rather than treated as one undifferentiated problem.

## Next

[`06-advanced-rag-and-deployment.md`](./06-advanced-rag-and-deployment.md) — more sophisticated RAG architectures, and taking a validated system to production.

## Practice

[`../Exercises/rag.md`](../Exercises/rag.md). Project: [Project 5 — RAG evaluation pipeline](../Projects/07-rag-project-curriculum.md).
