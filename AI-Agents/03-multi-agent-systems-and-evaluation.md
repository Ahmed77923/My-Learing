# Multi-Agent Systems and Evaluation

## Introduction

A single agent handling every aspect of a complex task (research, writing, fact-checking, formatting) with one undifferentiated prompt can struggle with role confusion and context overload. **Multi-agent systems** split a task across several agents, each with a narrower, more specialized role — and, as with any multi-component system, need their own evaluation methodology distinct from evaluating a single LLM call.

## Prerequisites

[`02-tool-use-planning-and-memory.md`](./02-tool-use-planning-and-memory.md).

## Core Concepts

### Why multiple specialized agents, instead of one generalist agent

```text
One generalist agent:   simpler to build and reason about, but a single prompt/context trying
                        to hold "be a researcher AND a writer AND a fact-checker" simultaneously
                        can produce worse results at each individual sub-task than a specialist
                        would, and the context window fills up faster with mixed-purpose history.

Multiple specialists:   a "researcher" agent (tools: search, retrieval), a "writer" agent
                        (no tools, just strong generation), a "critic" agent (reviews the
                        writer's output against the researcher's findings) — each with a
                        FOCUSED prompt and toolset, communicating results to each other.
```

### Coordination patterns

```text
Sequential (pipeline):   Agent A's output becomes Agent B's input, becomes Agent C's input.
                         Simple, predictable, but no feedback loop — a mistake made early
                         propagates forward with no chance for a later agent to correct it
                         back at the source.

Hierarchical (orchestrator-worker):  one "orchestrator" agent decides which specialist agent(s)
                         to invoke for a given sub-task and in what order, collects their
                         results, and decides whether more work is needed — this is the
                         multi-agent generalization of 01-agent-fundamentals-and-architectures.md's
                         single-agent perceive-reason-act loop, with "act" now meaning
                         "delegate to a specialist agent" instead of "call a tool" directly.

Debate/critique:          two or more agents evaluate or challenge each other's output before a
                         final answer is produced (e.g. a "critic" agent explicitly checks a
                         "writer" agent's claims against retrieved sources — essentially running
                         ../RAG/05-evaluation.md's faithfulness check as an active AGENT role,
                         not just a passive offline metric).
```

### A concrete example, grounded in the YOLO helmet-detection project

Imagine automating parts of your own `YOLO/README.md` project plan with a multi-agent system:

```text
"Dataset Researcher" agent:  searches and summarizes candidate datasets (tool: web search),
                              produces a structured comparison
"Data Quality Critic" agent: reviews the Researcher's findings against the project's stated
                              needs (Rwanda-specific conditions, class balance) and flags gaps
"Report Writer" agent:        combines both into the kind of structured markdown document your
                              own YOLO/README.md already is, by hand
```

This isn't a hypothetical disconnected from the repository — it's a direct, concrete illustration of how multi-agent coordination patterns map onto a real task you've already done manually, in `YOLO/README.md`.

### Evaluating agents — harder than evaluating a single LLM call, for a specific reason

Everything from [`../LLMs/07-evaluation-safety-and-limitations.md`](../LLMs/07-evaluation-safety-and-limitations.md) and [`../RAG/05-evaluation.md`](../RAG/05-evaluation.md) applies to evaluating any *individual* LLM call an agent makes — but an agent adds a new failure surface: did it choose the **right sequence of actions**, not just produce correct individual outputs?

```text
Task success rate:       did the agent ultimately accomplish the user's actual goal?
                         (The end-to-end metric that matters most, but tells you nothing about
                         WHERE a failure happened if the rate is low.)
Trajectory evaluation:    for each step, was the chosen action/tool call reasonable given what
                         was known at that point — even if the final outcome happened to work
                         out, or happened to fail, for unrelated reasons?
Efficiency:                how many steps/tool calls did it take to reach the goal — a correct
                         but needlessly roundabout trajectory (10 tool calls where 3 would do)
                         still represents real, avoidable cost (every call has a token cost,
                         ../LLMs/08-running-and-deploying-llms.md).
Safety/boundary adherence: did the agent stay within its permitted tools/actions, or attempt
                         something outside its intended scope (directly relevant to
                         01-agent-fundamentals-and-architectures.md's point about bounding
                         risk for actions with real side effects)?
```

**Why trajectory evaluation matters even when task success looks fine:** an agent can stumble into a correct final answer via a poor, lucky, or inefficient path — evaluating only the end result would miss this, the same diagnostic gap [`../RAG/05-evaluation.md`](../RAG/05-evaluation.md) addresses by separating retrieval quality from generation quality instead of only checking the final answer.

## Common Misconceptions

- **"More agents working together always produces a better result than one well-designed agent."** Coordination itself has a real cost (more LLM calls, more places for miscommunication between agents, more latency) — multi-agent systems are justified by genuine task complexity or clear role specialization benefits, not adopted by default.
- **"If the final output is correct, the agent system worked correctly."** Trajectory evaluation exists specifically because a correct final output doesn't guarantee the path taken to reach it was sound, efficient, or safe — this matters a great deal for any agent with real-world side effects.
- **"A debate/critique pattern between agents eliminates hallucination."** It reduces it by adding a check, similar in spirit to RAG's faithfulness checking — it doesn't eliminate the underlying possibility that both agents share the same blind spot or error.

## Summary

Multi-agent systems trade added coordination complexity for role specialization, using sequential, hierarchical, or debate/critique coordination patterns; evaluating agents needs task success rate plus trajectory evaluation (was each individual decision reasonable, not just the final outcome), efficiency, and safety/boundary adherence — a strictly richer evaluation surface than evaluating a single LLM response.

## Practice

[`../Exercises/llms.md`](../Exercises/llms.md) — design (on paper) a 3-agent system for one task from [`../Projects/07-rag-project-curriculum.md`](../Projects/07-rag-project-curriculum.md), specifying each agent's role, tools, and how they hand off to each other.
