# Diffusion Models, Step by Step

## Introduction

[`01-generative-models-landscape.md`](./01-generative-models-landscape.md) introduced diffusion models at a conceptual level. This file walks through the actual forward (noising) and reverse (denoising) processes that make them work.

## Prerequisites

[`01-generative-models-landscape.md`](./01-generative-models-landscape.md), [`../Computer-Vision/01-image-fundamentals-and-cnns.md`](../Computer-Vision/01-image-fundamentals-and-cnns.md).

## Core Concepts

### The forward process — gradually destroying an image

Take a real training image $x_0$, and over $T$ steps (commonly 1,000), add a small amount of Gaussian noise at each step:

$$
x_t = \sqrt{1-\beta_t}\, x_{t-1} + \sqrt{\beta_t}\, \epsilon_t, \qquad \epsilon_t \sim \mathcal{N}(0, I)
$$

where $\beta_t$ is a small, scheduled amount of noise added at step $t$. After enough steps, $x_T$ is indistinguishable from pure random noise — the image's original content has been completely destroyed. **This forward process is fixed and requires no learning at all** — it's simply applying a known mathematical noising formula; only the *reverse* process is learned.

### The reverse process — learning to undo the noise, one step at a time

Train a neural network (typically a U-Net — a CNN architecture that processes and reconstructs images at multiple resolutions) to predict, given a noisy image $x_t$ and the step number $t$, either the noise $\epsilon_t$ that was added, or directly the slightly-less-noisy $x_{t-1}$:

$$
\hat\epsilon_\theta(x_t, t) \approx \epsilon_t
$$

The training objective is simply the mean squared error ([`../Deep Learning/01-neural-network-foundations.md`](../Deep%20Learning/01-neural-network-foundations.md)) between the model's predicted noise and the actual noise that was added — a remarkably simple, stable loss to optimize, which is exactly the training-stability advantage over GANs noted in [`01-generative-models-landscape.md`](./01-generative-models-landscape.md).

### Generating a new image, once trained

```text
1. Start from pure random noise x_T ~ N(0, I)  — literally random pixel values.
2. For t = T down to 1:
       predict the noise at this step: ε̂ = model(x_t, t)
       subtract an appropriate fraction of ε̂ from x_t to get a SLIGHTLY less noisy x_{t-1}
3. After all T steps, x_0 is a generated image — never a real training example, but a
   plausible-looking sample from the same distribution the training data came from.
```

**Why this iterative process produces diversity, directly connecting back to [`01`](./01-generative-models-landscape.md)'s comparison:** the starting point $x_T$ is genuinely random noise every time — different random starting noise, reversed through the same learned denoising process, produces a genuinely different final image, with no adversarial Generator-vs-Discriminator dynamic that could collapse toward a narrow subset of outputs the way GAN mode collapse can.

### Conditioning — text-to-image generation

Plain diffusion generates *some* plausible image from the training distribution, with no control over *what* it generates. **Conditional** diffusion models (the mechanism behind text-to-image systems) inject additional information — commonly a text prompt's embedding ([`../LLMs/01-tokenization-and-embeddings.md`](../LLMs/01-tokenization-and-embeddings.md), via a text encoder like CLIP) — into the denoising network at every step, so the *direction* of denoising is steered toward images consistent with that text, rather than toward an arbitrary plausible image.

```text
"a photo of a motorcycle in Kigali at sunset"
      │
      ▼  (text encoder — same embedding concept as ../LLMs/01, applied to CLIP specifically)
text embedding
      │
      ▼  (injected into the denoising U-Net at every reverse step)
denoising process, now steered toward images matching that description
```

This is a direct, concrete application of embeddings as a *shared representation space* bridging two different modalities (text and images) — the same core idea flagged in [`../RAG/06-advanced-rag-and-deployment.md`](../RAG/06-advanced-rag-and-deployment.md)'s multimodal RAG section, just used here to steer generation instead of to retrieve.

### Latent diffusion — the practical optimization that makes this fast enough to use

Running the full iterative denoising process directly on full-resolution pixel images (e.g. 1024×1024×3 values) at every one of hundreds of steps is expensive. **Latent diffusion** instead compresses the image into a much smaller latent representation first (using an encoder similar in spirit to a VAE's, from [`01-generative-models-landscape.md`](./01-generative-models-landscape.md)), runs the entire iterative diffusion process in that smaller latent space, and only decodes back to full pixel resolution once, at the very end — this is the specific technique that made text-to-image diffusion models fast enough for practical, interactive use rather than requiring minutes per image.

## Common Misconceptions

- **"More denoising steps always produce a better image."** Past a point, additional steps yield diminishing visual improvement while directly increasing generation time — most modern systems use optimized sampling schedules (fewer, carefully-chosen steps) rather than the full original 1,000-step schedule.
- **"The forward (noising) process is learned, like the reverse process is."** It's fixed and mathematically defined upfront — there's nothing to train for it; all the learning happens in the reverse (denoising) direction.
- **"Text-to-image conditioning works by literally inserting the text into the image."** It works by injecting a text *embedding* into the denoising network's internal computation at every step — a continuous, numerical steering signal, not a literal overlay of text onto pixels.

## Summary

Diffusion models fix a simple, mathematically-defined forward noising process and learn only the reverse denoising process, trained with a stable noise-prediction loss; generation reverses that noising from pure random noise over many steps; conditioning on a text embedding steers that reverse process toward prompt-consistent images; latent diffusion makes the whole process fast enough for practical use by running it in a compressed representation space.

## Next

[`03-generative-ai-for-text-audio-and-code.md`](./03-generative-ai-for-text-audio-and-code.md).

## Practice

[`../Exercises/generative-ai.md`](../Exercises/generative-ai.md).
