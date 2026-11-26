# Linear Algebra

## Introduction

Linear algebra is the mathematics of vectors, matrices, and the linear transformations between them — it is the language every neural network layer, every embedding, and every PCA/SVD-based technique is written in. Your own [`../Deep Learning/Mathematics/README.md`](../Deep%20Learning/Mathematics/README.md) (sections 9–21) already covers scalars through norms in DL-specific terms; this file adds rank, determinants, eigen-decomposition, and a worked PCA example.

## Prerequisites

High-school algebra.

## Core Concepts

### Rank

The **rank** of a matrix is the number of linearly independent rows (equivalently, columns) it has — informally, how much genuinely distinct information the matrix contains, versus rows that are just combinations of other rows.

```text
A = [[1, 2], [2, 4]]   → rank 1 (row 2 is exactly 2 × row 1 — no new information)
B = [[1, 2], [3, 1]]   → rank 2 (full rank for a 2×2 matrix — rows are independent)
```

**Why it matters practically:** a feature matrix with highly correlated columns has a rank close to (but less than) its column count — this is exactly the condition that makes linear regression coefficients unstable (**multicollinearity**), since the matrix is close to **singular** (not invertible).

### Determinants

The determinant of a square matrix is a single number summarizing certain geometric properties — for a 2×2 matrix $\begin{bmatrix}a&b\\c&d\end{bmatrix}$, $\det = ad - bc$. A determinant of exactly 0 means the matrix is **singular** (not invertible, rank less than full) — geometrically, it means the transformation the matrix represents collapses space into a lower dimension (e.g. squashes a 2D plane down onto a line), losing information that can never be recovered by any inverse transformation.

### Eigenvalues and eigenvectors

$$
Av = \lambda v
$$

An eigenvector $v$ of matrix $A$ is a direction that $A$ only *stretches or shrinks* (by factor $\lambda$, the eigenvalue), without rotating it to a different direction entirely. Your own [`../Deep Learning/Mathematics/README.md` section 64](../Deep%20Learning/Mathematics/README.md) introduces this; the concrete payoff is PCA, next.

### Singular Value Decomposition (SVD)

Any matrix $A$ (not just square ones) can be decomposed as:

$$
A = U \Sigma V^T
$$

where $U$ and $V$ are orthogonal matrices and $\Sigma$ is diagonal, containing the **singular values** — a generalization of eigenvalues to non-square matrices. SVD underlies dimensionality reduction, recommender systems' matrix factorization ([`../Recommender-Systems/01-fundamentals-and-collaborative-filtering.md`](../Recommender-Systems/01-fundamentals-and-collaborative-filtering.md)), and PCA itself (computing PCA via SVD is the standard, numerically stable approach, rather than directly eigendecomposing a covariance matrix).

### PCA, worked through concretely

Principal Component Analysis finds the directions (principal components) along which data varies the most, and lets you project high-dimensional data onto just the top few of those directions with minimal information loss.

```python
import numpy as np

X = np.array([[2.5, 2.4], [0.5, 0.7], [2.2, 2.9], [1.9, 2.2], [3.1, 3.0]])
X_centered = X - X.mean(axis=0)                 # PCA requires zero-centered data
cov_matrix = np.cov(X_centered, rowvar=False)   # covariance matrix (../Deep Learning/Mathematics/README.md section 49)
eigenvalues, eigenvectors = np.linalg.eigh(cov_matrix)

# Sort by eigenvalue descending — largest eigenvalue = direction of most variance
order = np.argsort(eigenvalues)[::-1]
principal_components = eigenvectors[:, order]

X_projected = X_centered @ principal_components[:, :1]   # project onto the TOP 1 component
```

**Why eigenvectors of the covariance matrix specifically:** the covariance matrix captures how every pair of features varies together; its eigenvectors are, by construction, the directions along which that joint variance is maximized (the largest eigenvalue) and successively smaller along each subsequent orthogonal direction — which is exactly the definition of "the directions capturing the most variance" that PCA is defined to find.

## Technical Details — connecting this to transformers directly

[`../NLP/06-transformers-for-nlp.md`](../NLP/06-transformers-for-nlp.md)'s self-attention computes $QK^T$ — a matrix multiplication whose result's rank and structure directly determine how much distinct "attention pattern" information the layer can express. Every weight matrix in every linear layer across this entire repository ($W_Q, W_K, W_V$ in attention; `nn.Linear`'s weight in [`../Deep Learning/03-pytorch-fundamentals.md`](../Deep%20Learning/03-pytorch-fundamentals.md)) is literally just a linear algebra object being learned by gradient descent — this isn't a metaphorical connection, it's the exact mathematical object.

## Common Misconceptions

- **"A matrix with a non-zero determinant is automatically well-conditioned (numerically stable to invert)."** A determinant can be nonzero but very close to zero, making the matrix technically invertible but numerically unstable to actually invert in floating-point arithmetic — rank and determinant tell you about exact invertibility, not numerical stability under rounding error.
- **"PCA finds the features that matter most for a specific prediction task."** PCA finds directions of maximum *variance* in the data, which is an unsupervised, task-agnostic criterion — it has no notion of a prediction target at all, unlike feature selection methods such as L1 regularization ([`../Machine-Learning/02-classic-algorithms.md`](../Machine-Learning/02-classic-algorithms.md)).

## Summary

Rank and determinants characterize whether a matrix preserves or collapses information; eigenvectors/eigenvalues identify directions a matrix only scales, not rotates; SVD generalizes this to any matrix shape and underlies PCA, computed by finding the covariance matrix's top eigenvectors.

## Next

[`02-calculus-and-optimization.md`](./02-calculus-and-optimization.md).

## Practice

[`../Exercises/mathematics-statistics.md`](../Exercises/mathematics-statistics.md).
