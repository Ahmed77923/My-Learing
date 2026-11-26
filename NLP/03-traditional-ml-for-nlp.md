# Traditional Machine Learning for NLP

## Introduction

Before reaching for a neural network, a huge fraction of real-world text classification (spam filters, sentiment analysis, topic tagging) is solved perfectly well by the classic algorithms from [`../Machine-Learning/02-classic-algorithms.md`](../Machine-Learning/02-classic-algorithms.md) applied to the sparse representations from [`02-text-representation.md`](./02-text-representation.md). This file is the bridge between those two.

## Prerequisites

[`02-text-representation.md`](./02-text-representation.md), [`../Machine-Learning/README.md`](../Machine-Learning/README.md).

## Core Concepts

### The standard pipeline

```text
Raw text → Preprocessing (01) → TF-IDF vectorization (02) → Classic classifier → Prediction
```

```python
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

pipeline = Pipeline([
    ("tfidf", TfidfVectorizer(max_features=10000, stop_words="english")),
    ("clf", LogisticRegression(max_iter=1000)),
])
pipeline.fit(train_texts, train_labels)
predictions = pipeline.predict(test_texts)
```

Wrapping vectorizer + classifier in an sklearn `Pipeline` isn't just convenience — it guarantees the *same* fitted vectorizer (same vocabulary, same IDF weights) is applied consistently at both train and prediction time, which matters: fitting a *new* `TfidfVectorizer` on test data would compute different IDF weights from a different document set, silently corrupting the comparison.

### Naive Bayes — why it's a strong, fast baseline for text

Naive Bayes applies Bayes' theorem (see [`../Mathematics-Statistics/03-probability.md`](../Mathematics-Statistics/03-probability.md)) with a deliberately simplifying ("naive") assumption: every word's presence is conditionally independent of every other word, given the class.

$$
P(\text{class} \mid \text{words}) \propto P(\text{class}) \prod_{i} P(w_i \mid \text{class})
$$

This independence assumption is **literally false** for real language (word choices are obviously correlated) — but Naive Bayes works surprisingly well for text classification anyway, because for a *classification decision* (which class scores highest), getting the relative ranking right matters more than getting each individual probability exactly calibrated, and the independence assumption's errors tend to bias all classes somewhat consistently rather than scrambling the ranking.

```python
from sklearn.naive_bayes import MultinomialNB

clf = MultinomialNB()
clf.fit(X_train_tfidf, y_train)
```

`MultinomialNB` specifically models word *counts* (or TF-IDF weights) per class — it's the standard choice for text, as opposed to `GaussianNB` (continuous features) used elsewhere in tabular ML.

### Logistic Regression and SVMs, applied to text

Both work exactly as described in [`../Machine-Learning/02-classic-algorithms.md`](../Machine-Learning/02-classic-algorithms.md) — the only difference from a tabular ML problem is that the feature vector is now a TF-IDF (or BoW) vector instead of, say, patient measurements. Logistic regression's learned coefficients are directly interpretable here too: a large positive coefficient on the TF-IDF dimension for "free" or "winner" in a spam classifier tells you exactly which words are driving spam predictions, which is one reason these models remain popular for text even though deep learning exists — interpretability is often a real product requirement, not just a nice-to-have.

**Why SVMs historically did well on text specifically:** text feature vectors (one dimension per vocabulary word) are extremely **high-dimensional** (tens of thousands of dimensions) but individual documents are **sparse** (most words don't appear in most documents) — this is exactly the regime where SVMs' margin-maximization ([`../Machine-Learning/02-classic-algorithms.md`](../Machine-Learning/02-classic-algorithms.md)) tends to generalize well, which is why SVMs were a dominant text classification method before deep learning became practical for NLP.

### Spam detection as a worked example

```text
1. Collect labeled data: (email_text, is_spam) pairs
2. Preprocess: lowercase, strip HTML, tokenize (01-fundamentals-and-preprocessing.md)
3. Vectorize: TF-IDF over the cleaned text (02-text-representation.md)
4. Train: MultinomialNB or LogisticRegression
5. Evaluate: precision/recall/F1 — and specifically ask which error type matters more
```

**Why recall vs. precision is a real product decision here, not just a metric to report:** a false positive (a real email marked as spam) can mean a user misses something important; a false negative (spam reaching the inbox) is merely annoying. Most spam filters are deliberately tuned to favor precision on the "spam" class — i.e., be very confident before flagging something as spam — which is a direct, practical application of [`../Machine-Learning/03-model-evaluation-and-tuning.md`](../Machine-Learning/03-model-evaluation-and-tuning.md)'s precision/recall trade-off discussion.

### Evaluation, specific to text classification

Everything from [`../Machine-Learning/03-model-evaluation-and-tuning.md`](../Machine-Learning/03-model-evaluation-and-tuning.md) applies unchanged: confusion matrix, precision/recall/F1, cross-validation. The one NLP-specific wrinkle: **class imbalance is the norm, not the exception**, in text classification (spam is a minority of email; a specific news topic is a minority of articles) — which is exactly why accuracy alone is dangerous here, as covered in that file.

## Common Misconceptions

- **"Naive Bayes's independence assumption being false means it can't work well."** It routinely performs competitively on text classification despite the assumption being technically false — a useful early lesson that a model's assumptions don't need to be *true* to be *useful*.
- **"You need deep learning to get good text classification results."** For many practical problems (spam, simple sentiment, topic tagging on moderate-sized datasets), TF-IDF + Logistic Regression or Naive Bayes is fast, interpretable, and close to state-of-the-art — reach for [`04-deep-learning-for-nlp.md`](./04-deep-learning-for-nlp.md) when you have more data and more complex context-dependence to capture.
- **"Fitting the vectorizer separately on train and test data is fine as long as the vocabulary is similar."** It silently breaks the correspondence between feature index and word, and changes IDF weights — always fit once, on training data only, then `.transform()` (never re-`.fit()`) the test data.

## Summary

TF-IDF (or BoW) + Naive Bayes/Logistic Regression/SVM is a fast, interpretable, surprisingly strong baseline for text classification, and the right first thing to try before reaching for a neural network.

## Next

[`04-deep-learning-for-nlp.md`](./04-deep-learning-for-nlp.md) — when word order and long-range context actually matter more than this bag-of-words-style approach can capture.

## Practice

[`../Exercises/nlp.md`](../Exercises/nlp.md). Projects: [Project 2 — spam detection](../Projects/06-nlp-project-curriculum.md), [Project 3 — sentiment analysis](../Projects/06-nlp-project-curriculum.md), [Project 4 — news classification](../Projects/06-nlp-project-curriculum.md).
