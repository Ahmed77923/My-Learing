# AI Agents

Agents combine an LLM's decision-making with real tools, persistent state, and multi-step planning. This folder teaches the theory and then builds each piece as real, runnable code — using a small mock "LLM" in place of a hosted API (no API key is configured in this environment), so the agent *architecture* is genuine even though the model backing it is a stand-in. Swapping the mock for a real Anthropic/OpenAI call touches only the planner function, nothing else.

## Theory

- [`01-agent-fundamentals-and-architectures.md`](./01-agent-fundamentals-and-architectures.md)
- [`02-tool-use-planning-and-memory.md`](./02-tool-use-planning-and-memory.md)
- [`03-multi-agent-systems-and-evaluation.md`](./03-multi-agent-systems-and-evaluation.md)

## Practical Implementation

- [Tool Calling Basics](./tool_calling_basics.ipynb) — structured tool calls, a real dispatcher, round-tripping results
- [Agent State and Memory](./agent_state_and_memory.ipynb) — short-term window vs. long-term key-value memory
- [Planning and Structured Outputs](./planning_and_structured_outputs.ipynb) — JSON plan validation and a retry loop
- [Project: Research Assistant Agent](./projects/research_assistant_agent.ipynb) — all three combined into one agent that searches this repo's own docs and cites its sources

## Exercises

[`../Exercises/ai-agents.md`](../Exercises/ai-agents.md) — no solutions file; check your work against the notebooks above, which each end with their own Exercise and Challenge sections too.
