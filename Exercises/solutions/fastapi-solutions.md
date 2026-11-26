# FastAPI Exercise Solutions

Corresponds to [`../fastapi.md`](../fastapi.md).

## Beginner

**1–2.** No single "answer" — the deliverable is the understanding. For #2, e.g. `test_update_stock_zero` fails only if `update_stock`'s `if stock_update.quantity <= 0:` check is removed or weakened to `< 0`.

**3.**
```python
@app.get("/items/", response_model=List[Item])
async def list_items():
    return items
```

## Intermediate

**4.**
```python
# Test FIRST:
def test_low_stock():
    response = client.get("/items/low-stock?threshold=100")
    assert response.status_code == 200
    assert all(item["quantity"] < 100 for item in response.json())

# Then implement:
@app.get("/items/low-stock", response_model=List[Item])
async def get_low_stock_items(threshold: int = 5):
    return [item for item in items if item.quantity < threshold]
```

**5.**
```python
@app.delete("/items/")
async def delete_all_items():
    items.clear()
    return {"message": "All items deleted"}

def test_delete_all():
    client.post("/items/", json={"name": "A", "quantity": 1, "price": 1.0, "category": "X"})
    client.delete("/items/")
    assert client.get("/items/").json() == []
```

**6.**
```python
import pytest

@pytest.fixture
def created_item():
    response = client.post("/items/", json={"name": "Delete Me", "quantity": 5, "price": 10, "category": "Test"})
    return response.json()

def test_delete_item(created_item):
    response = client.delete(f"/items/{created_item['id']}")
    assert response.status_code == 200
    assert client.get(f"/items/{created_item['id']}").status_code == 404
```

## Advanced

**7–9.** Follow [`../../FastAPI/04-serving-ml-models.md`](../../FastAPI/04-serving-ml-models.md)'s exact `predict_endpoint` pattern for #7; for #8, assert only `len(results) == 5` and `all(0 <= r["confidence"] <= 1 for r in results)`, never the specific predicted label; for #9, use [`../../Docker/04-containerizing-python-fastapi-and-ml.md`](../../Docker/04-containerizing-python-fastapi-and-ml.md)'s Dockerfile with `-v ".../artifacts:/app/artifacts:ro"` and verify with `curl -X POST .../predict -F file=@test.png` from the host.
