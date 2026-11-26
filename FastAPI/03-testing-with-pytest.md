# Testing with pytest

**Status: repo-grounded**, from your own [`../fast/test/test_items.py`](../fast/test/test_items.py) — already a genuinely thorough 14-test suite.

## Introduction

### Why automated tests exist

Manually clicking through an API in a browser or Postman after every change doesn't scale and doesn't catch regressions reliably — you'll forget to re-check an edge case eventually. An automated test suite encodes "here is what correct behavior looks like" as runnable code, so every change can be checked against *all* previously-verified behavior in seconds, which is exactly what [`../MLOps/01-ci-cd-for-ml.md`](../MLOps/01-ci-cd-for-ml.md)'s CI pipeline automates on every push.

## Prerequisites

[`02-building-the-api.md`](./02-building-the-api.md).

## Core Concepts

### `TestClient` — testing without a running server

```python
from fastapi.testclient import TestClient
from fast.main import app

client = TestClient(app)
```

This is `fast/test/test_items.py`'s setup. `TestClient` wraps your FastAPI `app` object directly and lets you make requests to it (`client.get(...)`, `client.post(...)`) **without actually starting a web server or opening a network socket** — requests go straight through the ASGI application in-process. This is exactly why your test suite can run fast and deterministically in CI, as part of `CI/CD/ci.yaml`'s `pytest -v` step: no network, no port conflicts, no server startup/teardown to manage.

### The arrange-act-assert shape

```python
def test_create_item():
    response = client.post("/items/", json={
        "name": "Laptop", "quantity": 10, "price": 1000,
        "category": "Electronics", "expiration": None
    })
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 2
    assert data["name"] == "Laptop"
```

Every test in `fast/test/test_items.py` follows the same three-part shape: **arrange** (build the request), **act** (`client.post(...)`), **assert** (check the response). Two separate kinds of assertion matter here: `response.status_code == 200` checks the *protocol-level* result (did the request succeed at all), and `data["id"] == 2` checks the *content* (is the actual response correct). A test that only checks status codes can pass while the response body is subtly wrong — always assert on content, not just status, when content is what you actually care about.

### Testing the happy path AND the failure paths

```python
def test_get_item():
    response = client.get("/items/1")
    assert response.status_code == 200

def test_get_item_not_found():
    response = client.get("/items/9999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Item not found"
```

Your suite doesn't just test that things work — `test_get_item_not_found`, `test_update_item_not_found`, `test_update_stock_item_not_found`, `test_delete_item_not_found` all deliberately probe the "doesn't exist" branch of [`02-building-the-api.md`](./02-building-the-api.md)'s find-or-404 pattern. **This is the single most valuable habit in testing**: code that handles errors is just as likely to have bugs as code that handles success, and it's far less likely to be exercised by casual manual testing (you don't usually try to break your own API by hand).

```python
def test_update_stock_zero():
    response = client.patch("/items/1/stock", json={"quantity": 0})
    assert response.status_code == 400

def test_update_stock_negative():
    response = client.patch("/items/1/stock", json={"quantity": -5})
    assert response.status_code == 400
```

These two tests specifically target the business-rule check from [`02-building-the-api.md`](./02-building-the-api.md#validating-business-rules-not-just-shapes) — note that `0` and `-5` are tested as *two separate* boundary cases, not assumed to behave the same just because both are "not positive." That's good test design: test the boundary (`0`) and a clear case beyond it (`-5`) separately, since an off-by-one in a condition like `quantity < 0` (instead of the correct `quantity <= 0`) would pass the negative test but silently fail the zero test.

### A test that depends on another action succeeding first

```python
def test_delete_item():
    create_response = client.post("/items/", json={
        "name": "Delete Me", "quantity": 5, "price": 10, "category": "Test", "expiration": None
    })
    item_id = create_response.json()["id"]

    response = client.delete(f"/items/{item_id}")
    assert response.status_code == 200

    response = client.get(f"/items/{item_id}")
    assert response.status_code == 404
```

This test creates its own item first rather than assuming item `id=1` can be safely deleted (which would break every *other* test relying on that item still existing) — then verifies both that the delete succeeded *and*, separately, that a subsequent `GET` for the same ID now correctly returns `404`. Checking the delete's own response code is necessary but not sufficient; actually trying to fetch the deleted resource afterward is what proves the deletion had the intended effect, not just a success-looking response.

## Technical Details — test isolation and why it matters here

A subtlety worth flagging explicitly: `fast/main.py`'s `items` list is **shared, mutable, module-level state** — and pytest, by default, runs all test functions in the same file against the *same* imported `app`/`items` list, in definition order, unless configured otherwise. This is exactly why `test_create_item` can assert `data["id"] == 2` as a *specific* number — it's relying on exactly one item (`id=1`) having existed before it ran, and on no earlier test having created additional items. This works here because the tests happen to run in a controlled order, but it's fragile: in a real production test suite, each test should set up (and tear down) its own isolated data, typically via pytest **fixtures**, specifically so tests don't silently depend on execution order — a dependency this file's tests currently have, worth noticing even though it isn't yet causing a visible failure.

## Common Misconceptions

- **"If the server starts and the manual request works, I don't need tests."** Manual testing doesn't scale across every code change, and it tends to skip exactly the error paths this suite explicitly covers.
- **"Testing the 200 status code is enough; the body is `.json()`, close enough."** Always assert specific fields of the body too — a status code can be right while the response content is subtly broken.
- **"Tests that depend on execution order are fine as long as they currently pass."** They're a latent fragility — reordering tests, running a subset, or parallelizing test execution (common in larger CI setups) can break them even though no application code changed.

## Summary

`TestClient` lets you test a FastAPI app without a real server; good tests check both success and failure paths, both status codes and content; shared mutable state across tests (as in this file) works today but is a known fragility worth fixing with fixtures as the suite grows.

## Next

[`04-serving-ml-models.md`](./04-serving-ml-models.md) — applying this same API-building and testing discipline to serve a trained model instead of inventory items.

## Practice

[`../Exercises/fastapi.md`](../Exercises/fastapi.md) — write a fixture-based version of `test_delete_item` that doesn't depend on test order, as a concrete exercise.
