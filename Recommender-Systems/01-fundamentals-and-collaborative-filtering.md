# Recommender Systems: Fundamentals and Collaborative Filtering

## Introduction

### What a recommender system does, and why it exists

A recommender system predicts which items a specific user would like, out of a catalog usually far too large for the user to browse exhaustively — exactly the problem facing an e-commerce catalog like the one behind your own [`../SQL/05-business-analytics-case-study.md`](../SQL/05-business-analytics-case-study.md) (`products`, `customers`, `orders`): with thousands of products, showing every customer the same generic bestseller list leaves obvious revenue (and user satisfaction) on the table compared to showing each customer items they're personally likely to want.

## Prerequisites

[`../Machine-Learning/01-foundations-and-workflow.md`](../Machine-Learning/01-foundations-and-workflow.md).

## Core Concepts

### The cold-start problem

```text
New user cold-start:  a brand-new user has no purchase/rating history — what do you recommend
                      them with literally no personal data to go on?
New item cold-start:   a brand-new product has no purchase/rating history either — how does it
                      ever get recommended to anyone, if recommendation relies on past
                      interaction data that doesn't exist for it yet?
```

This is the single most persistent practical problem in recommender systems — nearly every design choice described in this file and [`02`](./02-content-based-and-hybrid-systems.md) is partly shaped by how it handles (or fails to handle) cold start.

### Collaborative filtering — "users like you also liked..."

Collaborative filtering makes recommendations purely from the pattern of user-item interactions (ratings, purchases, clicks) — with **no need to know anything about the items' own content** (no product descriptions, no categories needed at all, just the interaction matrix itself).

```text
User-item interaction matrix (rows = users, columns = products, cells = rating/purchase):

           Product A   Product B   Product C   Product D
User 1         5           3           ?           1
User 2         4           ?           2           1
User 3         1           1           5           ?
```

**User-based collaborative filtering:** find users with similar interaction patterns to the target user (via a similarity measure — cosine similarity, exactly [`../RAG/02-embeddings-and-vector-databases.md`](../RAG/02-embeddings-and-vector-databases.md)'s same formula, just applied to rows of this interaction matrix instead of embedding vectors), then recommend items those similar users liked that the target user hasn't tried yet.

**Item-based collaborative filtering:** instead find items with similar *patterns of who liked them* (comparing columns of the matrix rather than rows), then recommend items similar to ones the target user already liked. Item-based approaches are often more stable in practice, because item-to-item similarity patterns tend to shift more slowly over time than any individual user's evolving preferences do.

### Matrix factorization — the more scalable modern approach

Rather than directly comparing rows/columns of a (typically enormous, and overwhelmingly empty — a "sparse" matrix, since most users haven't rated most items) interaction matrix, **matrix factorization** decomposes it into two much smaller matrices:

$$
R \approx U V^T
$$

where $R$ is the (sparse) interaction matrix, $U$ is a (users × $k$) matrix of learned **user latent factors**, and $V$ is an (items × $k$) matrix of learned **item latent factors**, with $k$ much smaller than the number of users or items. This is conceptually [`../Mathematics-Statistics/01-linear-algebra.md`](../Mathematics-Statistics/01-linear-algebra.md)'s SVD, applied to a sparse, incomplete matrix (the real interaction matrix is missing most entries — that's exactly what you're trying to predict) — the latent factors are learned by minimizing reconstruction error on the entries you *do* observe, via gradient descent ([`../Mathematics-Statistics/02-calculus-and-optimization.md`](../Mathematics-Statistics/02-calculus-and-optimization.md)), not computed via exact SVD, since exact SVD requires a complete matrix.

**Why this solves collaborative filtering's biggest practical problem:** computing user-user or item-item similarity directly, as above, doesn't scale well to millions of users/items (comparing every pair is computationally expensive); once trained, matrix factorization reduces a recommendation to a simple dot product between a user's latent vector and an item's latent vector — fast to compute at request time, exactly the same practical motivation as [`../RAG/02-embeddings-and-vector-databases.md`](../RAG/02-embeddings-and-vector-databases.md)'s vector database existing to make embedding similarity search fast at scale.

### Collaborative filtering's own cold-start weakness

Collaborative filtering fundamentally needs interaction data to work at all — it has **no mechanism whatsoever** to recommend a brand-new item with zero interactions yet, or to say anything useful about a brand-new user with no history, since both similarity-based and matrix-factorization approaches are built entirely from *patterns in past interactions* that simply don't exist yet for either case. This exact weakness is what motivates [`02-content-based-and-hybrid-systems.md`](./02-content-based-and-hybrid-systems.md)'s content-based approach, which has the opposite strength and weakness profile.

## Common Misconceptions

- **"Collaborative filtering needs to understand what a product actually is."** It deliberately doesn't — it works purely from interaction patterns, which is both its main strength (works for any domain with no manual content tagging needed) and its main weakness (the cold-start problem above).
- **"User-based and item-based collaborative filtering always give similar recommendations."** They can diverge meaningfully, and item-based is often preferred in practice specifically because item-similarity patterns tend to be more stable over time than any one user's shifting behavior.
- **"Matrix factorization requires a complete, fully-filled interaction matrix."** The entire point is that it works from a sparse, mostly-empty matrix — learning latent factors from the observed entries and using them to predict the missing ones, never requiring a complete matrix upfront.

## Summary

Collaborative filtering recommends based purely on interaction patterns (user-based or item-based similarity, or the more scalable matrix factorization), with no need to understand item content — at the direct cost of a fundamental inability to recommend genuinely new users or items with no interaction history yet.

## Next

[`02-content-based-and-hybrid-systems.md`](./02-content-based-and-hybrid-systems.md) — the approach that directly addresses collaborative filtering's cold-start weakness.

## Practice

[`../Exercises/recommender-systems.md`](../Exercises/recommender-systems.md).
