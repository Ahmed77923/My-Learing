# Building the API

**Status: repo-grounded**, from your own [`../fast/main.py`](../fast/main.py).

## Introduction

[`01-rest-fundamentals-and-pydantic.md`](./01-rest-fundamentals-and-pydantic.md) covered the concepts; this file walks the actual implementation, end to end, as a complete worked example of a CRUD (Create, Read, Update, Delete) API.

## Prerequisites

[`01-rest-fundamentals-and-pydantic.md`](./01-rest-fundamentals-and-pydantic.md).

## Core Concepts

### The app instance and in-memory store

```python
app = FastAPI(
    title="My FastAPI Application",
    description="This is a sample FastAPI application.",
    version="1.0.0",
)

items: List[Item] = [
    Item(id=1, name="Item 1", quantity=10, price=9.99, category="Category A", expiration=None)
]
```

`fast/main.py` stores data in a plain Python list — fine for learning and for the test suite, but worth naming explicitly: this means all data is lost on restart, and would break under concurrent requests from multiple processes (no real database, no locking). [`../MLOps/03-model-deployment-and-monitoring.md`](../MLOps/03-model-deployment-and-monitoring.md) and [`../SQL/README.md`](../SQL/README.md) are exactly what you'd reach for to make this durable and concurrency-safe in a real deployment.

### Path operations — decorators that register routes

```python
@app.get("/")
async def root():
    return {"message": "Welcome to my FastAPI application"}
```

`@app.get("/")` is a **decorator** that registers `root` as the function to call when a `GET` request hits `/`. `async def` lets FastAPI run this function without blocking the entire server on it — for an endpoint doing no actual I/O (like this one), `async` isn't strictly necessary, but it's the right default once an endpoint might call a database or an external API, since blocking I/O in a synchronous function would stall the whole event loop for every other concurrent request.

### Server-generated IDs — a subtle but important pattern

```python
@app.post("/items/", response_model=Item)
async def create_item(item: ItemCreate):
    new_id = max([existing_item.id for existing_item in items], default=0) + 1
    new_item = Item(id=new_id, **item.model_dump())
    items.append(new_item)
    return new_item
```

The client sends an `ItemCreate` (no `id` field at all — see [`01`](./01-rest-fundamentals-and-pydantic.md#pydantic-models--validation-as-a-side-effect-of-typing)); the server computes the next `id` itself. This is deliberate: letting a client choose its own ID would allow it to overwrite or collide with another client's resource. `item.model_dump()` converts the Pydantic model back into a plain dict so its fields can be spread (`**`) into the new `Item`, adding the server-generated `id` on top.

`default=0` in the `max(...)` call matters more than it looks: without it, `max([])` on an empty list raises a `ValueError` — the very first item ever created would crash the endpoint. This is exactly the kind of edge case a test suite ([`03-testing-with-pytest.md`](./03-testing-with-pytest.md)) exists to catch before it reaches production.

### The find-or-404 pattern

```python
@app.get("/items/{item_id}", response_model=Item)
async def read_item(item_id: int):
    for item in items:
        if item.id == item_id:
            return item
    raise HTTPException(status_code=404, detail="Item not found")
```

This exact shape — loop looking for a match, `raise HTTPException(404, ...)` if the loop finishes without finding one — repeats across `read_item`, `update_item`, `update_stock`, and `delete_item` in `fast/main.py`. It's worth recognizing as a named pattern because it generalizes directly to a real database lookup: `item = db.query(...).filter(id=item_id).first(); if item is None: raise HTTPException(404, ...)`. The in-memory version and the database version share the exact same *shape* of logic.

### Validating business rules, not just shapes

```python
@app.patch("/items/{item_id}/stock", response_model=Item)
async def update_stock(item_id: int, stock_update: StockUpdate):
    if stock_update.quantity <= 0:
        raise HTTPException(status_code=400, detail="Quantity must be greater than 0")
    for item in items:
        if item.id == item_id:
            item.quantity += stock_update.quantity
            return item
    raise HTTPException(status_code=404, detail="Item not found")
```

Pydantic's `StockUpdate(BaseModel): quantity: int` already guarantees the field is *present and an integer* — but it says nothing about whether `0` or a negative number is a sensible stock adjustment. That's a **business rule**, not a type/shape rule, and it has to be checked explicitly inside the endpoint, with the right status code (`400`, since the request itself is semantically invalid, not just "not found"). This is a good general principle: Pydantic validates *shape*, your endpoint code validates *meaning*.

### Updating vs. patching, side by side

```python
@app.put("/items/{item_id}", response_model=Item)
async def update_item(item_id: int, updated_item: ItemCreate):
    for index, item in enumerate(items):
        if item.id == item_id:
            new_item = Item(id=item_id, **updated_item.model_dump())
            items[index] = new_item
            return new_item
    raise HTTPException(status_code=404, detail="Item not found")
```

Notice `update_item` builds an entirely new `Item` from the submitted `ItemCreate`, keeping only the original `id` — every other field is fully replaced, even if the client "forgot" to include a field it had before (it would revert to `ItemCreate`'s default or fail validation if there's no default). Compare this to `update_stock`'s targeted `item.quantity += ...` on the *existing* object. This contrast is the clearest possible illustration of the `PUT`-replaces vs. `PATCH`-modifies distinction from [`01`](./01-rest-fundamentals-and-pydantic.md).

## Technical Details — automatic interactive documentation

Run `fast/main.py` with `uvicorn fast.main:app --reload` and visit `/docs`: FastAPI generates a fully interactive API explorer (Swagger UI) directly from your path operations and Pydantic models — every field, every status code, every example — with zero additional documentation code. This is a direct, visible payoff of declaring types and models properly instead of handling raw dicts: the documentation isn't separately maintained, it *is* the code.

## Common Misconceptions

- **"Testing the business-rule check (`quantity <= 0`) is the same as testing the type check."** They're different failure modes: Pydantic rejects `"abc"` for `quantity` before your function body even runs; your own `if` statement rejects `0` or `-5` *inside* the function body. Both need separate tests (see [`03-testing-with-pytest.md`](./03-testing-with-pytest.md)).
- **"`async def` makes every endpoint automatically faster."** It only helps when the endpoint actually awaits I/O; for pure in-memory logic like `fast/main.py`'s, it's harmless but doesn't add speed by itself.
- **"A 404 should be returned any time something is wrong."** `fast/main.py` deliberately separates "not found" (404) from "bad input" (400) — collapsing both into one status code would make the API much harder for a client to handle correctly.

## Next

[`03-testing-with-pytest.md`](./03-testing-with-pytest.md) — the test suite that verifies every behavior described above.

## Practice

[`../Exercises/fastapi.md`](../Exercises/fastapi.md). Project: [`../Projects/05-fastapi-inventory-service.md`](../Projects/05-fastapi-inventory-service.md).
