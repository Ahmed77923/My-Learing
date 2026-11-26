# NLP Libraries in Practice: NLTK, spaCy, scikit-learn, Gensim, Hugging Face

## Introduction

Every concept in this folder has a corresponding library that implements it production-quality, so you rarely hand-roll tokenizers or attention mechanisms yourself. This file is a practical map: which library for which job.

## Prerequisites

[`01-fundamentals-and-preprocessing.md`](./01-fundamentals-and-preprocessing.md) through [`06-transformers-for-nlp.md`](./06-transformers-for-nlp.md) — this file is reference, not new concepts.

## Core Concepts

### NLTK — the teaching/classical-NLP toolkit

```python
import nltk
from nltk.tokenize import word_tokenize
from nltk.stem import PorterStemmer
from nltk.corpus import stopwords

nltk.download('punkt'); nltk.download('stopwords')

tokens = word_tokenize("Don't stop believing!")
stemmer = PorterStemmer()
stemmed = [stemmer.stem(t) for t in tokens]
stop_words = set(stopwords.words('english'))
```

NLTK is broad and good for learning the fundamentals ([`01-fundamentals-and-preprocessing.md`](./01-fundamentals-and-preprocessing.md)'s tokenization and stemming) and for classic corpora/resources, but it's generally slower and less production-oriented than spaCy for building real pipelines.

### spaCy — the production preprocessing toolkit

```python
import spacy

nlp = spacy.load("en_core_web_sm")
doc = nlp("Ahmed trained a ResNet18 model in Kigali in 2026.")

for token in doc:
    print(token.text, token.lemma_, token.pos_)   # lemmatization + POS in one pass

for ent in doc.ents:
    print(ent.text, ent.label_)   # NER (05-advanced-nlp-tasks.md) out of the box
```

spaCy runs tokenization, POS tagging, lemmatization, and NER in a single optimized pipeline pass (`nlp(text)` does all of it at once) — this is the standard choice when you need fast, production-grade preprocessing rather than NLTK's more academic, piece-by-piece API.

### scikit-learn — representation + classical ML

Already covered concretely in [`02-text-representation.md`](./02-text-representation.md) (`TfidfVectorizer`, `CountVectorizer`) and [`03-traditional-ml-for-nlp.md`](./03-traditional-ml-for-nlp.md) (`MultinomialNB`, `LogisticRegression`, `Pipeline`). The same library your [`../Machine-Learning/`](../Machine-Learning/README.md) track and your own [`../Sourse/DataCampTask.py`](../Sourse/DataCampTask.py) already use — text classification is just another sklearn pipeline, once text is vectorized.

### Gensim — topic modeling and word embeddings at scale

```python
from gensim.models import Word2Vec

sentences = [["the", "cat", "sat", "on", "the", "mat"], ["the", "dog", "sat", "on", "the", "rug"]]
model = Word2Vec(sentences, vector_size=100, window=5, min_count=1, sg=1)   # sg=1 -> skip-gram
model.wv.most_similar("cat")
```

Gensim is the standard library for training your own Word2Vec/FastText embeddings on a custom corpus ([`02-text-representation.md`](./02-text-representation.md)) and for topic modeling (LDA, [`05-advanced-nlp-tasks.md`](./05-advanced-nlp-tasks.md)) at a scale NLTK isn't optimized for.

### Hugging Face — modern transformers

```python
from transformers import AutoTokenizer, AutoModelForSequenceClassification
import torch

tokenizer = AutoTokenizer.from_pretrained("distilbert-base-uncased-finetuned-sst-2-english")
model = AutoModelForSequenceClassification.from_pretrained("distilbert-base-uncased-finetuned-sst-2-english")

inputs = tokenizer("This repository turned out great.", return_tensors="pt")
with torch.no_grad():
    logits = model(**inputs).logits
prediction = torch.softmax(logits, dim=-1)
```

`AutoTokenizer`/`AutoModelFor*` pick the right tokenizer and model class automatically from the model's name on the Hugging Face Hub. This is the library underlying [`06-transformers-for-nlp.md`](./06-transformers-for-nlp.md) and the entire [`../LLMs/`](../LLMs/README.md) track — worth getting comfortable with `tokenizer(...)` → `model(...)` → interpret `logits` as the basic pattern, since it repeats everywhere from here on.

## Technical Details — picking the right tool for the job

```text
Need fast, production preprocessing (tokenize/lemmatize/NER)?    → spaCy
Need classic/teaching-oriented NLP, specific corpora?              → NLTK
Need TF-IDF/BoW + classic ML (03)?                                 → scikit-learn
Need to train your OWN word embeddings on a custom corpus,
  or do topic modeling (02, 05)?                                   → Gensim
Need a pretrained transformer, fine-tuning, or an LLM (06, LLMs/)? → Hugging Face transformers
```

## Common Misconceptions

- **"These libraries are interchangeable — pick whichever you know."** They have genuinely different strengths (spaCy's speed and pipeline design vs. NLTK's breadth of academic resources vs. Hugging Face's model hub) — the table above is a real decision guide, not a style preference.
- **"Using Hugging Face means you don't need to understand tokenization or attention."** Understanding [`01`](./01-fundamentals-and-preprocessing.md) and [`06`](./06-transformers-for-nlp.md) is what lets you debug why a `tokenizer` call truncated your input unexpectedly, or why a fine-tuned model behaves oddly on text very different from its training distribution — the library abstracts the mechanics, not the need to understand them.

## Summary

Each library maps to a specific layer of the NLP stack built up across this folder: spaCy/NLTK for preprocessing, scikit-learn for classic ML on vectorized text, Gensim for custom embeddings and topic modeling, Hugging Face for modern transformers.

## Next

[`../LLMs/README.md`](../LLMs/README.md) — the next track, built on exactly the transformer foundation this folder introduced.

## Practice

[`../Exercises/nlp.md`](../Exercises/nlp.md) — libraries section. Full curriculum: [`../Projects/06-nlp-project-curriculum.md`](../Projects/06-nlp-project-curriculum.md).
