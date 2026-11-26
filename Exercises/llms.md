# LLM Exercises

Solutions: [`solutions/llms-solutions.md`](./solutions/llms-solutions.md).

## Beginner

1. Tokenize the same sentence with two different tokenizers (e.g. GPT-2's and BERT's) and compare the resulting token counts and splits.
2. Run the same prompt through a local or hosted LLM at temperature 0 three times, then at temperature 1.0 three times — compare output variability at each setting.
3. Write a system prompt instructing a model to answer ONLY in valid JSON matching a schema you specify, and verify the output actually parses with `json.loads()`.

## Intermediate

4. Implement top-k and top-p sampling from scratch in NumPy, given a toy probability distribution over 10 tokens, and show which tokens survive each method at a few different k/p values.
5. Write a function-calling setup (using any LLM API that supports it) where the model has access to a `calculate(expression)` tool, and confirm it uses the tool instead of computing arithmetic itself for a multi-digit multiplication.
6. Run the same factual question through an LLM with NO context and WITH a relevant retrieved passage as context — compare the two answers and identify whether the first one hallucinated.

## Advanced

7. Implement a minimal self-attention layer from scratch in PyTorch (not using `nn.MultiheadAttention`), apply it to a toy sequence, and verify its output shape matches your expectation.
8. Run the same model locally via Ollama and via a hosted API on 10 identical prompts, and compare output quality and latency.
9. Build a minimal agent loop (per [`../AI-Agents/01-agent-fundamentals-and-architectures.md`](../AI-Agents/01-agent-fundamentals-and-architectures.md)) with 2 tools and a `max_steps` cap, and deliberately test what happens when you give it a task that requires more steps than the cap allows.
