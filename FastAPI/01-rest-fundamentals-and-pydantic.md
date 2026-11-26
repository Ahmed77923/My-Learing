# REST Fundamentals and Pydantic

**Status: repo-grounded**, from your own [`../fast/main.py`](../fast/main.py).

## Introduction

### What REST is, and why it exists

REST (Representational State Transfer) is a set of conventions for designing web APIs around **resources** (nouns — "an item") manipulated through a small, fixed set of **HTTP methods** (verbs — GET, POST, PUT, PATCH, DELETE). Before REST became standard, APIs varied wildly in how they exposed the same kind of operation, forcing every client to learn a bespoke convention per API. REST exists so that "how do I create a thing" and "how do I fetch a thing" are answered the same way across almost any well-designed API: `POST /items/` and `GET /items/{id}`.

## Prerequisites

Python functions, type hints.

## Core Concepts

### HTTP methods, mapped to your own endpoints

| Method | Your endpoint | Meaning |
|---|---|---|
| `GET` | `GET /items/{item_id}` | Read, no side effects — calling it twice changes nothing |
| `POST` | `POST /items/` | Create a new resource |
| `PUT` | `PUT /items/{item_id}` | Replace a resource entirely |
| `PATCH` | `PATCH /items/{item_id}/stock` | Partially update a resource |
| `DELETE` | `DELETE /items/{item_id}` | Remove a resource |

**Why `PUT` vs `PATCH` is a real distinction, not a style choice:** `fast/main.py`'s `update_item` (`PUT`) takes a *full* `ItemCreate` and replaces every field; `update_stock` (`PATCH`) takes only `{"quantity": int}` and changes just one field, adding it to the existing quantity rather than overwriting the whole item. Using `PUT` for a partial update would force a client to always resend every field just to change one, and omitting a field would (per REST convention) be interpreted as clearing it — which is exactly the kind of bug the PATCH/PUT split is designed to avoid.

### HTTP status codes, and why FastAPI chose them for you

```python
@app.post("/items/", response_model=Item)
async def create_item(item: ItemCreate):
    ...
    return new_item   # FastAPI returns this with status 200 by default
```

```python
raise HTTPException(status_code=404, detail="Item not found")
raise HTTPException(status_code=400, detail="Quantity must be greater than 0")
```

Both from `fast/main.py`. Status codes communicate *what kind* of result happened, machine-readably, without the caller having to parse response text:

```text
2xx → success        (200 OK is FastAPI's default for a successful response)
4xx → client's fault  (404 Not Found: the resource doesn't exist; 400 Bad Request: the input itself was invalid)
5xx → server's fault  (an unhandled exception — FastAPI returns 500 automatically if your code raises one)
```

`fast/main.py` uses `404` for "item not found" (a `GET`/`PUT`/`PATCH`/`DELETE` on an ID that doesn't exist) and `400` for "the request itself is invalid" (a stock update with `quantity <= 0`) — these are two genuinely different failure categories, and using the right code lets a well-behaved client distinguish "retry with a different ID" from "don't retry, fix your request body" automatically, without reading the error message.

### Pydantic models — validation as a side effect of typing

```python
class ItemCreate(BaseModel):
    name: str
    quantity: int = 0
    price: float
    category: str
    expiration: Optional[date] = None

class Item(ItemCreate):
    id: int
```

This is `fast/main.py` verbatim. A **Pydantic model** declares the expected shape of data with ordinary Python type hints — `name: str`, `quantity: int = 0` (with a default) — and FastAPI uses that declaration to automatically validate every incoming request body *before* your endpoint function is even called. Send `{"name": "X", "price": "not a number"}` and FastAPI rejects it with a `422 Unprocessable Entity` and a detailed error pointing at the `price` field, without a single line of manual validation code in `fast/main.py` itself.

`Item(ItemCreate)` — **inheriting** from `ItemCreate` — is a deliberate, meaningful design choice: the client-submitted shape (`ItemCreate`, no `id`) and the server's full stored shape (`Item`, with a server-generated `id`) are genuinely different contracts, and inheritance expresses "everything in `ItemCreate`, plus one more server-controlled field" precisely, instead of duplicating every field definition twice.

### `response_model` — validating what you send back, not just what you receive

```python
@app.get("/items/{item_id}", response_model=Item)
async def read_item(item_id: int):
```

`response_model=Item` does two things: it validates/filters the function's return value against the `Item` schema (so an accidental extra field on the internal object never leaks to the client), and it's what powers FastAPI's automatic OpenAPI documentation (the interactive `/docs` page) — the schema shown there is read directly from this declaration, not hand-written separately.

## Common Misconceptions

- **"REST just means 'a web API that returns JSON.'"** That's necessary but not sufficient — REST specifically means resource-oriented URLs and a consistent mapping of HTTP methods to operations, which is what makes an API predictable to a new client without reading custom documentation for every single endpoint.
- **"Pydantic validation is optional extra work FastAPI does."** It's load-bearing: every endpoint in `fast/main.py` gets request validation "for free" purely from the type hints on its Pydantic model parameters — no manual `if not isinstance(...)` checks anywhere in the file.
- **"PATCH and PUT are interchangeable as long as the server handles them the same way."** Even if your server *could* treat them identically, doing so breaks the convention clients (and tools, and other engineers) rely on — `fast/main.py` correctly keeps them semantically distinct.

## Summary

REST maps resources to URLs and operations to HTTP methods; status codes communicate the *category* of outcome; Pydantic models turn Python type hints into automatic request validation and response schemas.

## Next

[`02-building-the-api.md`](./02-building-the-api.md) — the rest of `fast/main.py`'s endpoints, including error handling patterns.

## Practice

[`../Exercises/fastapi.md`](../Exercises/fastapi.md).
