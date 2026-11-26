# FastAPI Exercises

Solutions: [`solutions/fastapi-solutions.md`](./solutions/fastapi-solutions.md).

## Beginner

1. Run `../fast/main.py` with `uvicorn` and use `curl` (or the `/docs` UI) to manually exercise every endpoint at least once.
2. Run `../fast/test/test_items.py` and read every test's assertion — for each one, explain in a comment what specifically would have to go wrong in `main.py` for that assertion to fail.
3. Add a new `GET /items/` endpoint that returns ALL items (no filtering), with a correct `response_model`.

## Intermediate

4. Implement the `GET /items/low-stock` endpoint from [`../Projects/05-fastapi-inventory-service.md`](../Projects/05-fastapi-inventory-service.md), writing its tests FIRST, before the implementation.
5. Add a `DELETE /items/` endpoint that deletes ALL items at once, and write a test that creates several items, deletes them all, and confirms `GET /items/` (from exercise 3) returns an empty list afterward.
6. Rewrite `test_delete_item` using a pytest fixture so it no longer depends on test execution order, per [`../FastAPI/03-testing-with-pytest.md`](../FastAPI/03-testing-with-pytest.md)'s flagged fragility.

## Advanced

7. Wrap `../ResNet18/app.py`'s model-loading and prediction logic in a FastAPI `/predict` endpoint, following [`../FastAPI/04-serving-ml-models.md`](../FastAPI/04-serving-ml-models.md) exactly, including a `response_model` for the prediction output.
8. Write a `TestClient` test for your new `/predict` endpoint that checks the response shape and that confidence values are valid probabilities — without asserting on the SPECIFIC predicted class (an API-contract test, not a model-correctness test, per that same file's distinction).
9. Containerize the resulting service using [`../Docker/04-containerizing-python-fastapi-and-ml.md`](../Docker/04-containerizing-python-fastapi-and-ml.md), bind-mounting the model checkpoint rather than baking it into the image, and verify it with `curl` from outside the container.
