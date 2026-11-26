# LLMs

Large Language Models: how text becomes tokens, how attention lets a model use context, how models are
pretrained/fine-tuned/aligned, and how they're sampled from and deployed. This folder has no API key configured,
so every practical notebook below builds the relevant mechanism **from scratch** in PyTorch/NumPy instead of
calling a hosted model — which, per the task's own guidance, is the better way to actually understand it.

## Theory

- [`01-tokenization-and-embeddings.md`](./01-tokenization-and-embeddings.md)
- [`02-transformer-architecture.md`](./02-transformer-architecture.md)
- [`03-gpt-bert-and-model-families.md`](./03-gpt-bert-and-model-families.md)
- [`04-pretraining-finetuning-and-alignment.md`](./04-pretraining-finetuning-and-alignment.md)
- [`05-inference-and-sampling.md`](./05-inference-and-sampling.md)
- [`06-prompting-and-tool-use.md`](./06-prompting-and-tool-use.md)
- [`07-evaluation-safety-and-limitations.md`](./07-evaluation-safety-and-limitations.md)
- [`08-running-and-deploying-llms.md`](./08-running-and-deploying-llms.md)

## Practical Implementation

- [Tokenization From Scratch](./tokenization_from_scratch.ipynb) — whitespace, character, and a trained BPE tokenizer; OOV handling.
- [Embeddings and Self-Attention](./embeddings_and_attention.ipynb) — `nn.Embedding`, scaled dot-product attention from scratch, multi-head attention.
- [Transformer Block From Scratch](./transformer_block_from_scratch.ipynb) — causal self-attention + residuals + LayerNorm + FFN, stacked into a trained tiny GPT.
- [Sampling Strategies](./sampling_strategies.ipynb) — greedy, temperature, top-k, top-p decoding, from scratch, compared.
- [Prompting Patterns](./prompting_patterns.ipynb) — zero-shot/few-shot/chain-of-thought with a mock responder, and exactly where a real API key would plug in.
- [Project: Mini-GPT](./projects/mini_gpt_project.ipynb) — end-to-end: train a small transformer on a toy corpus, generate with every sampling strategy, discuss scale limitations.

## Exercises

- [`../Exercises/llms.md`](../Exercises/llms.md)
- [`../Exercises/solutions/llms-solutions.md`](../Exercises/solutions/llms-solutions.md)
