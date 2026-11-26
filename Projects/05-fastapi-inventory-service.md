# Project 5: Extend the FastAPI Inventory Service

**Status: built on your own real code** — [`../fast/main.py`](../fast/main.py), [`../fast/test/test_items.py`](../fast/test/test_items.py).

## Problem Statement

Your own `fast/` project already implements full CRUD for inventory items. This project extends it with a new, genuinely non-trivial feature, tested and wired into CI, to practice the complete feature-development loop: design → implement → test → integrate.

## Architecture

```text
Existing: FastAPI app (in-memory items list) ← tested by pytest/TestClient ← run by CI on push/PR
New:      a /items/low-stock endpoint (items below a quantity threshold) + its own tests +
          a fixed root-level requirements.txt so CI's `pip install -r requirements.txt` actually
          succeeds (the gap ../MLOps/01-ci-cd-for-ml.md identified in your own ci.yaml)
```

## Tools

FastAPI, Pydantic, pytest, GitHub Actions.

## Implementation Steps

1. Read [`../FastAPI/01-rest-fundamentals-and-pydantic.md`](../FastAPI/01-rest-fundamentals-and-pydantic.md) through [`03-testing-with-pytest.md`](../FastAPI/03-testing-with-pytest.md) in full.
2. Design the new endpoint first, in words, before writing code: `GET /items/low-stock?threshold=5` returns every item with `quantity < threshold` (default threshold, say, 5).
3. Implement it in `fast/main.py`, following the exact route/response_model pattern of the existing endpoints — reuse `Item` as the `response_model`, since the output shape is identical to existing items, just filtered.
4. Write tests FIRST for the new endpoint (per [`../Software-Engineering/02-testing-and-version-control.md`](../Software-Engineering/02-testing-and-version-control.md)'s TDD note): an item below threshold is included, one at or above threshold is excluded, and the boundary case (`quantity == threshold`) behaves as you explicitly decided it should.
5. Create a root-level `requirements.txt` listing `fastapi`, `uvicorn`, `pytest`, `httpx` — fixing the real gap [`../MLOps/01-ci-cd-for-ml.md`](../MLOps/01-ci-cd-for-ml.md) identified in your own `CI/CD/ci.yaml`.
6. Push to a branch, open a PR, and confirm `ci.yaml` actually runs and passes against your new tests — this is the first time in this project you're directly verifying the full loop from [`../MLOps/01-ci-cd-for-ml.md`](../MLOps/01-ci-cd-for-ml.md), not just reading about it.

## Code

```python
@app.get("/items/low-stock", response_model=List[Item])
async def get_low_stock_items(threshold: int = 5):
    return [item for item in items if item.quantity < threshold]
```

Write the corresponding tests yourself, following [`../FastAPI/03-testing-with-pytest.md`](../FastAPI/03-testing-with-pytest.md)'s arrange-act-assert pattern exactly.

## Testing

```text
- An item with quantity 3 and threshold 5 → included
- An item with quantity 5 and threshold 5  → test your CHOSEN boundary behavior explicitly
  (is 5 "low stock" at threshold 5, or not? decide, then test that decision)
- threshold omitted entirely → confirm the default (5) is actually applied
```

## Common Errors

- Testing only the "happy path" (a clearly-low-stock item) and skipping the boundary case — exactly the failure mode [`../FastAPI/03-testing-with-pytest.md`](../FastAPI/03-testing-with-pytest.md) warns against.
- Forgetting that `fast/test/test_items.py`'s existing tests rely on specific IDs existing in order (test order dependency, flagged in that same file) — your new tests should NOT assume anything about which items already exist from earlier tests; create your own test items explicitly.

## Improvements to Try

- Also fix [`../MLOps/01-ci-cd-for-ml.md`](../MLOps/01-ci-cd-for-ml.md)'s second identified gap: make `cd.yml` actually depend on `ci.yaml` passing first.
- Containerize the result using [`../Docker/04-containerizing-python-fastapi-and-ml.md`](../Docker/04-containerizing-python-fastapi-and-ml.md).

## What I Learned / What I'd Improve

> Fill this in after completing the project — specifically: what did writing the test BEFORE the implementation change about how you designed the endpoint's behavior at the boundary case?
