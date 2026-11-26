# Generative AI

Generative AI covers model families that learn to produce new data (images, audio, text, code) rather than just predict a label. Image/audio generation is the focus of this folder; text generation is covered in depth in [`../LLMs/`](../LLMs/README.md).

## Theory

| File | Covers |
|---|---|
| [`01-generative-models-landscape.md`](./01-generative-models-landscape.md) | VAEs, GANs, diffusion models — the three major families, compared |
| [`02-diffusion-models-and-image-generation.md`](./02-diffusion-models-and-image-generation.md) | How diffusion models work, step by step |
| [`03-generative-ai-for-text-audio-and-code.md`](./03-generative-ai-for-text-audio-and-code.md) | Generative AI beyond images: text, audio, code |

## Practical Implementation

- [`autoencoder_and_vae.ipynb`](./autoencoder_and_vae.ipynb) — plain autoencoder → Variational Autoencoder, latent-space visualization, sampling new digits.
- [`gan_from_scratch.ipynb`](./gan_from_scratch.ipynb) — a minimal GAN trained on a 2D toy distribution, watching convergence and provoking mode collapse.
- [`diffusion_from_scratch.ipynb`](./diffusion_from_scratch.ipynb) — forward noising process in closed form, a trained denoiser, and the reverse sampling loop, on a 2D toy dataset.
- [`projects/digit_generator_project.ipynb`](./projects/digit_generator_project.ipynb) — end-to-end: train a VAE on real digit images, generate new digits from noise, interpolate between two real digits.

All four notebooks use only CPU-friendly PyTorch and small/bundled datasets (`sklearn.datasets.load_digits`, synthetic 2D distributions) — no multi-GB pretrained model downloads.

## Exercises

[`../Exercises/generative-ai.md`](../Exercises/generative-ai.md)
