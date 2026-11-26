# NLP Exercise Solutions

Corresponds to [`../nlp.md`](../nlp.md).

## Beginner

**1.**
```python
text = "Don't stop believing!"
print(text.split())   # ["Don't", "stop", "believing!"] — punctuation stuck to words

import spacy
nlp = spacy.load("en_core_web_sm")
print([t.text for t in nlp(text)])   # ["Do", "n't", "stop", "believing", "!"] — contraction split, punctuation separated
```

**2.** For a 3-doc corpus where a word appears in 1 of 3 docs with count 2 in that doc: $\text{tf}=2$, $\text{idf}=\log(3/1)=\log 3 \approx 1.0986$, $\text{tfidf} \approx 2.197$ (exact scaling depends on the library's normalization — compare the *ranking*, not the exact raw number, against `TfidfVectorizer`'s output).

**3.** Example: "running" → stem "run" (fine), "university" → stem "univers" (non-word!) vs. lemma "university" (unchanged, correctly — it's not inflected) — this is the exact PorterStemmer failure case from [`../../NLP/01-fundamentals-and-preprocessing.md`](../../NLP/01-fundamentals-and-preprocessing.md).

## Intermediate

**4.**
```python
from sklearn.metrics import precision_score, recall_score
preds = model.predict(X_test)
print(precision_score(y_test, preds, pos_label="spam"), recall_score(y_test, preds, pos_label="spam"))
```
If spam is rare, a model predicting "not spam" always can still score high accuracy with recall ≈ 0 on spam — exactly [`../../Machine-Learning/03-model-evaluation-and-tuning.md`](../../Machine-Learning/03-model-evaluation-and-tuning.md)'s warning.

**5.**
```python
from gensim.models import Word2Vec
cbow = Word2Vec(sentences, sg=0, vector_size=50, min_count=1)
skipgram = Word2Vec(sentences, sg=1, vector_size=50, min_count=1)
print(cbow.wv.most_similar("cat"), skipgram.wv.most_similar("cat"))
```

**6.** Score each sentence by summing its words' TF-IDF weights, pick the top-N sentences, output them in their ORIGINAL order (not sorted by score) to preserve readability.

## Advanced

**7.** Fine-tune with `transformers.Trainer` on the identical train/test split used for your TF-IDF baseline — report both test accuracies side by side; expect the transformer to generally win on complex/nuanced text, but not always by a huge margin on simple classification tasks.

**8.**
```python
import numpy as np
Q, K, V = ...  # (4, d) toy matrices
scores = Q @ K.T / np.sqrt(K.shape[-1])
weights = np.exp(scores) / np.exp(scores).sum(axis=-1, keepdims=True)
output = weights @ V
assert np.allclose(weights.sum(axis=-1), 1.0)
```

**9.** Run `nlp(open("../../YOLO/README.md").read())`, print `doc.ents`, and manually grade each: expect some correct (named tools, numbers) and some wrong/missed (Arabic text, domain-specific terms like "no_helmet" classes) — spaCy's default English model wasn't trained on this exact domain or language mix.
