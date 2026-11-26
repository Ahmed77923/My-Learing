# RAG Exercise Solutions

Corresponds to [`../rag.md`](../rag.md).

## Beginner

**1.**
```python
from sentence_transformers import SentenceTransformer
import numpy as np

model = SentenceTransformer("all-MiniLM-L6-v2")
docs = [open(p).read() for p in markdown_paths]
doc_embeddings = model.encode(docs, normalize_embeddings=True)

query_embedding = model.encode("why do residual connections help training?", normalize_embeddings=True)
similarities = doc_embeddings @ query_embedding
top_indices = np.argsort(similarities)[::-1][:3]
```

**2.** Fixed-size (e.g. 500 chars) typically produces the most uniform chunk count; sentence-based and paragraph-based will vary more, often producing FEWER, more variably-sized chunks on well-structured markdown — report the actual counts you observe, they'll depend on your specific documents.

**3.** For most text embedding models (which output normalized vectors), cosine similarity and dot product should rank identically; Euclidean distance CAN rank differently if vector magnitudes vary — explain any discrepancy by checking whether your embeddings were actually normalized.

## Intermediate

**4.**
```python
from rank_bm25 import BM25Okapi
tokenized_corpus = [doc.split() for doc in docs]
bm25 = BM25Okapi(tokenized_corpus)
bm25_scores = bm25.get_scores("exact_function_name".split())
```
Expect BM25 to rank a document containing the EXACT rare term far higher than semantic search would, if semantic search has no strong signal for that specific rare token.

**5.**
```python
def rrf(rankings_list, k=60):
    scores = {}
    for ranking in rankings_list:
        for rank, doc_id in enumerate(ranking):
            scores[doc_id] = scores.get(doc_id, 0) + 1 / (k + rank + 1)
    return sorted(scores, key=scores.get, reverse=True)
```

**6.**
```python
import re
def extract_citations(answer, sources):
    cited = {int(n) for n in re.findall(r"\[Source (\d+)\]", answer)}
    return [sources[i-1] for i in cited if 0 < i <= len(sources)]
```

## Advanced

**7.**
```python
def precision_at_k(retrieved_ids, relevant_ids, k=5):
    top_k = retrieved_ids[:k]
    return len(set(top_k) & set(relevant_ids)) / k

def mrr(retrieved_ids, relevant_ids):
    for rank, doc_id in enumerate(retrieved_ids, start=1):
        if doc_id in relevant_ids:
            return 1 / rank
    return 0.0
```
Average both across your 10-20 test queries.

**8.** Write a judge prompt: "Given this context and this answer, is every claim in the answer directly supported by the context? Score 1-5 and explain." Compare judge scores against your own manual grades on the same 5 cases — report the agreement rate honestly, including any disagreements.

**9.** Add `CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")` scoring to the fused top-50 from exercise 5, re-sort by cross-encoder score, take the new top-5, and re-run exercise 7's precision@5 — report whether it actually improved, since it isn't guaranteed to on every corpus.
