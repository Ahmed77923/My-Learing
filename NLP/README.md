# NLP — Natural Language Processing

Practical notebooks + full index: [`docs.md`](./docs.md).

**Status: new track, no repo grounding yet.** Nothing in your repository processes text today — this folder is written as a complete, standalone technical textbook on NLP, and connects forward to [`../LLMs/`](../LLMs/README.md) and [`../RAG/`](../RAG/README.md), and backward to [`../Deep Learning/`](../Deep%20Learning/README.md) and [`../Machine-Learning/`](../Machine-Learning/README.md).

## What's here

| File | Covers |
|---|---|
| [`01-fundamentals-and-preprocessing.md`](./01-fundamentals-and-preprocessing.md) | What NLP is, the NLP pipeline, linguistic challenges, text cleaning, tokenization, normalization, stemming/lemmatization, noisy/multilingual text |
| [`02-text-representation.md`](./02-text-representation.md) | Bag of Words, N-grams, TF-IDF, Word2Vec (CBOW/Skip-gram), GloVe, FastText, sparse vs. dense representations |
| [`03-traditional-ml-for-nlp.md`](./03-traditional-ml-for-nlp.md) | Text classification, Naive Bayes, Logistic Regression, SVMs for text, evaluation |
| [`04-deep-learning-for-nlp.md`](./04-deep-learning-for-nlp.md) | Sequence modeling, RNN, LSTM, GRU, vanishing gradients, the attention mechanism |
| [`05-advanced-nlp-tasks.md`](./05-advanced-nlp-tasks.md) | NER, POS tagging, summarization, machine translation, question answering, topic modeling, information extraction, text similarity |
| [`06-transformers-for-nlp.md`](./06-transformers-for-nlp.md) | Transformer architecture, self-attention, positional encoding, encoder/decoder, BERT, GPT, Hugging Face |
| [`07-libraries-nltk-spacy-sklearn-gensim-hf.md`](./07-libraries-nltk-spacy-sklearn-gensim-hf.md) | Practical use of NLTK, spaCy, scikit-learn, Gensim, Hugging Face |

## Why NLP sits where it does in the big picture

```mermaid
flowchart LR
    DL["Deep Learning"] --> NLP["NLP (this folder)"]
    ML["Machine Learning"] --> NLP
    NLP --> TR["Transformers<br/>(NLP/06, deepened in LLMs/02)"]
    TR --> LLM["LLMs"]
    LLM --> EMB["Embeddings"]
    EMB --> RAG["RAG"]
```

NLP is "how do you turn language into something a model can learn from, and what tasks can you build once you can." LLMs are what happens when the transformer architecture NLP introduces gets scaled up dramatically and pretrained on massive text. You cannot skip to LLMs and actually understand *why* tokenization, embeddings, or self-attention work the way they do — those ideas are introduced here, at a smaller, more inspectable scale, first.

## Prerequisites

[`../Machine-Learning/README.md`](../Machine-Learning/README.md) (for `03`), [`../Deep Learning/README.md`](../Deep%20Learning/README.md) (for `04` and `06`).

## Practice

[`../Exercises/nlp.md`](../Exercises/nlp.md). Projects: [`../Projects/06-nlp-project-curriculum.md`](../Projects/06-nlp-project-curriculum.md) (8 progressive projects).
