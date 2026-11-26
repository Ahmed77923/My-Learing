# RAG Exercises

Solutions: [`solutions/rag-solutions.md`](./solutions/rag-solutions.md). The full project curriculum is [`../Projects/07-rag-project-curriculum.md`](../Projects/07-rag-project-curriculum.md) — these exercises are smaller, faster checks of individual concepts from each RAG file.

## Beginner

1. Implement naive semantic search (embed, cosine similarity, rank — no vector database) over 10 of this repository's own `.md` files, and query it with a question you know the answer to.
2. Chunk a long document three different ways (fixed-size, sentence-based, paragraph-based) and compare the resulting chunk count and average chunk length for each.
3. Compute cosine similarity, Euclidean distance, and dot product between the same two embedding vectors, and explain in writing why they rank a THIRD vector differently relative to a query, if they do.

## Intermediate

4. Implement BM25 from a library (or from scratch using the formula in [`../RAG/03-retrieval-strategies.md`](../RAG/03-retrieval-strategies.md)) and compare its top-5 results against semantic search's top-5 on a query containing an exact rare term (e.g. a specific function name from this repository's code).
5. Implement Reciprocal Rank Fusion combining the two ranked lists from exercise 4, and confirm the fused ranking reasonably reflects both signals.
6. Build the citation-extraction regex from [`../RAG/04-generation-and-citations.md`](../RAG/04-generation-and-citations.md) and test it against a hand-written fake LLM answer containing `[Source 1]` and `[Source 3]` markers.

## Advanced

7. Build a small labeled retrieval evaluation set (10 queries, known relevant chunk IDs) over your exercise-1 corpus, and compute precision@5 and MRR for your semantic search implementation.
8. Write an LLM-as-judge prompt that scores faithfulness given a (context, generated answer) pair, and validate it against 5 cases you've manually graded yourself — report how often the judge agreed with you.
9. Add a cross-encoder reranking step to exercise 4's combined results, and measure whether precision@5 (from exercise 7's test set) actually improves.
