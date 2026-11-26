# Testing and Version Control

## Introduction

This file covers the two disciplines that make changing code safe: automated testing (does the change break anything) and version control (what changed, when, and how to recover if it was wrong).

## Prerequisites

[`01-clean-code-and-design-principles.md`](./01-clean-code-and-design-principles.md).

## Core Concepts

### The testing pyramid

```text
          ▲  fewer, slower, broader
         / \
        / E2E \         End-to-end: test the whole system together (a real request hitting a
       /-------\        real running API, hitting a real database)
      /  Integ. \        Integration: test several components together (e.g. an endpoint
     /-----------\       function with a real test database, but no real network)
    /    Unit     \       Unit: test ONE function/class in isolation, fast, no external
   /---------------\      dependencies — this is what ../FastAPI/03-testing-with-pytest.md's
          ▼                TestClient tests mostly are
   more, faster, narrower
```

**Why the shape matters, not just the existence of tests:** a healthy test suite has *many* fast unit tests and progressively *fewer* slow, broad end-to-end tests — unit tests catch most bugs cheaply and give fast feedback; a small number of end-to-end tests catch the kind of integration bugs unit tests structurally can't see (two independently-correct components that don't actually work together). An inverted pyramid (mostly slow E2E tests, few unit tests) makes the whole suite slow and gives poor, delayed feedback on exactly which component broke.

Your own [`../fast/test/test_items.py`](../fast/test/test_items.py) sits mostly at the integration level — it tests the FastAPI app with `TestClient`, exercising real route-handling and Pydantic validation logic together, though without a real separate database or real network, per [`../FastAPI/03-testing-with-pytest.md`](../FastAPI/03-testing-with-pytest.md).

### Test-driven development, briefly

```text
1. Write a test for behavior that doesn't exist yet (it FAILS — there's nothing to pass yet)
2. Write the minimum code needed to make that test pass
3. Refactor the code for clarity, re-running the test to confirm it still passes
```

This isn't a universal requirement for every line of code, but it's a genuinely useful discipline specifically for behavior with clear, checkable expected outcomes (exactly what `test_update_stock_zero`/`test_update_stock_negative` in your own [`../fast/test/test_items.py`](../fast/test/test_items.py) check) — writing the test first forces you to clarify *exactly* what "correct" means before writing the implementation, rather than discovering ambiguity mid-implementation.

### Git — commits as a narrative, not just a backup

```bash
git status                     # what's changed, staged vs. unstaged
git diff                        # exactly what changed, line by line
git add fast/main.py             # stage a specific file
git commit -m "Add stock update endpoint with quantity validation"
git log --oneline                # a quick history of commits
```

**Why commit messages matter as much as the code itself:** your own repository's recent commit history (`Add yolo`, `Add the info`, `Add The YOLO model and test it`, `gradint descent`, `Update the code`) is honest but not very informative in hindsight — six months from now, "Update the code" tells future-you nothing about *what* changed or *why*, while a message like "Add stock update endpoint with quantity validation, rejecting zero/negative adjustments" tells a complete story without needing to open the diff at all. A good commit message answers: what changed, and why (not just restating the diff in prose).

### Branching

```bash
git checkout -b feature/add-delete-endpoint   # create and switch to a new branch
# ... make changes, commit ...
git checkout main
git merge feature/add-delete-endpoint          # bring the finished work back into main
```

A **branch** lets you develop a change in isolation from the working `main` branch, so `main` stays in a known-good state while you experiment — this is exactly the branching model [`../MLOps/01-ci-cd-for-ml.md`](../MLOps/01-ci-cd-for-ml.md)'s `ci.yaml` assumes (`on: pull_request: branches: [main]` — CI runs specifically on changes proposed *into* `main`, catching problems before they ever land there).

### Code review, briefly introduced here (expanded in the next file)

A pull request is the concrete artifact a reviewer examines before a branch merges into `main` — the discipline of writing clear, narrow commits (this file) and a well-structured project (next file) directly determines how easy that review actually is, which is why these concerns are taught together rather than independently.

## Common Misconceptions

- **"More tests always mean a healthier test suite."** A bloated suite of slow, overlapping end-to-end tests with few fast unit tests underneath is a worse testing pyramid than a smaller, well-shaped one — shape matters more than raw count.
- **"A commit message just needs to exist — any text satisfies the requirement."** A vague message ("fix stuff," "update code") provides essentially no value to future debugging or code archaeology — specificity is the entire point.
- **"Branching is only necessary on teams with multiple people."** Even solo, branches let you isolate risky/experimental work from a known-good `main`, which matters for exactly the same reason CI matters: catching problems before they're mixed into the baseline you rely on.

## Summary

A healthy test suite has many fast unit tests and progressively fewer slow, broad integration/E2E tests; clear, specific commit messages are a direct investment in future debugging speed; branches isolate in-progress work from a known-good `main`, which is exactly what your own `ci.yaml`'s pull-request trigger is built to protect.

## Next

[`03-project-structure-and-collaboration.md`](./03-project-structure-and-collaboration.md).

## Practice

[`../Exercises/software-engineering.md`](../Exercises/software-engineering.md) — rewrite 3 of your own repository's past commit messages (conceptually, not by rewriting history) to be as specific as the example above.
