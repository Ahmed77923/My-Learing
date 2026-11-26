# NLP — Natural Language Processing

See [`README.md`](./README.md) for the full overview.

## Theory

- [`01-fundamentals-and-preprocessing.md`](./01-fundamentals-and-preprocessing.md)
- [`02-text-representation.md`](./02-text-representation.md)
- [`03-traditional-ml-for-nlp.md`](./03-traditional-ml-for-nlp.md)
- [`04-deep-learning-for-nlp.md`](./04-deep-learning-for-nlp.md)
- [`05-advanced-nlp-tasks.md`](./05-advanced-nlp-tasks.md)
- [`06-transformers-for-nlp.md`](./06-transformers-for-nlp.md)
- [`07-libraries-nltk-spacy-sklearn-gensim-hf.md`](./07-libraries-nltk-spacy-sklearn-gensim-hf.md)

## Practical Implementation

- [`text_preprocessing.ipynb`](./text_preprocessing.ipynb) — cleaning, tokenization, stopword
  removal, stemming vs. lemmatization (NLTK).
- [`text_representation.ipynb`](./text_representation.ipynb) — Bag of Words, n-grams, and a
  from-scratch TF-IDF verified against `scikit-learn`.
- [`word_embeddings.ipynb`](./word_embeddings.ipynb) — skip-gram Word2Vec implemented from scratch
  with NumPy (see note below on why not `gensim`), with a PCA visualization of the learned space.
- [`text_classification_and_sentiment.ipynb`](./text_classification_and_sentiment.ipynb) — Naive
  Bayes, Logistic Regression, Linear SVM on sentiment and spam-detection tasks.
- [`sequence_models_and_attention.ipynb`](./sequence_models_and_attention.ipynb) — a character-level
  RNN trained in PyTorch, plus self-attention implemented from scratch with NumPy.
- [`ner_and_similarity.ipynb`](./ner_and_similarity.ipynb) — POS tagging, rule-based NER, Jaccard
  vs. cosine (TF-IDF) similarity, and a small LDA topic model.
- [`projects/text_classification.ipynb`](./projects/text_classification.ipynb) — a full tunable
  `scikit-learn` `Pipeline` (TF-IDF + Logistic Regression) with `GridSearchCV` and feature
  inspection.

**Library note:** `gensim` fails to build on this machine (no prebuilt wheel for this Python
version, and the interpreter headers needed to compile it aren't installed) and `spaCy`'s model
download was skipped to stay lightweight — both are substituted with from-scratch NumPy
implementations or NLTK equivalents, which is called out inline in the relevant notebooks.

## Exercises

[`../Exercises/nlp.md`](../Exercises/nlp.md) /
[`../Exercises/solutions/nlp-solutions.md`](../Exercises/solutions/nlp-solutions.md). Each notebook
also has its own in-notebook `Exercises`/`Challenge` sections.
