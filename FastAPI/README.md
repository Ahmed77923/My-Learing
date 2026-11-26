# FastAPI

Practical notebooks + full index: [`docs.md`](./docs.md).

**Status: repo-grounded.** Your own [`../fast/main.py`](../fast/main.py) is a complete, working CRUD REST API, and [`../fast/test/test_items.py`](../fast/test/test_items.py) is a genuinely thorough pytest suite for it (14 tests covering every endpoint and its error paths).

## What's here

| File | Covers | Grounded in |
|---|---|---|
| [`01-rest-fundamentals-and-pydantic.md`](./01-rest-fundamentals-and-pydantic.md) | REST principles, HTTP methods/status codes, Pydantic models and validation | `../fast/main.py`'s `StockUpdate`, `ItemCreate`, `Item` models |
| [`02-building-the-api.md`](./02-building-the-api.md) | Path operations, request/response models, error handling | `../fast/main.py`'s full CRUD endpoint set |
| [`03-testing-with-pytest.md`](./03-testing-with-pytest.md) | `TestClient`, writing endpoint tests, testing error paths | `../fast/test/test_items.py` |
| [`04-serving-ml-models.md`](./04-serving-ml-models.md) | Wrapping a trained model behind an API instead of a Streamlit page | `../ResNet18/app.py`, `../Sourse/app.py`, connects to `../MLOps/03-model-deployment-and-monitoring.md` |

Your original project, unchanged: [`../fast/`](../fast/README.md).

## Prerequisites

Python functions, type hints, decorators. See [`../00_Roadmap/prerequisite-map.md`](../00_Roadmap/prerequisite-map.md).

## Practice

[`../Exercises/fastapi.md`](../Exercises/fastapi.md). Project: [`../Projects/05-fastapi-inventory-service.md`](../Projects/05-fastapi-inventory-service.md).
