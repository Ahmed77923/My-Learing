# The Generative Models Landscape: VAEs, GANs, Diffusion

## Introduction

A **generative model** learns the underlying distribution of a dataset well enough to produce *new*, plausible samples from it — as opposed to a **discriminative model** ([`../Machine-Learning/README.md`](../Machine-Learning/README.md)'s classifiers), which only learns to distinguish between existing classes. This file compares the three major approaches to image generation, each solving the "learn to generate" problem with a genuinely different mechanism.

## Prerequisites

[`../Deep Learning/01-neural-network-foundations.md`](../Deep%20Learning/01-neural-network-foundations.md), [`../Mathematics-Statistics/03-probability.md`](../Mathematics-Statistics/03-probability.md).

## Core Concepts

### Variational Autoencoders (VAEs)

An autoencoder learns to compress an input into a small **latent vector** (the encoder) and reconstruct the original from it (the decoder). A **Variational** Autoencoder adds a probabilistic twist: instead of encoding an input to one exact latent point, it encodes to a *distribution* (typically Gaussian — mean and variance) over the latent space, and is trained to make that latent space smooth and well-structured.

```text
Input → Encoder → latent distribution (μ, σ) → sample z → Decoder → reconstructed output
```

**Why generation works once trained:** because the latent space is explicitly shaped to be smooth and continuous (via the training objective's regularization term), you can sample a random point directly from that latent space — even one that was never produced by encoding a real input — and decode it into a *plausible new* output, something a plain (non-variational) autoencoder's unstructured latent space doesn't reliably support.

### Generative Adversarial Networks (GANs)

Two networks trained against each other:

```text
Generator:      takes random noise, tries to produce a realistic-looking sample
Discriminator:  tries to distinguish the Generator's fake samples from real training data

Training:  Generator improves by learning to fool the Discriminator;
           Discriminator improves by getting better at catching the Generator's fakes;
           both improve together, adversarially, until (ideally) the Generator produces
           samples indistinguishable from real data.
```

This is a **minimax game** — formally, the Generator minimizes and the Discriminator maximizes the same loss function, each working directly against the other's objective. GANs historically produced very sharp, realistic images, but are notoriously unstable to train (the two networks can fail to reach a good equilibrium, a problem called **mode collapse**, where the Generator learns to produce only a narrow handful of outputs that reliably fool the current Discriminator, rather than the full diversity of the real data distribution).

### Diffusion models — the current dominant approach

Covered in full mechanical detail in [`02-diffusion-models-and-image-generation.md`](./02-diffusion-models-and-image-generation.md); the core idea here: train a model to reverse a gradual noise-adding process, step by step, turning pure random noise back into a coherent image.

```text
VAE:        one direct encode/decode step, probabilistic latent space
GAN:        adversarial training between two competing networks
Diffusion:  many small, iterative denoising steps
```

### Why diffusion models became dominant over GANs for most recent applications

```text
Training stability: diffusion models train with a straightforward, stable loss (predict the
                    noise that was added at a given step) — no adversarial two-network balancing
                    act to get right, which sidesteps GANs' mode collapse problem directly.
Sample diversity:    diffusion models tend to cover the real data distribution's diversity more
                    faithfully than GANs, which can narrow in on a subset of plausible outputs.
Cost:                the trade-off: diffusion models require many iterative denoising steps per
                    generated sample, making generation itself slower than a GAN's single
                    forward pass — an active area of ongoing optimization research.
```

## Technical Details — the common thread: likelihood vs. implicit generation

VAEs and diffusion models both have an explicit (or tractable approximation of an) underlying probabilistic objective connected to the likelihood of the training data ([`../Mathematics-Statistics/04-statistics-and-hypothesis-testing.md`](../Mathematics-Statistics/04-statistics-and-hypothesis-testing.md)'s maximum likelihood estimation, the same concept from [`../Deep Learning/Mathematics/README.md` section 56`](../Deep%20Learning/Mathematics/README.md)). GANs instead learn implicitly, purely through the adversarial game, with no explicit likelihood computation at all — this isn't just a technical footnote, it's a real part of why GAN training is harder to diagnose and stabilize: there's no single loss number that cleanly tracks "how well is the model modeling the true data distribution" the way a likelihood-based objective more directly provides.

## Common Misconceptions

- **"GANs are obsolete now that diffusion models exist."** GANs remain competitive and are often faster at actual generation time (one forward pass vs. many diffusion steps) — the trade-off described above is real and use-case dependent, not a strict dominance of one approach.
- **"A VAE's latent space is 'the same kind of thing' as a GAN's noise input."** A VAE's latent space is explicitly, deliberately structured (via the training objective) to be smooth and meaningful; a GAN's input noise has no such structure imposed on it directly — the Generator network itself is entirely responsible for mapping arbitrary noise to meaningful structure.
- **"All three approaches produce equally good results on any task."** Image quality, training stability, generation speed, and sample diversity genuinely differ across the three — the right choice depends on which of those properties matters most for a given application.

## Summary

VAEs learn a smooth, structured latent space via a direct encode-decode objective; GANs learn generation through an adversarial game between two competing networks, trading training stability for historically sharp results; diffusion models iteratively denoise, trading generation speed for training stability and sample diversity, and have become the dominant approach for most recent image-generation systems as a result.

## Next

[`02-diffusion-models-and-image-generation.md`](./02-diffusion-models-and-image-generation.md).

## Practice

[`../Exercises/generative-ai.md`](../Exercises/generative-ai.md).
