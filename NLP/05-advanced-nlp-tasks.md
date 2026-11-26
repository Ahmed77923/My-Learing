# Advanced NLP Tasks

## Introduction

This file is a tour of the task landscape NLP techniques (traditional ML, RNNs, and — as of [`06-transformers-for-nlp.md`](./06-transformers-for-nlp.md) — transformers) get applied to. Knowing the task landscape matters because it's what tells you which technique and which evaluation metric actually fit a given real-world problem.

## Prerequisites

[`03-traditional-ml-for-nlp.md`](./03-traditional-ml-for-nlp.md), [`04-deep-learning-for-nlp.md`](./04-deep-learning-for-nlp.md).

## Core Concepts

### Named Entity Recognition (NER)

Identify and classify spans of text referring to real-world entities: people, organizations, locations, dates.

```text
"Ahmed trained a ResNet18 model in Kigali in 2026."
→ [Ahmed: PERSON] [ResNet18: MODEL/MISC] [Kigali: LOCATION] [2026: DATE]
```

This is a **sequence labeling** task — one label per token (commonly using a `B-/I-/O` tagging scheme: Begin-entity, Inside-entity, Outside), not one label for the whole document the way [`03-traditional-ml-for-nlp.md`](./03-traditional-ml-for-nlp.md)'s classification tasks are. This is precisely why NER needs a different model output shape than spam detection — RNNs ([`04`](./04-deep-learning-for-nlp.md)) and transformers both naturally support per-token outputs, which is why they're standard for this task.

### Part-of-Speech (POS) tagging

Label each token with its grammatical role (noun, verb, adjective, ...). POS tags are often a *prerequisite feature* for other tasks — correct lemmatization ([`01-fundamentals-and-preprocessing.md`](./01-fundamentals-and-preprocessing.md)) of "better" to "good" needs to know it's being used as an adjective, not a verb like "to better oneself."

### Text summarization

```text
Extractive:  select and concatenate existing sentences/phrases from the source text
Abstractive: generate NEW sentences that capture the meaning, potentially using words
             not in the source at all
```

Extractive summarization can be done with classical techniques (score sentences by TF-IDF-weighted importance, pick the top-N); abstractive summarization requires a generative sequence model (an RNN or transformer decoder — see [Project 7 in the NLP curriculum](../Projects/06-nlp-project-curriculum.md)) and is a meaningfully harder problem, since the model has to actually understand and re-express content, not just select it.

### Machine translation

The canonical **sequence-to-sequence** task: an encoder reads the source-language sentence, a decoder generates the target-language sentence. This is the exact task that motivated attention in [`04-deep-learning-for-nlp.md`](./04-deep-learning-for-nlp.md) and then the full transformer in [`06-transformers-for-nlp.md`](./06-transformers-for-nlp.md) — "Attention Is All You Need" (the transformer paper) was originally a machine translation paper.

### Question answering

```text
Extractive QA:  find the answer span WITHIN a given passage ("Where does the passage say X happened?")
Open-domain QA: find or generate an answer without being given the specific passage up front —
                requires retrieval first (this is exactly where RAG, in ../RAG/README.md, comes in)
```

Extractive QA is a span-prediction task (predict start and end token positions within a passage) — BERT-style models ([`06-transformers-for-nlp.md`](./06-transformers-for-nlp.md)) are a standard fit. Open-domain QA is the direct motivation for [`../RAG/00-why-rag-and-architecture.md`](../RAG/00-why-rag-and-architecture.md): you can't answer a question about information the model never saw, so you first have to *retrieve* a relevant passage, then run extractive (or generative) QA against it.

### Topic modeling

Discover latent themes across a *collection* of documents, without labeled data — this is **unsupervised** (see [`../Machine-Learning/01-foundations-and-workflow.md`](../Machine-Learning/01-foundations-and-workflow.md)'s supervised/unsupervised distinction). Latent Dirichlet Allocation (LDA) is the classic approach: model each document as a mixture of topics, and each topic as a distribution over words, then infer both from the corpus using the word co-occurrence patterns.

### Information extraction

A broader category covering NER, relation extraction ("who works for whom," extracted as structured `(entity, relation, entity)` triples), and event extraction. The output is structured data pulled *out of* unstructured text — directly useful as input to a SQL database ([`../SQL/README.md`](../SQL/README.md)) or a knowledge graph.

### Text similarity

"How similar are these two pieces of text?" — the representation from [`02-text-representation.md`](./02-text-representation.md) you use directly determines what "similar" means:

```text
TF-IDF + cosine similarity:  similar = shares many of the same important words
Embedding + cosine similarity: similar = similar MEANING, even with completely different words
                                 ("car" and "automobile" are TF-IDF-dissimilar but embedding-similar)
```

This exact distinction — lexical similarity vs. semantic similarity — is the foundation of [`../RAG/03-retrieval-strategies.md`](../RAG/03-retrieval-strategies.md)'s keyword-search-vs-semantic-search comparison; nothing new happens there conceptually, it's this same idea applied at a larger scale with better embeddings.

## Common Misconceptions

- **"NER and text classification use the same kind of model output."** NER needs per-token output (sequence labeling); classification needs one output per document — this difference shapes the entire model architecture choice, not just a post-processing detail.
- **"Extractive and abstractive summarization are just different degrees of the same technique."** Extractive summarization is fundamentally a selection/ranking problem; abstractive summarization is a generation problem requiring a model that can produce novel, fluent text — qualitatively different difficulty and qualitatively different model requirements.
- **"Open-domain question answering is 'just QA with a bigger document.'** It requires an entirely separate retrieval step before QA even begins — this is precisely the problem RAG was built to solve, not a variant of extractive QA you can brute-force by feeding in more text.

## Summary

Different NLP tasks need genuinely different model output shapes (per-document label, per-token label, generated sequence, ranked similarity) — recognizing *which kind* of task you're facing is the first and most important step in picking the right technique.

## Next

[`06-transformers-for-nlp.md`](./06-transformers-for-nlp.md) — the architecture that, in various configurations, now dominates nearly every task described in this file.

## Practice

[`../Exercises/nlp.md`](../Exercises/nlp.md). Projects: [Project 6 — NER](../Projects/06-nlp-project-curriculum.md), [Project 7 — summarization](../Projects/06-nlp-project-curriculum.md).
