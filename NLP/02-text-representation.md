# Text Representation

## Introduction

Models compute with numbers, not words. This file covers the progression of techniques for turning tokens into numeric vectors — each generation fixing a specific limitation of the one before it, which is the most useful way to actually remember why each technique exists.

## Prerequisites

[`01-fundamentals-and-preprocessing.md`](./01-fundamentals-and-preprocessing.md).

## Core Concepts

### Bag of Words (BoW)

Represent a document as a vector counting how often each vocabulary word appears, ignoring order entirely:

```text
Vocabulary: [cat, dog, loves, hates]
"the cat loves the dog" → [1, 1, 1, 0]
"the dog hates the cat" → [1, 1, 0, 1]
```

```python
from sklearn.feature_extraction.text import CountVectorizer

vectorizer = CountVectorizer()
X = vectorizer.fit_transform(["the cat loves the dog", "the dog hates the cat"])
```

**The core limitation, by construction:** "the cat loves the dog" and "the dog loves the cat" produce the *identical* BoW vector — word order, and therefore a huge amount of meaning, is thrown away entirely.

### N-grams

Capture some local order by counting contiguous sequences of N tokens instead of single tokens:

```text
Bigrams (N=2) of "the cat sat": ["the cat", "cat sat"]
```

```python
CountVectorizer(ngram_range=(1, 2))   # unigrams AND bigrams
```

N-grams partially address BoW's order-blindness (bigrams distinguish "not good" from "good"), at the cost of a rapidly growing vocabulary size — the number of possible bigrams is roughly the square of the number of possible unigrams, and most of them never occur (**sparsity**, discussed below).

### TF-IDF

Plain word counts overweight common-but-uninformative words ("the," "is") just because they're frequent. **TF-IDF (Term Frequency–Inverse Document Frequency)** downweights words that appear in *many* documents (hence less informative for distinguishing between them) and upweights words that are frequent in a specific document but rare across the corpus:

$$
\text{tfidf}(t, d) = \text{tf}(t, d) \times \log\left(\frac{N}{\text{df}(t)}\right)
$$

where $\text{tf}(t,d)$ is how often term $t$ appears in document $d$, $N$ is the total number of documents, and $\text{df}(t)$ is how many documents contain $t$ at all. A word in every single document gets $\log(N/N) = \log(1) = 0$ — correctly treated as carrying zero discriminative information, no matter how often it appears.

```python
from sklearn.feature_extraction.text import TfidfVectorizer

vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(documents)
```

This is the backbone of [Project 5 in the NLP curriculum](../Projects/06-nlp-project-curriculum.md) (TF-IDF-based text similarity) and remains a genuinely strong, fast baseline for search and document similarity even today.

### Sparse vs. dense representations, and why the switch to embeddings happened

BoW, N-grams, and TF-IDF all produce **sparse** vectors — length equal to vocabulary size (often tens of thousands), almost all zeros. Two real problems: the vectors get enormous for large vocabularies, and — more fundamentally — there is no notion of similarity between related words. `"good"` and `"great"` are two completely unrelated dimensions in a BoW vector, as different as `"good"` and `"aardvark"`; the representation has no way to express that two words mean similar things.

**Dense embeddings** (below) fix exactly this: every word gets a short, dense vector (commonly 100–300 numbers, all potentially nonzero) such that words with similar meaning end up with similar vectors — geometrically close in the embedding space.

### Word2Vec — CBOW and Skip-gram

Word2Vec learns dense word vectors from the (self-supervised) hypothesis that **"a word is defined by the company it keeps"** (the distributional hypothesis) — words that appear in similar contexts tend to have similar meanings, so train a model to predict context from a word (or vice versa), and the *byproduct* of that training — the learned weight vectors — are useful word embeddings.

```text
CBOW (Continuous Bag of Words): predict the CENTER word from its surrounding CONTEXT words
    context: ["the", "___", "sat", "on"]  → predict: "cat"

Skip-gram: predict the surrounding CONTEXT words from the CENTER word
    center: "cat" → predict: "the", "sat", "on" (each as a separate prediction target)
```

```text
CBOW:      faster to train, works better with more frequent words (averages context, smooths noise)
Skip-gram: slower, but works better with smaller datasets and rarer words
           (treats each context word as an independent training example, more signal per rare word)
```

Neither architecture is deep in the modern sense (a shallow neural network is enough) — the real insight was the *training objective* (self-supervised prediction from raw text, no manual labels needed), which is the same core idea that later scales up into language model pretraining in [`../LLMs/04-pretraining-finetuning-and-alignment.md`](../LLMs/04-pretraining-finetuning-and-alignment.md).

**The famous emergent property:** Word2Vec embeddings exhibit linear structure — $\vec{king} - \vec{man} + \vec{woman} \approx \vec{queen}$. This isn't hand-engineered; it falls out of the training objective because the model is implicitly forced to encode relational/analogical structure to predict context well across millions of examples.

### GloVe

GloVe (Global Vectors) takes a different route to a similar result: instead of predicting context word-by-word like Word2Vec, it directly factorizes a **global word co-occurrence matrix** (how often each pair of words appears near each other across the whole corpus) to produce embeddings that capture global statistical structure, not just local context windows. In practice, GloVe and Word2Vec embeddings behave similarly for most downstream tasks; the difference is more about training methodology than practical embedding quality.

### FastText

FastText extends Word2Vec by representing each word as a bag of **character n-grams** in addition to the whole word — `"apple"` contributes sub-word pieces like `"app"`, `"ppl"`, `"ple"`. This directly fixes Word2Vec's biggest weakness: an **out-of-vocabulary (OOV)** word (never seen during training) has no Word2Vec embedding at all, but FastText can still construct a reasonable embedding for it from its character n-grams, and it also naturally captures morphological relationships (e.g., "run," "running," "runner" share sub-word pieces).

### Static embeddings' shared limitation: no context-sensitivity

Word2Vec, GloVe, and FastText all give each word **one fixed vector**, regardless of context — "bank" has the same embedding in "river bank" and "bank account." This is precisely the limitation that **contextual embeddings** (produced by transformers, covered in [`06-transformers-for-nlp.md`](./06-transformers-for-nlp.md) and [`../LLMs/01-tokenization-and-embeddings.md`](../LLMs/01-tokenization-and-embeddings.md)) solve — a transformer produces a *different* vector for "bank" depending on its surrounding sentence.

## Common Misconceptions

- **"TF-IDF and embeddings do the same job, just with different math."** They capture fundamentally different things — TF-IDF is a reweighted frequency signal with no notion of semantic similarity between different words; embeddings explicitly encode similarity via geometric proximity.
- **"Word2Vec is a deep learning model."** Architecturally it's shallow — a single hidden layer. What made it influential was the self-supervised training objective, not model depth.
- **"GloVe is strictly better than Word2Vec (or vice versa)."** They're comparable in practice; pick based on available pretrained vectors and your corpus size, not a universal ranking.

## Summary

```text
BoW/N-grams/TF-IDF  → sparse, frequency-based, no semantic similarity between different words
Word2Vec/GloVe       → dense, static (one vector per word), captures semantic similarity
FastText             → dense, static, additionally handles rare/unseen words via sub-words
Contextual (06)      → dense, context-DEPENDENT — the actual foundation of modern NLP and LLMs
```

## Next

[`03-traditional-ml-for-nlp.md`](./03-traditional-ml-for-nlp.md) — using sparse representations with classic ML models before deep learning enters the picture.

## Practice

[`../Exercises/nlp.md`](../Exercises/nlp.md). Project: [Project 5 — TF-IDF text similarity](../Projects/06-nlp-project-curriculum.md).
