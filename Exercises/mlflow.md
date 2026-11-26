# MLflow / MLOps Exercises

Solutions: [`solutions/mlflow-solutions.md`](./solutions/mlflow-solutions.md).

## Beginner

1. Run `../mlflow/mlflow.ipynb` end to end, then open the MLflow UI and find the run you just created — report its run ID and the metrics it logged.
2. Log a new run with 3 parameters and 2 metrics of your own choosing (any toy computation), and confirm they appear correctly in the UI.
3. Find and fix the gap [`../MLOps/01-ci-cd-for-ml.md`](../MLOps/01-ci-cd-for-ml.md) identifies in `../CI/CD/ci.yaml` (missing root `requirements.txt`) — create the file and confirm `pip install -r requirements.txt` succeeds locally.

## Intermediate

4. Train 3 variants of a model (any dataset), log each as a separate run, and use `mlflow.search_runs()` to programmatically find the best one by your chosen metric — don't use the UI for this step.
5. Register the best run's model, then set a `champion` alias pointing to it, then load it purely via `models:/<name>@champion` in a fresh script with no other reference to the model.
6. Fix `../CI/CD/cd.yml`'s second gap: make it only run after `ci.yaml` passes (research `workflow_run` triggers or combine both into one workflow with sequential jobs).

## Advanced

7. Simulate a full "promote a new model" scenario: train a 4th, better variant, register it as a new version, re-point `champion` to it, and confirm a script using `@champion` picks up the new model with zero code changes.
8. Build nested runs for a small hyperparameter search (at least 2 hyperparameters, 2 values each — 4 child runs under 1 parent), and use `mlflow.search_runs()` to find the single best child run across the whole search.
9. Containerize an MLflow-tracked model's inference logic behind a FastAPI endpoint (per [`../FastAPI/04-serving-ml-models.md`](../FastAPI/04-serving-ml-models.md)), loading the model via its registry alias at startup rather than a hardcoded checkpoint path.
