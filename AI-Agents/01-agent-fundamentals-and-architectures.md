# Agent Fundamentals and Architectures

## Introduction

### What an agent is, and why it exists

A plain LLM call is a single input → single output transaction — you provide a prompt, you get a response, done. An **agent** wraps an LLM in a loop that can take **actions** in the world (call tools, read results, decide what to do next) across multiple steps, in pursuit of a goal, rather than producing one static response. Agents exist because many real tasks can't be solved in one shot: "book me the cheapest flight next Tuesday" requires searching, comparing, and possibly re-searching — a sequence of decisions, not a single lookup.

## Prerequisites

[`../LLMs/06-prompting-and-tool-use.md`](../LLMs/06-prompting-and-tool-use.md) in full.

## Core Concepts

### The perceive-reason-act loop

```text
Perceive:  observe the current state (the user's request, a tool's result, the environment)
Reason:    the LLM decides what to do next, given everything observed so far
Act:       execute an action (call a tool, ask the user a clarifying question, or finish)
      │
      └──────────────────► loop back to Perceive, with the new observation from this action
```

This loop is the generalized version of [`../RAG/06-advanced-rag-and-deployment.md`](../RAG/06-advanced-rag-and-deployment.md)'s agentic RAG pattern — there, the only available action was "retrieve"; a general agent's action space can include any tool: a calculator, a code execution sandbox, a web search, a database query ([`../SQL/README.md`](../SQL/README.md)), or a RAG retriever ([`../RAG/README.md`](../RAG/README.md)) among others.

### ReAct — Reasoning and Acting, interleaved

A specific, influential prompting pattern for the loop above: explicitly prompt the model to alternate between a **Thought** (reasoning about what to do next, in plain text) and an **Action** (an actual tool call), observing the **Observation** (the tool's result) before the next Thought:

```text
Thought: I need to find out what helmet classes YOLO/README.md defines before answering.
Action: read_file("YOLO/README.md")
Observation: [file contents returned]
Thought: The file lists 5 classes: motorbike, rider_helmet, rider_no_helmet, passenger_helmet,
         passenger_no_helmet. I can now answer directly.
Action: respond_to_user("The project defines 5 classes: ...")
```

**Why making the "Thought" explicit, in text, actually helps:** it gives the model's own reasoning process more "space" to work through a problem before committing to an action — directly analogous to [`../LLMs/06-prompting-and-tool-use.md`](../LLMs/06-prompting-and-tool-use.md)'s chain-of-thought prompting, just interleaved with real tool calls and their real results instead of being a single uninterrupted block of reasoning with no way to incorporate new information mid-stream.

### Why agents fail differently from plain LLM calls

```text
Plain LLM call failure:    one wrong/hallucinated response, bounded damage, easy to spot and discard.
Agent failure:              a wrong decision at step 2 of 10 can compound — the agent might take
                            several further actions building on that initial mistake before
                            anyone notices, and some actions (sending an email, modifying a
                            file, executing code) can have REAL side effects that aren't easily
                            undone, unlike a plain text response a user can simply ignore.
```

This is precisely why agent systems need stronger safeguards than plain chatbots: explicit permission boundaries on which tools/actions are allowed without human confirmation, bounded step counts (preventing an infinite or runaway loop), and logging every step for review — not fundamentally different in spirit from this very session's own operating rules around confirming risky, hard-to-reverse actions before taking them.

### A minimal agent loop, as code

```python
def run_agent(user_request: str, tools: dict, max_steps: int = 5) -> str:
    history = [f"User request: {user_request}"]

    for step in range(max_steps):
        decision = llm_decide_next_action(history, available_tools=tools)  # the LLM "reasons"

        if decision["action"] == "finish":
            return decision["final_answer"]

        tool_name = decision["action"]
        tool_result = tools[tool_name](**decision["arguments"])             # the LLM "acts"
        history.append(f"Called {tool_name}, got: {tool_result}")           # "perceive" the result

    return "Stopped: reached max_steps without finishing."
```

`max_steps` is a deliberate safeguard, not an afterthought — without a hard cap, a confused agent that keeps deciding "I need more information" could loop indefinitely, repeatedly calling tools and consuming cost (every LLM call has a real token cost, [`../LLMs/08-running-and-deploying-llms.md`](../LLMs/08-running-and-deploying-llms.md)) without ever reaching a useful answer.

## Common Misconceptions

- **"An agent is just a chatbot with a longer system prompt."** The defining difference is the action loop — an agent can take multiple real actions and incorporate their results before producing a final answer; a plain chatbot produces one response per turn with no intermediate tool-calling loop.
- **"Making the model 'think step by step' in an agent is purely cosmetic."** The explicit Thought step in ReAct measurably improves decision quality in practice — it's not just for human readability, though it does also serve that purpose (letting you audit *why* the agent took a given action).
- **"Agents are reliable enough to run unsupervised on consequential tasks by default."** Given the compounding-failure risk described above, meaningful real-world agent deployments nearly always include human-in-the-loop checkpoints or tightly scoped, reversible permitted actions, not unrestricted autonomy from day one.

## Summary

An agent wraps an LLM in a perceive-reason-act loop, letting it take multiple real actions toward a goal instead of producing one static response; ReAct makes the reasoning step explicit and interleaved with real tool calls; agent failures can compound across steps and have real side effects, which is why bounded step counts and permission boundaries matter more here than for a plain LLM call.

## Next

[`02-tool-use-planning-and-memory.md`](./02-tool-use-planning-and-memory.md).

## Practice

[`../Exercises/llms.md`](../Exercises/llms.md) — agents section.
