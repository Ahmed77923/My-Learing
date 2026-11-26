# Project 6: NLP Project Curriculum (8 Progressive Projects)

Each project builds on the last. Work through them in order. None have existing code in this repository — these are new builds, using [`../NLP/README.md`](../NLP/README.md) as your reference.

---

## 6.1 Text Preprocessing Pipeline

**Problem statement:** build a reusable, configurable text-cleaning pipeline (lowercase, strip HTML/URLs, tokenize, remove stopwords, lemmatize) that every later project in this curriculum reuses.
**Architecture:** a single function/class taking raw text and a config dict (which steps to apply), returning cleaned tokens.
**Tools:** spaCy or NLTK ([`../NLP/07-libraries-nltk-spacy-sklearn-gensim-hf.md`](../NLP/07-libraries-nltk-spacy-sklearn-gensim-hf.md)).
**Implementation steps:** read [`../NLP/01-fundamentals-and-preprocessing.md`](../NLP/01-fundamentals-and-preprocessing.md) → implement each step as an independent, testable function → compose them → test on a deliberately messy sample (HTML, emoji, mixed case).
**Testing:** verify each step in isolation (does lemmatization alone work correctly on known inputs) before testing the composed pipeline.
**Common errors:** over-aggressive cleaning destroying sentiment-bearing punctuation (see that file's misconceptions section).
**Improvements:** add a language-detection step before language-specific stages.
**What I learned:** *fill in after completing.*

---

## 6.2 Spam Detection System

**Problem statement:** classify SMS/email messages as spam or not, using a public labeled dataset (e.g. the classic SMS Spam Collection).
**Architecture:** 6.1's pipeline → TF-IDF ([`../NLP/02-text-representation.md`](../NLP/02-text-representation.md)) → Naive Bayes or Logistic Regression ([`../NLP/03-traditional-ml-for-nlp.md`](../NLP/03-traditional-ml-for-nlp.md)).
**Tools:** scikit-learn.
**Implementation steps:** load data → apply 6.1 → `TfidfVectorizer` → `Pipeline` with `MultinomialNB` → evaluate.
**Testing:** check precision/recall specifically on the spam class, not just overall accuracy — class imbalance is near-universal here ([`../Machine-Learning/03-model-evaluation-and-tuning.md`](../Machine-Learning/03-model-evaluation-and-tuning.md)).
**Common errors:** fitting the vectorizer on train+test combined (leakage) instead of train only.
**Improvements:** compare Naive Bayes against Logistic Regression and SVM on the same data.
**What I learned:** *fill in after completing.*

---

## 6.3 Sentiment Analysis

**Problem statement:** classify product/movie reviews as positive or negative.
**Architecture:** same shape as 6.2, different dataset and label semantics.
**Tools:** scikit-learn; optionally Hugging Face's pretrained sentiment pipeline for comparison.
**Implementation steps:** build the classical pipeline first → then compare against `transformers.pipeline("sentiment-analysis")` ([`../NLP/07-libraries-nltk-spacy-sklearn-gensim-hf.md`](../NLP/07-libraries-nltk-spacy-sklearn-gensim-hf.md)) on the same test set.
**Testing:** inspect misclassified examples by hand — sarcasm and negation ("not bad at all") are the classic failure cases worth specifically checking for.
**Common errors:** assuming a pretrained transformer will always beat your classical baseline — verify, don't assume.
**Improvements:** add handling for negation explicitly (a simple rule: flip sentiment words within N tokens of "not").
**What I learned:** *fill in after completing.*

---

## 6.4 News Classification

**Problem statement:** classify news articles into topic categories (e.g. the 20 Newsgroups dataset).
**Architecture:** same pipeline shape, now multi-class instead of binary.
**Tools:** scikit-learn (`LogisticRegression(multi_class=...)`, directly reusing [`../Machine-Learning/02-classic-algorithms.md`](../Machine-Learning/02-classic-algorithms.md)'s OVR vs. softmax comparison).
**Implementation steps:** build pipeline → compare OVR vs. multinomial logistic regression → inspect the confusion matrix for which categories get confused with which.
**Testing:** per-class precision/recall (one aggregate accuracy hides which categories are weak).
**Common errors:** using accuracy alone on an imbalanced multi-class dataset.
**Improvements:** try N-grams (bigrams/trigrams, [`../NLP/02-text-representation.md`](../NLP/02-text-representation.md)) and measure the effect.
**What I learned:** *fill in after completing.*

---

## 6.5 TF-IDF-Based Text Similarity

**Problem statement:** given a query document, find the most similar documents in a collection — a from-scratch semantic search precursor.
**Architecture:** TF-IDF vectorize the whole collection → cosine similarity between the query vector and every document vector → rank.
**Tools:** scikit-learn (`TfidfVectorizer`, `cosine_similarity`).
**Implementation steps:** read [`../NLP/05-advanced-nlp-tasks.md`](../NLP/05-advanced-nlp-tasks.md)'s text similarity section → implement → test on documents you already know the "right" similar pairs for.
**Testing:** construct a small test set with KNOWN similar/dissimilar pairs, check the ranking matches intuition.
**Common errors:** forgetting to normalize vectors before a raw dot product (see [`../RAG/02-embeddings-and-vector-databases.md`](../RAG/02-embeddings-and-vector-databases.md)'s cosine-vs-dot-product note — this applies to TF-IDF vectors too).
**Improvements:** compare against embedding-based similarity ([`../LLMs/01-tokenization-and-embeddings.md`](../LLMs/01-tokenization-and-embeddings.md)) on the same query set — this comparison is also exactly [Project 1 of the RAG curriculum](./07-rag-project-curriculum.md)'s starting point.
**What I learned:** *fill in after completing.*

---

## 6.6 Named Entity Recognition

**Problem statement:** extract people, organizations, and locations from text.
**Architecture:** spaCy's pretrained NER pipeline, or fine-tune a small model on a labeled NER dataset (CoNLL-2003).
**Tools:** spaCy, or Hugging Face `transformers` for fine-tuning.
**Implementation steps:** read [`../NLP/05-advanced-nlp-tasks.md`](../NLP/05-advanced-nlp-tasks.md)'s NER section → start with spaCy's pretrained model on your own text (try it on `../YOLO/README.md`'s content) → evaluate against a labeled dataset if you fine-tune.
**Testing:** entity-level precision/recall (not token-level) — a partially-correct entity span should count as a specific, deliberate scoring decision, not an accident.
**Common errors:** evaluating token-by-token instead of entity-span-by-span, which overstates performance on partial matches.
**Improvements:** try it on domain-specific text (this repository's own `.md` files) and see where a general-purpose NER model breaks down on technical vocabulary.
**What I learned:** *fill in after completing.*

---

## 6.7 Text Summarization

**Problem statement:** build both an extractive and an abstractive summarizer, and compare them on the same documents.
**Architecture:** extractive = sentence scoring (TF-IDF importance) + top-N selection; abstractive = a pretrained seq2seq model (e.g. a T5/BART variant via Hugging Face).
**Tools:** scikit-learn for extractive; Hugging Face `transformers` for abstractive.
**Implementation steps:** read [`../NLP/05-advanced-nlp-tasks.md`](../NLP/05-advanced-nlp-tasks.md)'s summarization section → implement extractive first (simpler, fully in your control) → then run the same documents through a pretrained abstractive model → compare.
**Testing:** read both summaries yourself and judge coherence and faithfulness to the source — this is a case (like [`../LLMs/07-evaluation-safety-and-limitations.md`](../LLMs/07-evaluation-safety-and-limitations.md) discusses) where automated reference-based metrics (ROUGE) can diverge from actual human judgment of quality.
**Common errors:** trusting an abstractive summary's claims without checking them against the source — exactly the faithfulness concern from [`../RAG/05-evaluation.md`](../RAG/05-evaluation.md), here applied to summarization instead of RAG.
**Improvements:** summarize one of this repository's own long files (e.g. [`../Deep Learning/Mathematics/README.md`](../Deep%20Learning/Mathematics/README.md)) and judge the result against your own understanding of it.
**What I learned:** *fill in after completing.*

---

## 6.8 Transformer-Based Text Classification

**Problem statement:** fine-tune a pretrained transformer (e.g. DistilBERT) on one of this curriculum's earlier classification tasks (6.2, 6.3, or 6.4) and directly compare it against your classical baseline.
**Architecture:** pretrained encoder + a classification head, fine-tuned end to end ([`../LLMs/04-pretraining-finetuning-and-alignment.md`](../LLMs/04-pretraining-finetuning-and-alignment.md)'s fine-tuning, applied to an encoder-only model per [`../NLP/06-transformers-for-nlp.md`](../NLP/06-transformers-for-nlp.md)).
**Tools:** Hugging Face `transformers` + `datasets`.
**Implementation steps:** read [`../NLP/06-transformers-for-nlp.md`](../NLP/06-transformers-for-nlp.md) and [`../LLMs/04-pretraining-finetuning-and-alignment.md`](../LLMs/04-pretraining-finetuning-and-alignment.md) → tokenize your dataset with the model's own tokenizer → fine-tune using `Trainer` or a manual PyTorch loop (reusing [`../Deep Learning/03-pytorch-fundamentals.md`](../Deep%20Learning/03-pytorch-fundamentals.md)'s training loop pattern) → evaluate with the SAME metric and test split as your classical baseline from 6.2/6.3/6.4, for a fair comparison.
**Testing:** confirm you're comparing against the IDENTICAL test set as your classical baseline — a different split would make the comparison meaningless.
**Common errors:** using a different train/test split than the classical baseline, invalidating the comparison; forgetting to freeze vs. fine-tune the backbone deliberately (same feature-extraction-vs-fine-tuning spectrum as [`../Computer-Vision/03-architectures-resnet18.md`](../Computer-Vision/03-architectures-resnet18.md), just for text).
**Improvements:** try LoRA ([`../LLMs/04-pretraining-finetuning-and-alignment.md`](../LLMs/04-pretraining-finetuning-and-alignment.md)) instead of full fine-tuning and compare training time and final accuracy.
**What I learned:** *fill in after completing — specifically: did the transformer actually beat your TF-IDF + Logistic Regression baseline, and was the improvement worth the added training time and complexity?*
