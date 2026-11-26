# AI Agents

**Status: new track, no repo grounding yet.** Builds directly on [`../LLMs/06-prompting-and-tool-use.md`](../LLMs/06-prompting-and-tool-use.md) (function calling) and [`../RAG/06-advanced-rag-and-deployment.md`](../RAG/06-advanced-rag-and-deployment.md) (agentic RAG) — an agent generalizes "an LLM that can decide to call a retrieval tool" into "an LLM that can decide to call *any* tool, plan multiple steps, and maintain memory across them."

## What's here

| File | Covers |
|---|---|
| [`01-agent-fundamentals-and-architectures.md`](./01-agent-fundamentals-and-architectures.md) | What an agent is, why it exists, the perceive-reason-act loop, ReAct |
| [`02-tool-use-planning-and-memory.md`](./02-tool-use-planning-and-memory.md) | Tool use in depth, planning strategies, short-term vs. long-term memory |
| [`03-multi-agent-systems-and-evaluation.md`](./03-multi-agent-systems-and-evaluation.md) | Multi-agent systems, coordination patterns, evaluating agents |

## Prerequisites

[`../LLMs/06-prompting-and-tool-use.md`](../LLMs/06-prompting-and-tool-use.md), [`../RAG/README.md`](../RAG/README.md) (an agent's most common tool is a retriever).

## Practice

[`../Exercises/llms.md`](../Exercises/llms.md) has an agent-building exercise; this track doesn't yet have a dedicated project curriculum the way NLP and RAG do — building a tool-using agent on top of [Project 7's RAG service](../Projects/07-rag-project-curriculum.md) is the natural first project.
