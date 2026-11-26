# Generative AI Exercises

No solutions file — check your reasoning against [`../Generative-AI/`](../Generative-AI/README.md).

## Beginner

1. Explain in writing, in your own words, the difference between a discriminative model (e.g. `Sourse/app.py`'s `SimpleCNN` classifier) and a generative model.
2. List the three generative model families from [`../Generative-AI/01-generative-models-landscape.md`](../Generative-AI/01-generative-models-landscape.md) and one real trade-off each has relative to the other two.
3. Explain why a VAE's latent space needs to be "smooth" for generation to work, in your own words.

## Intermediate

4. Trace through, step by step, what happens to a 4-step toy "image" (a tiny array of numbers) under the forward diffusion process (just adding noise, no model needed for this part) from [`../Generative-AI/02-diffusion-models-and-image-generation.md`](../Generative-AI/02-diffusion-models-and-image-generation.md).
5. Explain why GAN training is described as a "minimax game," and what mode collapse is, in your own words.
6. Explain why text-to-image diffusion needs a text ENCODER specifically, connecting it to embeddings from [`../LLMs/01-tokenization-and-embeddings.md`](../LLMs/01-tokenization-and-embeddings.md).

## Advanced

7. Implement a minimal VAE (encoder, reparameterization trick, decoder) in PyTorch on a toy dataset (e.g. MNIST) and generate a few samples from random latent points.
8. Research and summarize (in your own words) one real-world failure mode of GANs (mode collapse, training instability) and one of diffusion models (slow generation) with a concrete example each.
9. Explain why code generation's evaluation is "easier" than open-ended text generation's, per [`../Generative-AI/03-generative-ai-for-text-audio-and-code.md`](../Generative-AI/03-generative-ai-for-text-audio-and-code.md), and give a concrete example using one of this repository's own test files.
