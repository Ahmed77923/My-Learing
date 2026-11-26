# Prompting, Structured Outputs, and Tool Use

## Introduction

Everything an LLM produces is shaped by what you give it as input — the **prompt**. This file covers prompt engineering as an actual engineering discipline (not guesswork), and the mechanisms (structured outputs, function calling) that let an LLM participate reliably in a larger software system rather than just producing free-form text — directly setting up [`../AI-Agents/README.md`](../AI-Agents/README.md) and [`../RAG/04-generation-and-citations.md`](../RAG/04-generation-and-citations.md).

## Prerequisites

[`05-inference-and-sampling.md`](./05-inference-and-sampling.md), [`04-pretraining-finetuning-and-alignment.md`](./04-pretraining-finetuning-and-alignment.md) (instruction tuning — why models respond to prompts the way they do at all).

## Core Concepts

### Prompt engineering, as technique rather than trial-and-error

```text
Zero-shot:        just ask directly, no examples.
                  "Classify the sentiment of this review: '...'"

Few-shot:         provide a small number of worked examples in the prompt itself, before the
                  real task, so the model can infer the expected pattern/format from them.
                  "Review: 'great product' -> Positive
                   Review: 'terrible, broke in a day' -> Negative
                   Review: 'it's okay I guess' -> "

Chain-of-thought: explicitly ask the model to reason step by step before giving a final answer,
                  which empirically improves accuracy on multi-step reasoning tasks — the model's
                  own intermediate tokens become additional context it conditions on for the
                  final answer, effectively giving it more "working space" to get there.

System prompts:   a separate instruction channel (distinct from the user's message) that sets
                  persistent behavior/role/constraints for the whole conversation.
```

**Why few-shot examples work at all, without any weight updates:** this is called **in-context learning** — a pretrained/instruction-tuned model can infer a task's pattern purely from examples present in its current context window, with zero gradient updates or fine-tuning. It's a genuinely different mechanism from the fine-tuning in [`04-pretraining-finetuning-and-alignment.md`](./04-pretraining-finetuning-and-alignment.md): nothing about the model's weights changes; the "learning" is entirely a property of how self-attention processes the examples sitting in context alongside the real query.

### Structured outputs

Free-form text is hard for downstream code to parse reliably. **Structured output** constrains the model to produce output matching a specific schema (commonly JSON matching a defined structure):

```python
# Conceptually (API syntax varies by provider):
response = llm.generate(
    prompt="Extract the person's name and age from: 'Ahmed is 28 years old.'",
    response_format={"type": "json_schema", "schema": {
        "type": "object",
        "properties": {"name": {"type": "string"}, "age": {"type": "integer"}},
        "required": ["name", "age"],
    }},
)
# {"name": "Ahmed", "age": 28}
```

Some providers enforce this via **constrained decoding** — at each generation step, only tokens that keep the output consistent with the schema are allowed to be sampled at all (a hard guarantee); others achieve it more loosely via prompting plus a validation/retry step. Knowing which mechanism a given tool/API uses matters: a hard guarantee means you never need `try/except` around a `json.loads()` of the result; a soft, prompted approach means you still do.

### Function calling / tool use

An LLM can be given a description of available functions/tools (name, parameters, description) and asked to decide, given a user's request, *whether* to call one and *with what arguments* — the model doesn't execute the function itself; it outputs a structured request (typically JSON: function name + arguments), and your application code is responsible for actually running it and feeding the result back.

```text
User: "What's the weather in Kigali right now?"
      ↓
LLM decides: this needs real-time data it doesn't have → call get_weather(city="Kigali")
      ↓
Your application code: actually calls a weather API, gets a real result
      ↓
Result fed back to the LLM as additional context
      ↓
LLM: "It's currently 24°C and partly cloudy in Kigali."
```

This is the exact mechanism [`../AI-Agents/02-tool-use-planning-and-memory.md`](../AI-Agents/02-tool-use-planning-and-memory.md) builds on, and it's also how a RAG system is often wired to an LLM in practice: "retrieve relevant documents" can itself be exposed as a callable tool, with the LLM deciding *when* retrieval is actually needed rather than always retrieving unconditionally (see [`../RAG/06-advanced-rag-and-deployment.md`](../RAG/06-advanced-rag-and-deployment.md)'s agentic RAG section).

### Prompt engineering pitfalls worth naming explicitly

```text
Ambiguous instructions:     "Make this better" gives the model no concrete objective to optimize
                            toward — specify the actual dimension (shorter, more formal, fix bugs).
Conflicting instructions:   a system prompt saying "always answer in one sentence" and a user
                            asking for a detailed explanation creates a real conflict the model
                            has to arbitrate, often unpredictably.
Missing context:            asking about "the file" without specifying which, when several
                            could be meant, forces the model to guess.
Prompt injection:            if untrusted text (a retrieved document, a user-uploaded file) is
                            placed directly in the context, it can contain text designed to look
                            like instructions to the model — this is a real, active security
                            concern for any RAG or agent system that feeds external content into
                            a prompt (see ../RAG/ and ../AI-Agents/ for mitigations).
```

## Common Misconceptions

- **"A more detailed prompt is always a better prompt."** Excessive, redundant, or self-contradictory instructions can confuse a model as easily as a sparse prompt can underspecify a task — clarity and consistency matter more than sheer length.
- **"Function calling means the LLM runs code."** It never does — the LLM only ever outputs a *request* to call a function; your application code decides whether and how to actually execute it, which is an important security boundary, not an implementation detail.
- **"Structured output guarantees correct content, not just correct format."** A schema-constrained response can still be a confidently wrong *answer* that happens to be valid JSON — format correctness and content correctness are separate concerns ([`07-evaluation-safety-and-limitations.md`](./07-evaluation-safety-and-limitations.md) covers the content side).

## Summary

Prompting is an engineering surface with real technique (zero/few-shot, chain-of-thought, system prompts) and real failure modes (ambiguity, injection); structured outputs and function calling are the two mechanisms that let an LLM plug into larger software systems reliably, forming the foundation both RAG and agent architectures build on.

## Next

[`07-evaluation-safety-and-limitations.md`](./07-evaluation-safety-and-limitations.md) — knowing when an LLM's output, however well-prompted, is still wrong.

## Practice

[`../Exercises/llms.md`](../Exercises/llms.md) — prompting section.
