# Content-Based and Hybrid Recommender Systems

## Introduction

[`01-fundamentals-and-collaborative-filtering.md`](./01-fundamentals-and-collaborative-filtering.md) ended on collaborative filtering's cold-start weakness: it has no mechanism to recommend a brand-new item with no interaction history. **Content-based filtering** solves this with the exact opposite strategy: ignore interaction patterns entirely, and recommend based on the actual *attributes* of items and users' stated/inferred preferences for those attributes.

## Prerequisites

[`01-fundamentals-and-collaborative-filtering.md`](./01-fundamentals-and-collaborative-filtering.md).

## Core Concepts

### Content-based filtering

```text
1. Represent each item as a FEATURE VECTOR describing its content
   (product_category_name, price range, brand — from ../SQL/05-business-analytics-case-study.md's
   products table; or TF-IDF/embedding vectors of a product description,
   ../NLP/02-text-representation.md / ../LLMs/01-tokenization-and-embeddings.md)
2. Represent each user's preferences as a vector too — e.g. the average feature vector of
   items they've previously liked/purchased
3. Recommend items whose feature vector is most SIMILAR to the user's preference vector
   (cosine similarity — ../RAG/02-embeddings-and-vector-databases.md's exact same formula again)
```

```python
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

descriptions = ["wireless bluetooth headphones", "wired bluetooth headphones", "running shoes"]
tfidf = TfidfVectorizer().fit_transform(descriptions)
similarity_matrix = cosine_similarity(tfidf)   # how similar is each product to every other, by TEXT content
```

This is literally [`../NLP/02-text-representation.md`](../NLP/02-text-representation.md)'s TF-IDF and [`../NLP/05-advanced-nlp-tasks.md`](../NLP/05-advanced-nlp-tasks.md)'s text similarity, applied to product descriptions instead of general documents — recognizing recommender systems as another consumer of the same NLP representation techniques, not a separate discipline requiring new foundational tools.

### Why content-based filtering fixes exactly collaborative filtering's weakness

A brand-new product with zero purchases can still be recommended immediately, the moment its content/attributes are known (its description, category, price) — no interaction history is needed at all, since similarity is computed from content, not from who has or hasn't purchased it yet. This directly and completely solves the **new-item cold-start** problem from [`01-fundamentals-and-collaborative-filtering.md`](./01-fundamentals-and-collaborative-filtering.md).

### Content-based filtering's own weakness, symmetric to collaborative filtering's

```text
Collaborative filtering:  needs interaction data, has NO notion of item content at all
Content-based filtering:   needs item content/attributes, has NO notion of "users like you" —
                           it can only ever recommend items SIMILAR to what a user already
                           liked, with no mechanism to surprise them with something genuinely
                           different that other similar USERS happened to enjoy
```

Content-based systems tend toward a **filter bubble** — recommending more of the same narrow category a user has already shown interest in, with no path to discovering something outside that profile, since nothing in the content-based mechanism ever looks at *other users'* behavior at all.

### Hybrid systems — combining both, deliberately

```text
Weighted hybrid:    compute a final score as a weighted combination of the collaborative
                    filtering score and the content-based score for each candidate item.
Switching hybrid:    use content-based filtering specifically for cold-start cases (new users/
                    items with insufficient interaction data), switch to collaborative
                    filtering once enough interaction data has accumulated.
Feature augmentation: use one approach's output as an additional INPUT FEATURE to the other
                    (e.g. feed a content-based similarity score into a larger model that also
                    uses collaborative signals).
```

**Why switching hybrids are a particularly natural fit for the cold-start problem specifically:** they directly target the asymmetry between the two approaches' weaknesses — content-based filtering's strength (no interaction history needed) is deployed exactly where collaborative filtering's weakness (needs interaction history) would otherwise leave a gap, and the system transitions to collaborative filtering's typically-stronger personalization once that gap closes naturally as interaction data accumulates.

## Common Misconceptions

- **"Content-based filtering is always worse than collaborative filtering because it only recommends 'more of the same.'** For users with a clear, narrow, well-defined preference (certain product categories, certain genres), that's often exactly what they want — the filter-bubble framing is a real risk, not a universal failure mode.
- **"Hybrid systems are strictly more complex with no real benefit over picking one approach."** The cold-start problem is real and persistent enough in practice that most production recommender systems genuinely are hybrids, specifically to cover both approaches' blind spots.

## Summary

Content-based filtering recommends from item attributes/content rather than interaction patterns, directly solving the new-item cold-start problem at the cost of a filter-bubble tendency and no "discover what similar users liked" capability; hybrid systems combine both approaches deliberately, commonly switching to content-based specifically to cover collaborative filtering's cold-start gap.

## Next

[`03-deep-learning-recommenders-and-evaluation.md`](./03-deep-learning-recommenders-and-evaluation.md).

## Practice

[`../Exercises/recommender-systems.md`](../Exercises/recommender-systems.md).
