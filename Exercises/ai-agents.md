# AI Agents Exercises

No solutions file — these build directly on the notebooks in [`../AI-Agents/`](../AI-Agents/docs.md), so check your work by running the matching notebook's own Exercise/Challenge cells.

## Beginner

1. In [`../AI-Agents/tool_calling_basics.ipynb`](../AI-Agents/tool_calling_basics.ipynb), add a fourth tool (e.g. a unit converter or a word-counter) to the dispatcher, and call it with a structured tool-call dict the same way the existing three are called.
2. In [`../AI-Agents/agent_state_and_memory.ipynb`](../AI-Agents/agent_state_and_memory.ipynb), shrink the short-term memory window to 2 turns and show a conversation where the agent forgets something it would have remembered with the original window size.
3. Explain, in your own words, why the mock "LLM" in these notebooks is a legitimate stand-in for the agent *architecture* even though it isn't a real model — point to the exact line in any notebook where a real Anthropic/OpenAI call would plug in instead.

## Intermediate

4. In [`../AI-Agents/planning_and_structured_outputs.ipynb`](../AI-Agents/planning_and_structured_outputs.ipynb), make the schema validation stricter (e.g. require a specific key the mock planner sometimes omits) and observe the retry loop actually trigger — confirm it recovers on the second attempt.
5. Extend [`../AI-Agents/projects/research_assistant_agent.ipynb`](../AI-Agents/projects/research_assistant_agent.ipynb)'s repo-search tool to also search `.ipynb` files (not just `.md`), and run a query that only a notebook, not a markdown file, can answer.
6. Give the research-assistant agent a goal that needs two tool calls in sequence where the second call's arguments depend on the first call's result (not just two independent calls) — show the plan and the chained execution.

## Advanced

7. Replace the mock "LLM" planner function with a real call to the Anthropic API (requires your own `ANTHROPIC_API_KEY` as an environment variable, never hardcoded) in a local copy of one notebook, and compare its plan for the same goal against the mock's plan.
8. Add a second agent to [`../AI-Agents/projects/research_assistant_agent.ipynb`](../AI-Agents/projects/research_assistant_agent.ipynb) that critiques the first agent's final answer against the cited sources (a simple multi-agent check), and show it catching at least one case where a citation doesn't actually support the claim.
9. Design (on paper, then implement a small version) a long-term memory eviction policy smarter than the current keyword-dict lookup — e.g. recency + relevance scoring — and demonstrate it choosing differently than the original on a repeated query.
