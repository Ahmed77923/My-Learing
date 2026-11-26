# Tool Use, Planning, and Memory

## Introduction

[`01-agent-fundamentals-and-architectures.md`](./01-agent-fundamentals-and-architectures.md) introduced the perceive-reason-act loop at a high level. This file goes deeper into its three hardest sub-problems: giving an agent the right tools, getting it to plan multi-step tasks well, and letting it remember relevant information across a long-running interaction.

## Prerequisites

[`01-agent-fundamentals-and-architectures.md`](./01-agent-fundamentals-and-architectures.md), [`../LLMs/06-prompting-and-tool-use.md`](../LLMs/06-prompting-and-tool-use.md) (function calling mechanics).

## Core Concepts

### Tool design — the agent's available action space

```python
tools = {
    "search_documents": {
        "description": "Search the knowledge base for relevant passages. Use this when you need factual information you don't already have.",
        "parameters": {"query": "string"},
    },
    "run_sql_query": {
        "description": "Run a READ-ONLY SQL query against the hospital database. Use this for questions about patients, doctors, or visits.",
        "parameters": {"query": "string"},
    },
    "calculate": {
        "description": "Evaluate a mathematical expression. Use this for any arithmetic instead of computing it yourself.",
        "parameters": {"expression": "string"},
    },
}
```

**Why "use this instead of computing it yourself" for `calculate`, specifically:** LLMs are, as covered in [`../LLMs/07-evaluation-safety-and-limitations.md`](../LLMs/07-evaluation-safety-and-limitations.md), unreliable at exact multi-step arithmetic — giving the model an explicit calculator tool and instructing it to prefer that over mental math directly routes around a known, specific weakness rather than hoping the model happens to get the arithmetic right. This is a general, important design principle: give an agent tools specifically for the things an LLM is known to be bad at (exact arithmetic, up-to-date facts, deterministic lookups), reserving the LLM's own "judgment" for things it's actually good at (language understanding, high-level reasoning about which tool to use).

**Describing each tool's "use this when..." condition clearly matters as much as describing its parameters** — the model has to choose between tools using only the natural-language descriptions you provide; vague descriptions lead directly to the model picking the wrong tool, or failing to use an available tool when it should have.

### Planning strategies

```text
No explicit planning (reactive):  decide one action at a time, re-evaluate after each result.
                                  Simple, adapts well to unexpected tool results, but can be
                                  inefficient (re-deciding strategy from scratch at every step).

Explicit upfront planning:        the LLM first produces a full multi-step PLAN
                                  ("1. search for X, 2. compute Y from the result, 3. respond"),
                                  then executes it step by step — can revise the plan if a step's
                                  result invalidates a later planned step.

Task decomposition:                break a complex request into independent SUB-TASKS that can
                                  potentially be solved separately (and, in a multi-agent system,
                                  see 03-multi-agent-systems-and-evaluation.md, by different
                                  specialized agents) before combining their results.
```

Explicit upfront planning directly parallels [`../RAG/03-retrieval-strategies.md`](../RAG/03-retrieval-strategies.md)'s multi-query retrieval — both are the same underlying idea (decompose a complex request into more tractable pieces *before* acting) applied at different points in the pipeline: multi-query decomposes a retrieval query; agent planning decomposes an entire multi-tool task.

### Memory — short-term vs. long-term

```text
Short-term (working) memory:  the current conversation/task's history, held directly in the
                              LLM's context window (../LLMs/03-gpt-bert-and-model-families.md).
                              Disappears once the context window is exceeded or the session ends.

Long-term memory:              information that needs to persist ACROSS sessions — user
                              preferences, facts learned in a previous conversation, results
                              from a much earlier step in a long-running task. Implemented by
                              storing it externally (often in a vector database, exactly
                              ../RAG/02-embeddings-and-vector-databases.md's mechanism) and
                              retrieving relevant pieces back into the context window when
                              needed — this makes long-term agent memory, mechanically, just
                              RAG applied to the agent's own history instead of to a document
                              collection.
```

**Why this reuse of RAG's mechanism is not a coincidence:** both problems are the exact same shape — "there's more information than fits in the context window; retrieve only the relevant subset when it's actually needed" — whether that information is a document collection or the agent's own accumulated history. Recognizing one concept solving two apparently-different problems is a direct, practical payoff of having learned RAG's mechanics properly in [`../RAG/README.md`](../RAG/README.md) rather than only at a framework-API level.

### Managing the context window across a long agent run

A multi-step agent run accumulates history fast (every tool call and result adds tokens) — eventually threatening [`../LLMs/03-gpt-bert-and-model-families.md`](../LLMs/03-gpt-bert-and-model-families.md)'s context window limit. Common mitigations: **summarizing** older steps into a shorter form rather than keeping every raw tool result verbatim, and **selective retention** (keeping only the steps' *conclusions*, discarding large raw intermediate tool outputs once their relevant information has been extracted and incorporated into the running summary).

## Common Misconceptions

- **"Giving an agent more tools always makes it more capable."** Too many tools with overlapping or unclear purposes makes the model's tool-selection decision harder and more error-prone — a smaller, well-described, non-overlapping toolset often outperforms a large, poorly-differentiated one.
- **"An agent's 'memory' works like a database lookup — exact and complete."** Long-term memory implemented via embeddings/retrieval (as described above) inherits every limitation from [`../RAG/03-retrieval-strategies.md`](../RAG/03-retrieval-strategies.md) — it can fail to retrieve a relevant past fact, exactly like any other semantic search can.
- **"Explicit upfront planning is always better than reactive, step-by-step decision-making."** A rigid upfront plan can become wrong the moment an early step's actual result differs from what was expected — reactive re-evaluation (or a plan that's explicitly revisable) handles that better than a plan executed blindly to the end regardless of intermediate results.

## Summary

Tool design should route an LLM around its own known weaknesses (exact arithmetic, current facts) and provide clear, non-overlapping tool descriptions; planning can be reactive, upfront, or decomposed into sub-tasks, each with different trade-offs; long-term agent memory is mechanically the same retrieval problem RAG solves, just applied to an agent's own accumulated history instead of an external document collection.

## Next

[`03-multi-agent-systems-and-evaluation.md`](./03-multi-agent-systems-and-evaluation.md).

## Practice

[`../Exercises/llms.md`](../Exercises/llms.md) — agents section.
