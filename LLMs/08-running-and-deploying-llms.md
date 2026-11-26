# Running and Deploying LLMs

## Introduction

This file is the practical "how do I actually use one of these" conclusion to the LLMs track: open-source models, Hugging Face, running locally with Ollama, and the API-based alternative — plus what changes when you move from experimenting to deploying.

## Prerequisites

[`04-pretraining-finetuning-and-alignment.md`](./04-pretraining-finetuning-and-alignment.md) (quantization), [`07-evaluation-safety-and-limitations.md`](./07-evaluation-safety-and-limitations.md).

## Core Concepts

### Open-source LLMs and Hugging Face

```python
from transformers import AutoTokenizer, AutoModelForCausalLM
import torch

model_name = "gpt2"   # a small, genuinely open model, easy to run on modest hardware
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(model_name)

inputs = tokenizer("The purpose of a learning roadmap is", return_tensors="pt")
output = model.generate(**inputs, max_new_tokens=30, temperature=0.7, do_sample=True)
print(tokenizer.decode(output[0], skip_special_tokens=True))
```

This mirrors [`../NLP/07-libraries-nltk-spacy-sklearn-gensim-hf.md`](../NLP/07-libraries-nltk-spacy-sklearn-gensim-hf.md)'s Hugging Face pattern exactly, just with `AutoModelForCausalLM` (decoder-only, generative — see [`03-gpt-bert-and-model-families.md`](./03-gpt-bert-and-model-families.md)) instead of a classification head. `model.generate(...)` implements the autoregressive sampling loop from [`05-inference-and-sampling.md`](./05-inference-and-sampling.md) for you — `temperature`, `top_k`, `top_p`, and `max_new_tokens` map directly onto the concepts in that file.

The Hugging Face Hub hosts thousands of open-weight models (LLaMA-family, Mistral, Qwen, and many fine-tuned/specialized variants) — "open-source LLM" in practice usually means "open-weight," since the *training data and code* aren't always released even when the weights are; this distinction affects how reproducible and how legally clear-cut using and fine-tuning a given model actually is.

### Running local models with Ollama

```bash
ollama pull llama3
ollama run llama3 "Explain residual connections in one sentence."
```

Ollama packages a quantized model ([`04-pretraining-finetuning-and-alignment.md`](./04-pretraining-finetuning-and-alignment.md)'s quantization, applied by default) behind a simple CLI and a local HTTP API, specifically to make running an LLM on ordinary consumer hardware (a laptop GPU, or even CPU-only for smaller models) straightforward without manually managing model files, tokenizers, and generation code yourself.

```python
import requests

response = requests.post("http://localhost:11434/api/generate", json={
    "model": "llama3",
    "prompt": "Summarize the difference between RAG and fine-tuning in two sentences.",
    "stream": False,
})
print(response.json()["response"])
```

Because Ollama exposes a local HTTP API, any code that can call an LLM API (including the prompting/function-calling patterns from [`06-prompting-and-tool-use.md`](./06-prompting-and-tool-use.md), and the RAG pipeline in [`../RAG/README.md`](../RAG/README.md)) can point at a local Ollama server instead of a cloud provider — useful for privacy, cost control, and offline development.

### LLM APIs — the alternative path

Cloud providers (Anthropic, OpenAI, and others) expose hosted models behind an API — you send a request (prompt, parameters from [`05-inference-and-sampling.md`](./05-inference-and-sampling.md)), get a response, pay per token. No local hardware requirements, access to the largest, most capable models (which are often not available as downloadable open weights at all), but ongoing per-use cost, a dependency on the provider's availability, and your data leaving your own infrastructure (a real consideration for sensitive use cases).

```text
Local (Ollama / self-hosted Hugging Face model):
  + No per-token cost once running, full data privacy, works offline
  - Limited by your own hardware, smaller models than the largest hosted options
  - You own the operational burden (updates, scaling, uptime)

Hosted API:
  + Access to the most capable available models, no infrastructure to manage, scales easily
  - Ongoing cost tied to usage, data leaves your infrastructure, dependent on provider uptime/API changes
```

### Model deployment, as a software engineering problem

Once you've picked local or hosted, wrapping it behind your own API (exactly the [`../FastAPI/04-serving-ml-models.md`](../FastAPI/04-serving-ml-models.md) pattern, just calling an LLM instead of a CNN) is standard:

```python
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class ChatRequest(BaseModel):
    message: str

@app.post("/chat")
async def chat(request: ChatRequest):
    response = call_llm(request.message)   # either a local Ollama call or a hosted API call
    return {"response": response}
```

The same concerns from [`../MLOps/03-model-deployment-and-monitoring.md`](../MLOps/03-model-deployment-and-monitoring.md) apply directly: log every request/response pair for later quality review, monitor latency and error rates, and have a rollback path if you switch models/prompts and quality regresses.

## Common Misconceptions

- **"Running a model locally is always cheaper than an API."** Only past a certain usage volume, once you amortize hardware cost, electricity, and your own time managing it — for low/occasional usage, a hosted API is frequently cheaper in practice.
- **"Open-weight means fully open — training data, license, everything."** "Open-weight" specifically means the trained parameters are downloadable; licensing terms (commercial use restrictions, etc.) and training data transparency vary widely and need to be checked per model.
- **"Ollama and the Hugging Face `transformers` library do the same thing."** `transformers` is a general-purpose library for working with model internals, fine-tuning, and research; Ollama is an operational tool optimized specifically for easy local running of already-quantized chat models — reach for `transformers` when you need fine-grained control or are fine-tuning, Ollama when you just want a model running quickly.

## Summary

Hugging Face `transformers` gives full programmatic control over open models (loading, fine-tuning, custom generation); Ollama trades some of that control for operational simplicity running quantized models locally; hosted APIs trade local control and data residency for access to the most capable models with no infrastructure burden. Deployment, once you've picked an approach, is an ordinary API-serving problem covered by [`../FastAPI/`](../FastAPI/README.md) and [`../MLOps/`](../MLOps/README.md).

## Practice

[`../Exercises/llms.md`](../Exercises/llms.md) — run the same prompt through a local Ollama model and a hosted API, and compare.

## Next

[`../RAG/README.md`](../RAG/README.md) — connecting a deployed LLM to your own documents and data, so it can answer questions beyond its training data and knowledge cutoff.
