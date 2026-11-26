# NLP Exercises

Solutions: [`solutions/nlp-solutions.md`](./solutions/nlp-solutions.md). The full project curriculum is [`../Projects/06-nlp-project-curriculum.md`](../Projects/06-nlp-project-curriculum.md) — these exercises are smaller, faster checks of individual concepts.

## Beginner

1. Tokenize a sentence with contractions and punctuation using naive `.split()`, then using spaCy — list every difference between the two outputs.
2. By hand, compute the TF-IDF score for one word in a 3-document toy corpus, then verify your hand calculation against `TfidfVectorizer`'s output.
3. Stem and lemmatize the same list of 10 words, and identify any case where stemming produced a non-word that lemmatization avoided.

## Intermediate

4. Train a `MultinomialNB` spam classifier on a small labeled dataset, then compute precision/recall specifically for the spam class — explain why accuracy alone would be misleading here.
5. Implement CBOW vs. skip-gram conceptually by training two Word2Vec models (via Gensim, `sg=0` and `sg=1`) on the same small corpus, and compare their nearest-neighbor results for a common word.
6. Implement `nms` and `calculate_iou` (yes, reused from Computer Vision) is NOT this exercise — instead: implement a simple extractive summarizer (score sentences by summed TF-IDF weight, pick top-N) and run it on one of this repository's own long `.md` files.

## Advanced

7. Fine-tune a small transformer (DistilBERT) on a text classification task and compare it directly against a TF-IDF + Logistic Regression baseline on the IDENTICAL train/test split — report both accuracies.
8. Implement self-attention's $QK^T$ computation from scratch in NumPy for a tiny toy sequence (4 tokens, small embedding dimension), and verify the attention weights sum to 1 per row after softmax.
9. Run spaCy's NER on one of this repository's own README files (e.g. `../YOLO/README.md`) and manually grade its precision — how many extracted entities are actually correct?
