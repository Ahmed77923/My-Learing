# Recommender Systems Exercises

No solutions file — check your reasoning against [`../Recommender-Systems/`](../Recommender-Systems/README.md).

## Beginner

1. Construct a small (5 users × 5 items) toy ratings matrix by hand, with some missing entries, and manually compute user-user cosine similarity between two users.
2. Using that same matrix, manually compute item-item similarity between two items instead, and compare which pairs come out most similar under each approach.
3. Explain in your own words why a brand-new item with zero ratings can never be recommended by pure collaborative filtering.

## Intermediate

4. Build a simple content-based recommender using TF-IDF similarity over a toy set of product descriptions (reusing [`../NLP/02-text-representation.md`](../NLP/02-text-representation.md) directly), and recommend items similar to one a "user" has liked.
5. Implement matrix factorization from scratch using gradient descent (not a library) on your exercise-1 toy matrix, and confirm the learned $U V^T$ approximately reconstructs the known ratings.
6. Design (on paper) a switching hybrid system combining exercises 4 and 5, specifying exactly when it would switch from content-based to collaborative filtering.

## Advanced

7. Build a two-tower neural recommender in PyTorch on a small synthetic interaction dataset, and precompute item embeddings for fast retrieval.
8. Evaluate your exercise-7 model with precision@5 and NDCG, not just rating-prediction RMSE, and explain why you chose those metrics.
9. Using the `../SQL/asssiment.sql` e-commerce schema as inspiration, design (on paper) a complete recommender system architecture for that catalog, specifying which approach (collaborative, content-based, hybrid, neural) you'd use and why, given the cold-start considerations from [`../Recommender-Systems/01-fundamentals-and-collaborative-filtering.md`](../Recommender-Systems/01-fundamentals-and-collaborative-filtering.md).
