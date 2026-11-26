# LLM Exercise Solutions

Corresponds to [`../llms.md`](../llms.md).

## Beginner

**1.**
```python
from transformers import AutoTokenizer
gpt2_tok = AutoTokenizer.from_pretrained("gpt2")
bert_tok = AutoTokenizer.from_pretrained("bert-base-uncased")
text = "Tokenization splits text differently."
print(gpt2_tok.tokenize(text), bert_tok.tokenize(text))
```
Expect different token counts and split points — BERT's WordPiece and GPT-2's byte-level BPE make different merge decisions.

**2.** At temperature 0, all three generations should be IDENTICAL (deterministic). At temperature 1.0, expect visibly different continuations each time — this directly demonstrates [`../../LLMs/05-inference-and-sampling.md`](../../LLMs/05-inference-and-sampling.md)'s temperature effect.

**3.** Use a `response_format`/schema parameter if your API supports it, or a strict system prompt otherwise; always wrap the result in `try: json.loads(response) except json.JSONDecodeError:` — if using prompting alone (no hard schema enforcement), expect occasional failures, which is itself the lesson.

## Intermediate

**4.**
```python
import numpy as np
probs = np.array([0.4, 0.3, 0.15, 0.08, 0.04, 0.03])
k = 3
top_k_mask = np.argsort(probs)[::-1][:k]

cumulative = np.cumsum(np.sort(probs)[::-1])
p = 0.9
top_p_count = np.searchsorted(cumulative, p) + 1
```

**5.** Define a `calculate` tool in your API's function-calling schema; prompt "What is 847 * 392?" — a well-implemented setup calls `calculate("847*392")` rather than guessing; if your model answers directly without calling the tool, try making the tool's description more explicit ("ALWAYS use this for arithmetic").

**6.** Ask about a fact your model is unlikely to have memorized precisely (e.g. a specific detail from one of this repository's own files) with no context, then again with that file's actual text provided as context — the no-context answer is the one to check carefully for hallucination.

## Advanced

**7.**
```python
import torch, torch.nn.functional as F

def self_attention(x, Wq, Wk, Wv):
    Q, K, V = x @ Wq, x @ Wk, x @ Wv
    scores = Q @ K.transpose(-2, -1) / (K.shape[-1] ** 0.5)
    weights = F.softmax(scores, dim=-1)
    return weights @ V
```
Output shape should match `(seq_len, d_model)` — the same shape as the input.

**8.** Run identical prompts through both; compare wall-clock latency (local is often slower on modest hardware unless well-optimized/quantized) and output quality (a larger hosted model will often, but not always, win).

**9.** Implement `run_agent` from [`../../AI-Agents/01-agent-fundamentals-and-architectures.md`](../../AI-Agents/01-agent-fundamentals-and-architectures.md) with `max_steps=3` and a task genuinely needing 5+ steps — confirm it returns the "Stopped: reached max_steps" message rather than looping forever, demonstrating the safeguard works.
