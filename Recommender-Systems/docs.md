# Recommender Systems

## Theory

- [`01-fundamentals-and-collaborative-filtering.md`](./01-fundamentals-and-collaborative-filtering.md)
- [`02-content-based-and-hybrid-systems.md`](./02-content-based-and-hybrid-systems.md)
- [`03-deep-learning-recommenders-and-evaluation.md`](./03-deep-learning-recommenders-and-evaluation.md)

## Practical Implementation

- [`collaborative_filtering.ipynb`](./collaborative_filtering.ipynb) — user-based and item-based CF from scratch, RMSE evaluation, compared against `TruncatedSVD` matrix factorization.
- [`content_based_and_hybrid.ipynb`](./content_based_and_hybrid.ipynb) — content-based filtering on item features, a tunable hybrid score, and a cold-start-user walkthrough.
- [`evaluation_and_ranking_metrics.ipynb`](./evaluation_and_ranking_metrics.ipynb) — Precision@K, Recall@K, NDCG implemented from scratch, comparing all approaches above.
- [`projects/movie_recommender_project.ipynb`](./projects/movie_recommender_project.ipynb) — end-to-end synthetic movie recommender: ratings → CF model → top-N recommendations with titles → evaluation.

## Exercises

[`../Exercises/recommender-systems.md`](../Exercises/recommender-systems.md).
