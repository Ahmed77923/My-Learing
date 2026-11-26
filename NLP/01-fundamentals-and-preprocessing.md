# NLP Fundamentals and Text Preprocessing

## Introduction

### What NLP is

Natural Language Processing is the field concerned with getting computers to work with human language — text and speech — for tasks like classification, translation, question answering, and generation. It sits at the intersection of linguistics (the structure of language) and machine learning (learning patterns from data).

### Why it exists, and where it's used

Human language doesn't come pre-structured like a spreadsheet — the same idea can be phrased a thousand ways, meaning depends on context, and the rules have exceptions to the exceptions. NLP exists to bridge that gap. Applications: spam filters, search engines, translation services, voice assistants, and — at the far end of the spectrum this repository is building toward — the language modeling underneath every LLM in [`../LLMs/`](../LLMs/README.md).

## Prerequisites

None to start this file; [`../Machine-Learning/README.md`](../Machine-Learning/README.md) helps for later sections.

## Core Concepts

### The NLP pipeline

```text
Raw text → Cleaning → Tokenization → Normalization → Feature extraction → Model → Task output
```

Every NLP system, from a 2005 spam filter to a 2026 LLM, is some version of this pipeline — what differs across systems is how sophisticated each stage is (hand-written rules vs. a learned sub-model) and whether stages are separate steps or folded into one learned model.

### Why natural language is hard: ambiguity and structure

```text
Lexical ambiguity:    "I saw her duck" — duck the bird, or duck the verb?
Syntactic ambiguity:  "I saw the man with a telescope" — who has the telescope?
Semantic ambiguity:   "The chicken is ready to eat" — ready to BE eaten, or ready to eat something?
Context dependence:   "It's cold in here" can be a statement or a request to close a window
```

This is why NLP is not "just" string processing — the same characters can carry different meanings depending on context a purely syntactic system cannot resolve. This is also precisely the gap that motivated moving from rule-based NLP to statistical and then deep-learning-based NLP: rules don't scale to this much ambiguity, but patterns learned from enough real examples can approximate it.

### Text cleaning

Raw text from the real world contains noise that isn't signal for most tasks: HTML tags, extra whitespace, encoding artifacts, URLs. Cleaning removes or normalizes these before any further processing:

```python
import re

def clean_text(text: str) -> str:
    text = re.sub(r"<[^>]+>", " ", text)       # strip HTML tags
    text = re.sub(r"http\S+|www\.\S+", " ", text)  # strip URLs
    text = re.sub(r"\s+", " ", text).strip()   # collapse whitespace
    return text
```

### Tokenization

Tokenization splits text into units (**tokens**) — usually words or sub-words — that downstream steps operate on.

```python
text = "Don't stop believin'!"
naive_tokens = text.split()          # ["Don't", "stop", "believin'!"]
```

Naive whitespace splitting is a reasonable first step but has real problems: punctuation sticks to words (`"believin'!"`), contractions aren't split meaningfully (`"Don't"` is really `"Do"` + `"n't"`), and it does nothing sensible for languages without whitespace between words (Chinese, Japanese). Real tokenizers (spaCy's, or the subword tokenizers covered in [`../LLMs/01-tokenization-and-embeddings.md`](../LLMs/01-tokenization-and-embeddings.md)) handle these cases with learned or rule-based logic specific to the target language.

### Sentence segmentation

Splitting a document into sentences sounds trivial (split on `.`) until you hit: `"Dr. Smith went to Washington D.C. yesterday."` — three periods, one sentence boundary that actually matters. Real sentence segmenters use statistical or rule-based disambiguation (is this period an abbreviation marker or a sentence end?) rather than naive splitting.

### Normalization

```text
Lowercasing:        "Apple" and "apple" → treated as the same token (loses the company/fruit distinction!)
Stopword removal:   remove extremely common, low-information words ("the", "is", "and")
Punctuation/noise:  decide whether punctuation, emoji, and numbers carry task-relevant signal or are noise
```

**Why lowercasing is a trade-off, not a free win:** for topic classification, "Apple" vs. "apple" rarely matters — lowercase everything. For named entity recognition ([`05-advanced-nlp-tasks.md`](./05-advanced-nlp-tasks.md)), capitalization is often a *signal* that a word is a proper noun — lowercasing there can actively hurt. There is no universally correct preprocessing pipeline; it depends on the downstream task.

### Stemming vs. Lemmatization

```text
Stemming:      crude, rule-based suffix stripping. "running" → "run", but also "university" → "univers"
               Fast, but can produce non-words and conflate unrelated words.

Lemmatization: dictionary/morphology-aware reduction to a valid base form (the "lemma").
               "running" → "run", "better" → "good" (true lemmatization understands irregular forms)
               Slower (often needs a part-of-speech tag, see 05-advanced-nlp-tasks.md), more linguistically correct.
```

```python
# Stemming (Porter stemmer, via NLTK — see 07-libraries...)
from nltk.stem import PorterStemmer
PorterStemmer().stem("university")   # 'univers'  <- a real word turned into a non-word

# Lemmatization (spaCy)
import spacy
nlp = spacy.load("en_core_web_sm")
doc = nlp("better")
print(doc[0].lemma_)   # 'good'
```

**Common misconception:** stemming and lemmatization are not interchangeable "fast vs. slow versions of the same thing" — stemming can genuinely corrupt a word's meaning-bearing form, which matters for tasks like search (stemming "university" to "univers" is usually harmless for matching, but lemmatization errors are rarer and more predictable).

### Handling noisy, emoji, and multilingual text

Social media and user-generated text break the "clean sentence" assumption further: slang, repeated letters for emphasis ("sooooo good"), emoji carrying sentiment a plain tokenizer would discard, and code-switching between languages mid-sentence. Practical handling: emoji can be mapped to text descriptions (`:) → "smiling face"`) rather than discarded if sentiment matters; multilingual text typically needs language detection as an explicit first pipeline step, since most downstream tools (stemmers, taggers) are language-specific.

## Common Misconceptions

- **"More preprocessing is always better."** Over-aggressive cleaning can destroy task-relevant signal (stripping all punctuation loses "it's good" vs. "it's good?" distinctions that matter for sentiment).
- **"Tokenization is a solved, trivial problem."** It's language- and task-dependent, and modern subword tokenization (covered in [`../LLMs/01`](../LLMs/01-tokenization-and-embeddings.md)) exists specifically because word-level tokenization has real, non-trivial failure modes (unknown words, huge vocabularies).
- **"Stemming and lemmatization give the same practical result most of the time."** They can diverge meaningfully, and lemmatization errors are typically far less damaging than stemming's.

## Summary

The NLP pipeline turns raw, ambiguous, noisy text into clean, tokenized, normalized units a model can consume — every choice at this stage (lowercase or not, stem or lemmatize, how to handle emoji) is a task-dependent trade-off, not a universal default.

## Next

[`02-text-representation.md`](./02-text-representation.md) — turning these tokens into numbers a model can actually compute with.

## Practice

[`../Exercises/nlp.md`](../Exercises/nlp.md) — beginner section. Project: [Project 1 in the NLP curriculum](../Projects/06-nlp-project-curriculum.md).
