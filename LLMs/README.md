# LLMs — Large Language Models

**Status: new track, no repo grounding yet.** Builds directly on [`../NLP/06-transformers-for-nlp.md`](../NLP/06-transformers-for-nlp.md) — read that first if you haven't. This folder covers the progression from a plain transformer to a modern, deployable LLM: pretraining, fine-tuning, alignment, efficient adaptation, inference, prompting, evaluation, and deployment.

## What's here

| File | Covers |
|---|---|
| [`01-tokenization-and-embeddings.md`](./01-tokenization-and-embeddings.md) | Subword tokenization (BPE), vocabularies, token IDs, embeddings, why they're needed at LLM scale |
| [`02-transformer-architecture.md`](./02-transformer-architecture.md) | The full decoder-only transformer block, layer norm, feed-forward sublayers, residual connections, at LLM scale |
| [`03-gpt-bert-and-model-families.md`](./03-gpt-bert-and-model-families.md) | Decoder-only vs. encoder-only vs. encoder-decoder, model scaling, context windows |
| [`04-pretraining-finetuning-and-alignment.md`](./04-pretraining-finetuning-and-alignment.md) | Next-token prediction pretraining, fine-tuning, instruction tuning, RLHF, DPO, LoRA, QLoRA, quantization |
| [`05-inference-and-sampling.md`](./05-inference-and-sampling.md) | Context windows, temperature, top-k, top-p, how generation actually happens token by token |
| [`06-prompting-and-tool-use.md`](./06-prompting-and-tool-use.md) | Prompt engineering, structured outputs, function calling/tool use |
| [`07-evaluation-safety-and-limitations.md`](./07-evaluation-safety-and-limitations.md) | LLM evaluation methodology, hallucinations, safety, known limitations |
| [`08-running-and-deploying-llms.md`](./08-running-and-deploying-llms.md) | Open-source LLMs, Hugging Face, running local models, Ollama, model deployment, LLM APIs |

## How LLMs connect to everything else

```mermaid
flowchart LR
    DL["../Deep Learning/"] --> NLP["../NLP/ (tokenization, embeddings, transformers)"]
    NLP --> LLM["LLMs (this folder)"]
    LLM --> EMB["Embeddings<br/>(01 here, reused in RAG/03)"]
    EMB --> RAG["../RAG/"]
    LLM --> AGENT["../AI-Agents/"]
    RAG --> AGENT
```

An LLM is, architecturally, the decoder-only transformer from [`../NLP/06-transformers-for-nlp.md`](../NLP/06-transformers-for-nlp.md), scaled up to billions of parameters and trained on vastly more text. Nothing architecturally new happens at "LLM scale" that NLP/06 didn't already introduce — what's new in this folder is the *training pipeline* (pretrain → fine-tune → align) and the *operational* concerns (sampling, prompting, evaluation, deployment) that only become critical once a model is big enough to actually converse, follow instructions, and be deployed as a product.

## Prerequisites

[`../NLP/06-transformers-for-nlp.md`](../NLP/06-transformers-for-nlp.md) in full.

## Practice

[`../Exercises/llms.md`](../Exercises/llms.md).
