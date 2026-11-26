# Generative AI for Text, Audio, and Code

## Introduction

[`01`](./01-generative-models-landscape.md) and [`02`](./02-diffusion-models-and-image-generation.md) focused on images. This file rounds out the landscape: text generation (already covered thoroughly in [`../LLMs/README.md`](../LLMs/README.md), summarized here for completeness), audio generation, and code generation — with an emphasis on how each modality reuses the same underlying architectural ideas (transformers, diffusion) rather than needing entirely new theory.

## Prerequisites

[`01-generative-models-landscape.md`](./01-generative-models-landscape.md), [`../LLMs/README.md`](../LLMs/README.md).

## Core Concepts

### Text generation — already covered, here for the connective tissue

Every concept in [`../LLMs/README.md`](../LLMs/README.md) *is* generative AI: autoregressive next-token prediction ([`../LLMs/05-inference-and-sampling.md`](../LLMs/05-inference-and-sampling.md)) is the text-generation analog of diffusion's iterative denoising — both generate output through a repeated, multi-step process (one token at a time vs. one denoising step at a time), rather than in a single forward pass.

```text
Text (LLM):        generate ONE TOKEN at a time, autoregressively, each conditioned on all
                   previous tokens (../LLMs/05-inference-and-sampling.md)
Image (diffusion):  generate by iteratively denoising an ENTIRE image at once, over many steps
                   (02-diffusion-models-and-image-generation.md)
```

### Audio generation

Audio can be generated with either family of technique, depending on representation:

```text
Autoregressive (LLM-style), on discretized audio tokens:  audio is first converted into a
    sequence of discrete tokens (via a learned audio tokenizer, conceptually similar to
    ../LLMs/01-tokenization-and-embeddings.md's text tokenization, just for sound instead of
    language), then generated autoregressively, exactly like text — one audio token at a time.

Diffusion, on a spectrogram or raw waveform representation:  treat audio similarly to an
    "image" (a spectrogram IS literally a 2D image-like representation of sound over time and
    frequency) and apply the same iterative denoising process from 02-diffusion-models-and-
    image-generation.md directly to it.
```

**Why both approaches are legitimate, not competing "right answers":** this is the same underlying lesson as [`01-generative-models-landscape.md`](./01-generative-models-landscape.md)'s VAE/GAN/diffusion comparison — different generative mechanisms have genuinely different trade-offs (autoregressive tends to capture long-range temporal structure well; diffusion tends to produce high local audio quality), and real systems choose based on which trade-off matters more for a given application (music generation vs. speech synthesis have different priorities).

### Code generation

Code generation is, mechanically, **exactly** the text-generation pipeline from [`../LLMs/README.md`](../LLMs/README.md) — a decoder-only transformer, pretrained on a code-heavy corpus, generating one token at a time. What differs is almost entirely about training data and evaluation, not architecture:

```text
Training data:  heavily weighted toward source code repositories, often with code-specific
                tokenization choices (handling indentation, operators, and identifiers
                differently from natural-language text tends to improve results)
Evaluation:      functional correctness (does the generated code actually RUN and pass tests)
                is checkable far more objectively than most natural-language generation tasks —
                this is a genuinely easier evaluation case than the open-ended generation
                problem described in ../LLMs/07-evaluation-safety-and-limitations.md, since you
                can often just execute the code against test cases rather than needing
                human/LLM judgment for correctness
```

**A direct, concrete connection to this repository's own CI/CD track:** a code-generation model's output could, in principle, be validated the same way [`../MLOps/01-ci-cd-for-ml.md`](../MLOps/01-ci-cd-for-ml.md)'s pipeline validates human-written code — run it through the same `pytest` suite, the same CI checks. "Can this generated code pass the existing test suite" is a rigorous, directly reusable evaluation criterion, not a new concept invented specifically for generative code models.

## Technical Details — the real unifying insight across this whole folder

Despite covering images, audio, text, and code — four superficially very different outputs — there are really only two underlying generative mechanisms at play across all of them: **autoregressive, token-by-token generation** (transformers, as in [`../LLMs/`](../LLMs/README.md)) and **iterative denoising** (diffusion, as in [`02`](./02-diffusion-models-and-image-generation.md)). Modality-specific work is mostly about *tokenization/representation* (how do you turn this modality into tokens, or into a noise-able representation) and *training data*, not about inventing a fundamentally new generative principle per modality.

## Common Misconceptions

- **"Audio and image generation need completely separate theory from text generation."** The underlying generative mechanisms (autoregressive or diffusion) are shared — what differs is mostly the representation/tokenization step specific to that modality.
- **"Code generation needs a fundamentally different model architecture than natural language generation."** It's the same decoder-only transformer architecture ([`../LLMs/02-transformer-architecture.md`](../LLMs/02-transformer-architecture.md)) — the meaningful differences are in training data composition and evaluation methodology, not model architecture.
- **"Generative AI for code can be trusted to produce correct code without verification, since it 'generates code.'** Generated code should be run against tests exactly like human-written code — generation doesn't imply correctness any more than it does for generated text ([`../LLMs/07-evaluation-safety-and-limitations.md`](../LLMs/07-evaluation-safety-and-limitations.md)'s hallucination risk applies to generated code too, e.g. calling a function or API that doesn't actually exist).

## Summary

Text, audio, and code generation are mostly variations on two shared underlying mechanisms — autoregressive token-by-token generation and iterative diffusion-style denoising — with modality-specific work concentrated in representation/tokenization and training data, not in inventing new generative principles from scratch for each modality.

## Practice

[`../Exercises/generative-ai.md`](../Exercises/generative-ai.md).
