# Deep Learning Recommenders and Evaluation

## Introduction

This file covers the modern, embedding-based neural extension of matrix factorization, and the specific evaluation methodology recommender systems need — which differs from both classification metrics ([`../Machine-Learning/03-model-evaluation-and-tuning.md`](../Machine-Learning/03-model-evaluation-and-tuning.md)) and retrieval metrics ([`../RAG/05-evaluation.md`](../RAG/05-evaluation.md)), while reusing ideas from both.

## Prerequisites

[`01-fundamentals-and-collaborative-filtering.md`](./01-fundamentals-and-collaborative-filtering.md), [`02-content-based-and-hybrid-systems.md`](./02-content-based-and-hybrid-systems.md), [`../Deep Learning/01-neural-network-foundations.md`](../Deep%20Learning/01-neural-network-foundations.md).

## Core Concepts

### Neural collaborative filtering — matrix factorization, generalized

[`01-fundamentals-and-collaborative-filtering.md`](./01-fundamentals-and-collaborative-filtering.md)'s matrix factorization predicts a rating as a simple dot product of user and item latent vectors: $\hat r_{ui} = u_i \cdot v_j$. **Neural collaborative filtering** replaces that fixed dot product with a learned neural network that takes the user and item embeddings as input:

```python
import torch.nn as nn

class NeuralCF(nn.Module):
    def __init__(self, num_users, num_items, embedding_dim=32):
        super().__init__()
        self.user_embedding = nn.Embedding(num_users, embedding_dim)   # exactly ../LLMs/01's
        self.item_embedding = nn.Embedding(num_items, embedding_dim)   # embedding lookup table
        self.fc = nn.Sequential(
            nn.Linear(embedding_dim * 2, 64), nn.ReLU(),
            nn.Linear(64, 1),
        )

    def forward(self, user_ids, item_ids):
        u = self.user_embedding(user_ids)
        v = self.item_embedding(item_ids)
        combined = torch.cat([u, v], dim=-1)
        return self.fc(combined)
```

`nn.Embedding` here is exactly the same lookup-table mechanism from [`../LLMs/01-tokenization-and-embeddings.md`](../LLMs/01-tokenization-and-embeddings.md) — a user ID and an item ID are each just a "token" being mapped to a learned dense vector, and this entire architecture is a direct, concrete instance of [`../Deep Learning/01-neural-network-foundations.md`](../Deep%20Learning/01-neural-network-foundations.md)'s basic feedforward network, applied to recommendation. **Why a learned network can outperform a fixed dot product:** it can capture non-linear interactions between user and item factors that a simple dot product, by construction, cannot represent — the trade-off is more parameters to train and more risk of overfitting ([`../Deep Learning/02-training-dynamics-and-regularization.md`](../Deep%20Learning/02-training-dynamics-and-regularization.md)) on sparse interaction data.

### Two-tower architectures — the pattern underneath most large-scale production recommenders

```text
User Tower (a neural network):   user features (history, demographics) → user embedding vector
Item Tower (a separate network):  item features (content, ../02-content-based-and-hybrid-
                                   systems.md) → item embedding vector
Score = similarity(user embedding, item embedding)   — cosine similarity or dot product,
                                                        exactly ../RAG/02-embeddings-and-
                                                        vector-databases.md's formulas
```

**Why this architecture scales to huge catalogs, directly connecting to RAG's own scaling solution:** item embeddings can be precomputed offline (they don't depend on which specific user is querying) and stored in a vector database ([`../RAG/02-embeddings-and-vector-databases.md`](../RAG/02-embeddings-and-vector-databases.md)) with approximate nearest-neighbor indexing — at request time, you only need to compute *one* new embedding (the current user's) and retrieve the nearest item embeddings, using exactly the same ANN search machinery RAG uses to retrieve relevant document chunks. Recommendation and retrieval, at this architectural level, are literally the same underlying operation applied to different embedding spaces.

### Evaluation — why accuracy/RMSE alone is insufficient here too

Predicting a rating accurately (low RMSE, [`../Machine-Learning/03-model-evaluation-and-tuning.md`](../Machine-Learning/03-model-evaluation-and-tuning.md)) is not the same as recommending *well*, because what actually matters in production is usually the **ranked list** shown to a user, not an isolated rating prediction:

```text
Precision@k / Recall@k:  of the top-k recommended items, how many did the user actually
                          engage with? (Exactly ../RAG/05-evaluation.md's retrieval metrics,
                          reused here with "relevant document" replaced by "item the user liked")
NDCG:                      rewards relevant items appearing EARLIER in the ranked list more than
                          later — a recommender that buries the one truly great recommendation
                          at position #20 scores worse than one that places it at #1, even if
                          both technically "included" it somewhere in a longer list.
Diversity / novelty:       does the recommended list only ever repeat the same narrow category
                          (the content-based filter-bubble risk from 02-content-based-and-
                          hybrid-systems.md), or does it genuinely vary? A system can score
                          well on precision while still being a poor, repetitive experience.
Coverage:                  what fraction of the ENTIRE catalog ever gets recommended to anyone?
                          Low coverage suggests the system is only ever surfacing a narrow
                          subset of popular items — a real, common failure mode worth checking
                          for directly, not something precision/recall alone would reveal.
```

## Common Misconceptions

- **"A recommender with low rating-prediction error (RMSE) is necessarily a good recommender."** Ranking quality (precision@k, NDCG) is what actually matters for the user-facing product; a model can predict ratings accurately while still producing a poorly-ordered or repetitive final recommended list.
- **"Neural recommenders are always better than matrix factorization."** On sparse, modestly-sized interaction data, the added capacity of a neural network can overfit rather than help — matrix factorization remains a strong, simpler baseline worth comparing against before assuming more complexity is warranted.
- **"High precision@k alone means the recommender system is working well for users."** Diversity and coverage can reveal a system that's technically precise but repetitive and narrow — both matter for actual user satisfaction, not just precision.

## Summary

Neural collaborative filtering replaces matrix factorization's fixed dot product with a learned network capturing non-linear user-item interactions; two-tower architectures let user and item embeddings be computed independently and matched via the same vector-similarity-and-ANN-indexing machinery RAG uses; evaluation needs ranking-aware metrics (precision@k, NDCG) plus diversity and coverage, not just rating-prediction accuracy.

## Practice

[`../Exercises/recommender-systems.md`](../Exercises/recommender-systems.md) — build a matrix factorization recommender against a synthetic version of your own `SQL/asssiment.sql` e-commerce schema (customers × products interaction matrix) and evaluate it with precision@k.
