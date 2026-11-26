# Project 4: MLflow Experiment Tracking End-to-End

**Status: built on your own real code** — [`../mlflow/mlflow_master_learning_notebook.ipynb`](../mlflow/mlflow_master_learning_notebook.ipynb), [`../ResNet18/train.py`](../ResNet18/train.py).

## Problem Statement

Take a model from "trained once, locally" to "tracked, comparable across runs, registered, and loadable by a stable alias" — the complete MLflow workflow from your own master notebook's cell 30 end-to-end template.

## Architecture

```text
Training script → mlflow.start_run() → log_params/log_metrics per epoch → log_model with
signature → (compare runs via search_runs) → register the best run's model →
set_registered_model_alias("champion", best_version) → downstream code loads
models:/name@champion, never a hardcoded path or version
```

## Tools

MLflow, scikit-learn or PyTorch (either works — the registry/alias mechanics are identical).

## Implementation Steps

1. Read [`../MLOps/02-experiment-tracking-with-mlflow.md`](../MLOps/02-experiment-tracking-with-mlflow.md) in full, and re-run your own `../mlflow/mlflow_master_learning_notebook.ipynb` cell by cell if you haven't recently.
2. Train at least 3 variants of a model (e.g. `Sourse/DataCampTask.py`'s logistic regression at 3 different `C` values, or `ResNet18/train.py` with the 3 fine-tuning strategies from [Project 1](./01-cv-resnet18-cifar10.md)) — each as a separate, clearly-named MLflow run.
3. Use `mlflow.search_runs(...)` to programmatically find the best run by your chosen metric — don't just eyeball the UI.
4. Register that best run's model under a chosen name, and set a `champion` alias pointing at it.
5. Write a short script that loads the model purely via `models:/<name>@champion` — confirm it works with no reference anywhere to a specific version number or local file path.
6. Simulate a "new model is better" scenario: train one more variant, register it as a new version, and re-point `champion` to it — confirm your step-5 script picks up the new model with zero code changes.

## Code

Your own `../mlflow/mlflow_master_learning_notebook.ipynb` already contains every piece of code needed (cells 17, 20, 30) — the project here is assembling them into one coherent script/notebook of your own, applied to a model of your choosing, and personally running the alias re-pointing scenario in step 6, which the master notebook demonstrates conceptually but you should verify yourself end to end.

## Testing

```text
- Confirm mlflow.get_tracking_uri() matches whatever URI you start `mlflow ui`/`mlflow server`
  with — this is YOUR MLOps/01-ci-cd-for-ml.md-style "verify before assuming it's broken" check
- Confirm the champion alias genuinely re-points (query it before and after step 6, and print
  the version number both times)
```

## Common Errors

- Comparing runs by eyeballing the UI instead of `search_runs(order_by=...)` — error-prone and doesn't scale past a handful of runs.
- Forgetting `mlflow.end_run()` after a crashed cell, leaving a run open and causing the next `start_run()` call to behave unexpectedly (this is why your own simpler `mlflow/mlflow.ipynb` calls it defensively).

## Improvements to Try

- Wire this into `../FastAPI/04-serving-ml-models.md`'s pattern — have the FastAPI service load via `@champion` at startup instead of a hardcoded checkpoint path.
- Fix the two gaps [`../MLOps/01-ci-cd-for-ml.md`](../MLOps/01-ci-cd-for-ml.md) identified in your own `../CI/CD/` files (missing root `requirements.txt`, CD not gated on CI) as a complementary exercise.

## What I Learned / What I'd Improve

> Fill this in after completing the project — specifically: what would break in a real team setting if two people both tried to register a model under the same name at the same time, and how would you prevent it?
