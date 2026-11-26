# MLOps

See [`README.md`](./README.md) for the full overview.

## Theory

- [`01-ci-cd-for-ml.md`](./01-ci-cd-for-ml.md)
- [`02-experiment-tracking-with-mlflow.md`](./02-experiment-tracking-with-mlflow.md)
- [`03-model-deployment-and-monitoring.md`](./03-model-deployment-and-monitoring.md)

## Practical Implementation — new, executed this session

- [`model_deployment_and_monitoring.ipynb`](./model_deployment_and_monitoring.ipynb) — train and log
  a model with MLflow, load it back as a `pyfunc` the way a server would, register it and promote it
  with a `@champion` alias, then simulate production monitoring and feature drift. Uses its own local
  `mlruns_demo.db`, separate from `../mlflow/mlruns.db`.
- [`projects/ci_gated_model_promotion.ipynb`](./projects/ci_gated_model_promotion.ipynb) — a
  promotion gate that only registers a new model version when your real
  [`../fast/test/test_items.py`](../fast/test/test_items.py) suite passes **and** the candidate beats
  the current champion on accuracy; demonstrates both the promoted and the blocked case.

## Practical Implementation — copied from your original work

Per repo policy, the originals never move; these are faithful copies with an intro cell added.

- [`mlflow_tracking_demo.ipynb`](./mlflow_tracking_demo.ipynb) ← [`../mlflow/mlflow.ipynb`](../mlflow/mlflow.ipynb).
  **Re-executed in this session** against its own fresh, isolated `MLOps/mlruns.db` (never touches
  `../mlflow/mlruns.db`). Three real bugs from the original were found and fixed along the way: (1)
  it ran with a working directory resolved to `../mlflow/`, so it was writing new runs into your real
  tracking history and inheriting a stale Windows-origin artifact path baked into that old db — now
  scoped correctly to this folder; (2) `mlflow.sklearn.log_model` needs `skops_trusted_types` on
  newer MLflow versions to load tree-based models — added; (3) the final cell's `run` variable got
  silently overwritten by an intervening `for run in runs:` loop, so the model-version lookup always
  came up empty — fixed by capturing the real run id under its own name. All 0 errors now.
- [`mlflow_master_reference.ipynb`](./mlflow_master_reference.ipynb) ← [`../mlflow/mlflow_master_learning_notebook.ipynb`](../mlflow/mlflow_master_learning_notebook.ipynb) (68 cells, Tracking through Model Registry).
  **Not re-executed** — outputs preserved from your real original runs, since re-running would
  duplicate runs/artifacts in `../mlflow/mlruns/`.

## Cross-subject capstone

[`rag_service_capstone.ipynb`](./projects/rag_service_capstone.ipynb) — a worked example chaining
three subjects together: a condensed version of [`../RAG/`](../RAG/docs.md)'s from-scratch retrieval +
extractive-answer pipeline, served behind a FastAPI `/ask` endpoint the same way
[`../FastAPI/`](../FastAPI/docs.md) tests its endpoints, with every served query logged as its own
MLflow run in a local, self-contained `rag_capstone_mlruns.db`.

## Exercises

[`../Exercises/mlflow.md`](../Exercises/mlflow.md) /
[`../Exercises/solutions/mlflow-solutions.md`](../Exercises/solutions/mlflow-solutions.md). Project:
[`../Projects/04-mlflow-experiment-tracking.md`](../Projects/04-mlflow-experiment-tracking.md).

## Related original work (untouched)

[`../mlflow/`](../mlflow/README.md), [`../CI/`](../CI/README.md).
