# FastAPI

See [`README.md`](./README.md) for the full overview.

## Theory

- [`01-rest-fundamentals-and-pydantic.md`](./01-rest-fundamentals-and-pydantic.md)
- [`02-building-the-api.md`](./02-building-the-api.md)
- [`03-testing-with-pytest.md`](./03-testing-with-pytest.md)
- [`04-serving-ml-models.md`](./04-serving-ml-models.md)

## Practical Implementation

- [`fastapi_basics.ipynb`](./fastapi_basics.ipynb) — path/query params, Pydantic validation, a
  custom exception handler (and the real FastAPI middleware-stack-caching gotcha you hit along
  the way), all tested with `TestClient`.
- [`ml_prediction_api.ipynb`](./ml_prediction_api.ipynb) — a RandomForest trained on
  `sklearn.datasets.load_iris()`, served behind a `/predict` endpoint with a Pydantic input/output
  schema, plus malformed-input error handling.
- [`projects/rag_api_project.ipynb`](./projects/rag_api_project.ipynb) — a small self-contained
  TF-IDF search engine exposed as a `/search` endpoint (API integration with retrieval — see
  [`../RAG/docs.md`](../RAG/docs.md) for the full RAG build this is inspired by).
- [`testing_with_pytest.ipynb`](./testing_with_pytest.ipynb) — pytest fixtures and error-path
  testing for FastAPI endpoints, covering `03-testing-with-pytest.md` directly.
- [`projects/rag_search_api.ipynb`](./projects/rag_search_api.ipynb) — a second, independently
  built retrieval-API project (ranked results with source citations) — kept alongside
  `rag_api_project.ipynb` rather than merged, since both are real and take slightly different
  angles on the same idea.

## The original inventory API, copied in

[`fast/main.py`](../fast/main.py) (and its test suite) is your original work and stays untouched
there. Two faithful copies live in this folder (made independently, both kept rather than treated
as a conflict): [`app/main.py`](./app/main.py) + [`app/test_main.py`](./app/test_main.py) (import
path adjusted, verified with `pytest app/test_main.py` — 12 passed), and
[`original_inventory_api.py`](./original_inventory_api.py) +
[`original_test_items.py`](./original_test_items.py) at the folder root.

## Docker deployment

[`app/Dockerfile`](./app/Dockerfile) containerizes `app/main.py`. Build and run it:

```bash
cd FastAPI/app
docker build -t fastapi-inventory-demo .
docker run -d --name inventory-api -p 8000:8000 fastapi-inventory-demo
curl http://localhost:8000/
curl http://localhost:8000/items/1
docker stop inventory-api && docker rm inventory-api
```

This was built and run for real while writing this folder (image built, container started,
`GET /` and `GET /items/1` both returned `200` with the expected JSON, then torn down) — see
[`../Docker/docs.md`](../Docker/docs.md) for the general container patterns this follows.

## Cross-subject capstone

[`../MLOps/projects/rag_service_capstone.ipynb`](../MLOps/projects/rag_service_capstone.ipynb) wraps a
small RAG pipeline behind a `/ask` endpoint using this same `TestClient` testing pattern, with every
served request logged as an MLflow run — a worked example of FastAPI as the delivery layer between a
retrieval system and an observability pipeline.

## Exercises

[`../Exercises/fastapi.md`](../Exercises/fastapi.md) /
[`../Exercises/solutions/fastapi-solutions.md`](../Exercises/solutions/fastapi-solutions.md). Each
notebook above also has its own in-notebook `Exercises`/`Challenge` sections.
