# Ingestion and Chunking

## Introduction

Before anything can be retrieved, it has to be extracted, cleaned, split into retrievable pieces, and embedded. This file covers that pipeline — the part of RAG that happens once (or periodically), ahead of any user query, as shown in [`00-why-rag-and-architecture.md`](./00-why-rag-and-architecture.md)'s architecture diagram.

## Prerequisites

[`00-why-rag-and-architecture.md`](./00-why-rag-and-architecture.md).

## Core Concepts

### Data extraction and document parsing

Real documents aren't plain text — PDFs have layout, columns, tables, and headers mixed together; HTML has markup and navigation chrome around the actual content; Word documents have styles and embedded objects. **Parsing** extracts the actual textual content from whatever source format you're given, ideally preserving useful structure (section headers, table boundaries) rather than flattening everything into one undifferentiated blob.

```python
# Example: extracting text from a PDF, page by page
from pypdf import PdfReader

reader = PdfReader("document.pdf")
pages_text = [page.extract_text() for page in reader.pages]
```

**A real, common failure mode worth naming:** PDF text extraction can scramble multi-column layouts (reading left-to-right across columns instead of down one column then the next) or lose table structure entirely, turning a table into a jumble of numbers with no row/column relationship. This is exactly why [Project 2 in the RAG curriculum](../Projects/07-rag-project-curriculum.md) (search over a PDF collection) is a genuinely non-trivial first project, not a trivial wrapper around a PDF library.

### Cleaning

Similar to [`../NLP/01-fundamentals-and-preprocessing.md`](../NLP/01-fundamentals-and-preprocessing.md)'s text cleaning, but with a different goal: here you're preparing text for *chunking and embedding*, not for a traditional NLP pipeline — the goal is removing noise that would hurt retrieval quality (repeated headers/footers on every page, navigation boilerplate, excessive whitespace) while **preserving** the actual semantic content and structure, since embeddings (next file) are sensitive to what text is actually present.

### Chunking — why it exists

An embedding model and an LLM's context window both have size limits ([`../LLMs/03-gpt-bert-and-model-families.md`](../LLMs/03-gpt-bert-and-model-families.md)) — you cannot embed or retrieve "an entire 300-page document" as one unit meaningfully. **Chunking** splits documents into smaller passages, each embedded and indexed separately, so retrieval can find the *specific relevant passage* rather than an entire document most of which is irrelevant to a given query.

### Chunking strategies

```text
Fixed-size chunking:      split every N tokens/characters, regardless of content boundaries.
                          Simple, fast, but can split a sentence or idea awkwardly in half.

Sentence-based chunking:   split on sentence boundaries, then group sentences up to a size limit.
                          Respects at least one natural language boundary.

Paragraph/section-based:   split on structural boundaries (headings, paragraphs) when the source
                          document has them. Often the best quality-to-effort ratio for
                          well-structured documents (like this repository's own Markdown files).

Semantic chunking:         split where the MEANING shifts, not just where a fixed size limit is
                          hit — e.g. compute embeddings for consecutive sentences and split where
                          similarity drops sharply. Higher quality, more compute-expensive.

Recursive chunking:        try splitting on the largest structural boundary first (e.g. "##"
                          headings); if a resulting chunk is still too large, recursively split
                          it on the next smaller boundary (paragraphs, then sentences).
```

```python
def chunk_by_sentences(text: str, max_chars: int = 500) -> list[str]:
    sentences = text.split(". ")
    chunks, current = [], ""
    for sentence in sentences:
        if len(current) + len(sentence) <= max_chars:
            current += sentence + ". "
        else:
            chunks.append(current.strip())
            current = sentence + ". "
    if current:
        chunks.append(current.strip())
    return chunks
```

### Chunk size and overlap — the real trade-off

```text
Chunk too large:   retrieval becomes less precise (a chunk might contain the relevant sentence
                   buried among a lot of irrelevant text, diluting the embedding's specificity
                   and wasting context-window space with irrelevant content once retrieved)

Chunk too small:   loses surrounding context needed to correctly interpret the chunk in isolation
                   (a chunk containing only "It increased by 40%" is useless without knowing
                   what "it" refers to)

Overlap:           adjacent chunks share some text at their boundary (e.g. the last 50 tokens of
                   chunk N are repeated as the first 50 tokens of chunk N+1), so an idea that
                   straddles a chunk boundary isn't completely lost from EITHER chunk
```

There is no universal correct chunk size — it depends on document structure and the embedding model's own effective working range (next file). A common practical starting point is 200–500 tokens per chunk with 10–20% overlap, then tuned empirically against your own retrieval evaluation ([`05-evaluation.md`](./05-evaluation.md)) rather than assumed correct from a blog post's recommendation.

### Metadata

Each chunk should carry metadata alongside its text and embedding: source document name, section/page number, creation date, author, access permissions. This metadata enables **filtering** at retrieval time (e.g. "only search documents from this department," or "only search documents created after this date") — a direct application of the same filtering concepts from [`../SQL/01-fundamentals-select-where-orderby.md`](../SQL/01-fundamentals-select-where-orderby.md)'s `WHERE` clause, just applied inside a vector database's query API instead of SQL. Metadata is also what makes **citations** ([`04-generation-and-citations.md`](./04-generation-and-citations.md)) possible at all — you can't cite "a source" meaningfully without knowing which document and section a retrieved chunk actually came from.

## Technical Details — ingestion as a data pipeline, not a one-off script

For any non-trivial document collection, ingestion deserves the same engineering discipline as [`../Data-Engineering/README.md`](../Data-Engineering/README.md)'s ETL pipelines: idempotent re-processing (re-running ingestion on an unchanged document shouldn't duplicate its chunks), incremental updates (only re-embed documents that actually changed, not the entire corpus every time), and error handling for malformed/unparseable source files that shouldn't silently halt the whole ingestion run.

## Common Misconceptions

- **"Bigger chunks are safer because they contain more context."** Past a point, bigger chunks dilute the embedding's specificity and waste retrieved context-window space on irrelevant text — there's a real ceiling past which "more context per chunk" stops helping and starts hurting retrieval precision.
- **"Chunking is a one-time, set-it-and-forget-it decision."** Different document types (dense legal text vs. conversational FAQ vs. code) genuinely benefit from different chunking strategies — treat chunk size/strategy as a tunable hyperparameter you evaluate, not a fixed default.
- **"PDF text extraction is a solved, reliable step."** It's one of the most common sources of silent, hard-to-detect ingestion quality problems (scrambled columns, lost tables) — worth spot-checking extracted text against the original document, especially for anything with complex layout.

## Summary

Ingestion parses raw documents into clean text, chunks that text into retrievable passages sized to balance specificity against context, and attaches metadata enabling filtering and citation — all of this happens before a single user query, and its quality is a hard ceiling on how good retrieval can ever be, no matter how good the retrieval algorithm itself is.

## Next

[`02-embeddings-and-vector-databases.md`](./02-embeddings-and-vector-databases.md) — turning these chunks into something searchable by meaning.

## Practice

[`../Exercises/rag.md`](../Exercises/rag.md). Project: [Project 2 — search over a PDF collection](../Projects/07-rag-project-curriculum.md).
