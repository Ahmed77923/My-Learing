# LLM Evaluation, Safety, and Limitations

## Introduction

An LLM producing fluent, confident-sounding text is not the same thing as an LLM producing *correct* or *safe* text — fluency is a property of the generation process ([`05-inference-and-sampling.md`](./05-inference-and-sampling.md)), correctness is not guaranteed by it at all. This file covers how to actually measure LLM quality, the specific failure mode of hallucination, and the broader limitations worth internalizing before building anything on top of an LLM.

## Prerequisites

[`06-prompting-and-tool-use.md`](./06-prompting-and-tool-use.md).

## Core Concepts

### Why evaluating LLMs is harder than evaluating a classifier

[`../Machine-Learning/03-model-evaluation-and-tuning.md`](../Machine-Learning/03-model-evaluation-and-tuning.md)'s precision/recall/F1 assume a discrete, checkable right answer. Open-ended generation often doesn't have one — "write a good summary of this article" has many valid phrasings, so you can't just check string equality against a reference answer the way you'd check a classification label.

### Evaluation approaches, and what each is actually good for

```text
Reference-based metrics (BLEU, ROUGE):  compare generated text against a reference (human-written)
    answer via n-gram overlap. Fast, cheap, but penalize valid paraphrases that don't share
    n-grams with the reference — a perfectly good summary using different words scores poorly.

Human evaluation:   humans rate or compare outputs directly. The gold standard for quality, but
    slow, expensive, and doesn't scale to evaluating every model change quickly.

LLM-as-judge:        use a (typically more capable) LLM to score or compare outputs according to
    a rubric you provide. Scales far better than human eval and correlates reasonably well with
    human judgment in many studies, but inherits the judge model's own biases and blind spots —
    it's a proxy for human judgment, not a ground truth.

Task-specific benchmarks:  standardized test sets (e.g. for reasoning, coding, factual QA) with
    automatically checkable answers where possible — useful for comparing models, less useful
    for evaluating YOUR specific application's actual use case.
```

**The practical lesson:** for your own application, a small, curated set of realistic test cases evaluated consistently (by a rubric, a judge LLM, or spot-checked by a human) is usually more useful than a generic published benchmark score, because benchmark performance doesn't always transfer to your specific domain and prompt style.

### Hallucination

**Hallucination** is an LLM generating text that is fluent and confident but factually incorrect or unsupported by any real source. It isn't a bug in the sense of a crash or an error message — the model doesn't "know" it's wrong, because next-token prediction ([`04-pretraining-finetuning-and-alignment.md`](./04-pretraining-finetuning-and-alignment.md)) optimizes for *plausible* continuations, not *verified true* ones. A model can produce a nonexistent citation, an invented API function, or a wrong date, all phrased with exactly the same fluent confidence as a correct answer — there's no built-in "uncertainty" signal visible in the surface text.

**Why this matters more than any other limitation for practical system design:** this is the single biggest reason [`../RAG/README.md`](../RAG/README.md) exists at all. Grounding generation in retrieved, verifiable source documents — and requiring citations ([`../RAG/04-generation-and-citations.md`](../RAG/04-generation-and-citations.md)) — directly targets this failure mode, by giving the model real source text to draw from and giving *you* a way to check its claims against that source, instead of trusting an ungrounded claim purely because it sounds confident.

### Safety and limitations, concretely

```text
Bias:              a model trained on real-world text inherits real-world biases present in that
                   text — this is a property of the training data, not something that disappears
                   just because the model is large or well-aligned (04-pretraining-finetuning-
                   and-alignment.md's alignment step specifically tries to mitigate this, with
                   only partial success).
Reasoning limits:   LLMs can fail at multi-step logical/arithmetic reasoning, especially
                   under-practiced patterns, even while sounding fluent and confident throughout
                   an incorrect chain of reasoning.
Knowledge cutoff:   a model only knows what was in its training data, up to whenever that data
                   was collected — it cannot know about events after that point unless given
                   that information directly in its context (again, exactly what RAG provides).
Prompt injection:   covered in 06-prompting-and-tool-use.md — untrusted text in context can
                   attempt to override intended instructions.
Jailbreaking:       adversarial prompting specifically designed to bypass a model's safety
                   training/alignment — an active, ongoing area of both attack and defense
                   research, not a solved problem.
```

### A practical mental model for using LLM output responsibly

```text
Low-stakes, easily verifiable output (a brainstorm, a first draft)  → use directly, review lightly
High-stakes or hard-to-verify output (medical, legal, financial,
  factual claims with no easy way to check)                          → ground it (RAG), cite
                                                                         sources, and have a human
                                                                         review before acting on it
```

## Common Misconceptions

- **"A more confident-sounding answer is more likely to be correct."** Confidence in tone is an artifact of fluent generation, not a calibrated signal of actual correctness — treat them as entirely independent.
- **"Hallucination only happens with small or poorly-trained models."** It happens with every LLM, including the most capable ones — it's inherent to the next-token-prediction objective, not a sign of a specifically bad model, though better/larger models do hallucinate less often on many tasks.
- **"LLM-as-judge evaluation is as good as human evaluation."** It's a useful, scalable proxy, not a replacement — it inherits the judge model's own blind spots and should be periodically validated against actual human judgment.

## Summary

LLM evaluation needs different tools than classifier evaluation because "correct" often isn't a single checkable string; hallucination is an inherent consequence of the next-token-prediction objective, not an occasional bug, and is the central motivation for RAG; bias, reasoning limits, knowledge cutoffs, and prompt injection are real, persistent limitations to design around rather than assume away.

## Next

[`08-running-and-deploying-llms.md`](./08-running-and-deploying-llms.md) — actually running and shipping a model, now that you know what to watch for.

## Practice

[`../Exercises/llms.md`](../Exercises/llms.md) — evaluation and safety section.
