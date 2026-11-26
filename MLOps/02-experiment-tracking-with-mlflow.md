# Experiment Tracking with MLflow

**Status: repo-grounded.** Your own [`../mlflow/mlflow_master_learning_notebook.ipynb`](../mlflow/mlflow_master_learning_notebook.ipynb) is a genuinely thorough 68-cell reference you already built, and [`../ResNet18/train.py`](../ResNet18/train.py) is a real training script that uses MLflow for exactly the purpose this file describes. This document organizes and explains that material; it doesn't replace reading your own notebook.

## Introduction

### Why experiment tracking exists

Training a model isn't a single event — it's dozens of runs with different hyperparameters, data splits, and code versions, and without discipline you lose track of which run produced which result, and why. MLflow exists to make every run of a training script automatically produce a durable, queryable, comparable record: what configuration was used, what the result was, and what artifacts (model files, plots) came out of it.

## Prerequisites

A trained model to track — any model from [`../Machine-Learning/`](../Machine-Learning/README.md) or [`../Deep Learning/`](../Deep%20Learning/README.md) works.

## Core Concepts

### The mental model

```text
ML Project
    │
    ▼
Experiment ("CIFAR10-ResNet18-Transfer-Learning" in your ResNet18/train.py)
    │
    ├── Run 1 ──┬── Params   (learning_rate, batch_size, architecture, ...)
    ├── Run 2   ├── Metrics  (train_loss, validation_accuracy, ...)
    └── Run 3   ├── Tags     (free-form metadata: dataset, model_name, ...)
               ├── Artifacts (confusion_matrix.png, checkpoint.pth, ...)
               └── Model     (a packaged, loadable MLflow Model)

Run / Model
    │
    ▼
Model Registry
    │
    ├── Registered Model ("mlflow_master_diabetes_model")
    │      ├── Version 1
    │      ├── Version 2
    │      └── Version 3
    │
    └── Alias: champion → points at one specific version
```

This is the diagram from your own notebook, cell 1. Keep these definitions precise — they're easy to blur together:

| Term | Meaning |
|---|---|
| **Experiment** | A named container grouping related runs |
| **Run** | One execution of a training/evaluation process |
| **Parameter** | A configuration/input that affects the run (doesn't change during it) |
| **Metric** | A measured result — can be logged multiple times over steps/epochs |
| **Tag** | Free-form key/value metadata, not performance |
| **Artifact** | A file produced by the run (plot, model file, JSON report) |
| **Registered Model** | A named, versioned entity in the Model Registry |
| **Alias** | A mutable pointer from a name (e.g. `champion`) to one specific model version |

### Tracking URI and the backend store

```python
DB_PATH = PROJECT_DIR / "mlruns.db"
mlflow.set_tracking_uri(f"sqlite:///{DB_PATH}")
```

Everything MLflow records — run metadata, params, metrics, tags — is written to the **backend store**, here a local SQLite file (`mlflow/mlruns.db` and `ResNet18/mlflow.db` in your repo are exactly these). Large files (model weights, plots) go to a separate **artifact store** instead — by default a local directory, but in a team setting this would be S3/GCS/Azure Blob. The split exists because metadata needs fast, queryable, transactional storage (a database), while artifacts are large binary blobs better served by object storage.

**Why "the UI is empty" is almost always this:** your own notebook flags this explicitly — if `mlflow ui` is pointed at a different database file than the one your script just wrote to, you'll see an empty UI even though the run genuinely succeeded. Always confirm `mlflow.get_tracking_uri()` matches the `--backend-store-uri` you start the UI/server with.

### Logging a run — the real code

```python
with mlflow.start_run(run_name="resnet18-feature-extraction"):
    mlflow.log_params({
        "architecture": "ResNet18", "pretrained": True,
        "training_strategy": "feature_extraction", "optimizer": "Adam",
        "learning_rate": LEARNING_RATE, "batch_size": BATCH_SIZE,
    })

    for epoch in range(1, NUM_EPOCHS + 1):
        # ... train, evaluate ...
        mlflow.log_metrics({
            "train_loss": train_loss, "train_accuracy": train_acc,
            "validation_loss": val_loss, "validation_accuracy": val_acc,
        }, step=epoch)

    mlflow.log_metric("best_epoch", best_epoch)
    mlflow.pytorch.log_model(model, name="model")
    mlflow.log_artifact(str(CHECKPOINT_PATH))
```

This is `ResNet18/train.py`, trimmed. The `with mlflow.start_run():` context manager automatically ends the run (even on an exception) — this matters because an MLflow run left open by a crashed script can cause the *next* script's `mlflow.start_run()` call to behave unexpectedly if you're not careful, which is why your simpler `mlflow/mlflow.ipynb` demo calls `mlflow.end_run()` defensively before starting a new one.

`step=epoch` on `log_metric`/`log_metrics` is what turns a metric into a **time series** — without it, you'd only ever have the single latest value, losing the ability to plot a loss curve over training.

### Model logging and signatures

```python
from mlflow.models import infer_signature

signature = infer_signature(X_test, predictions)
model_info = mlflow.sklearn.log_model(model, name="model", signature=signature)
```

Logging a model with `mlflow.<flavor>.log_model(...)` (there's a flavor per framework — `mlflow.sklearn`, `mlflow.pytorch`) saves more than just the weights: it packages the model with enough metadata (library versions, a loading recipe, and — if provided — a **signature**, the expected input/output schema) that `mlflow.<flavor>.load_model(uri)` can reconstruct a working model from scratch, in a different environment, without you having to remember what class or preprocessing it needs. The signature specifically lets a serving layer validate incoming requests against the schema the model was actually trained to expect, catching a malformed request before it ever reaches the model.

### Searching and comparing runs

```python
runs = mlflow.search_runs(
    experiment_names=["mlflow_master_experiment"],
    filter_string="metrics.rmse < 50",
    order_by=["metrics.rmse ASC"],
)
```

`search_runs` returns a pandas DataFrame — this is deliberate: it means every tool you already know for filtering/sorting/plotting tabular data (from [`../Machine-Learning/`](../Machine-Learning/README.md) or [`../Data-Analysis/`](../Data-Analysis/README.md)) works directly on your experiment history. `filter_string` supports a small query language over params/metrics/tags (`"metrics.accuracy > 0.7"`, `"params.model = 'random_forest'"`).

### The Model Registry, and nested runs for tuning

A **nested run** (`mlflow.start_run(nested=True)` inside an already-open run) groups many trial runs under one parent — exactly the shape of a hyperparameter search, where you want each `(learning_rate, batch_size)` combination logged as its own run, but still organized under one parent representing "the search" as a whole.

```python
with mlflow.start_run(run_name="hyperparameter_search_parent"):
    for lr in learning_rates:
        for batch_size in batch_sizes:
            with mlflow.start_run(run_name=f"lr={lr}_batch={batch_size}", nested=True):
                # ... train one trial, log its params/metrics ...
```

Once you've found the best run, **registering** it creates a versioned entry in the Model Registry:

```python
model_info = mlflow.sklearn.log_model(
    model, name="model", signature=signature,
    registered_model_name="mlflow_master_diabetes_model",
)
```

### Aliases, not Stages — and why this matters for your own notebook

Older MLflow tutorials (including, by your own notebook's own account, the crash-course material it was built from) use **Stages** (`Staging`, `Production`, `Archived`) via `transition_model_version_stage(...)`. Your notebook correctly flags that **this is deprecated** in current MLflow and teaches the modern replacement instead: **aliases**.

```python
client.set_registered_model_alias("mlflow_master_diabetes_model", "champion", "3")
champion_model = mlflow.sklearn.load_model("models:/mlflow_master_diabetes_model@champion")
```

```text
models:/<name>/<version>   → pinned to one specific, immutable version   (reproducible, never changes)
models:/<name>@<alias>     → a mutable pointer                            (application code never changes;
                                                                              re-pointing the alias is enough)
```

**Why this is the right abstraction for production code:** application code should reference `@champion`, not a hardcoded version number — promoting a new model to production then becomes "move the alias," not "find and edit every place that referenced `v7` and change it to `v8`."

### Local vs. team/production architecture

```text
Local (what mlflow/mlflow.ipynb and ResNet18/train.py both use today):

    Python / Notebook
          │
          ├────► SQLite backend (mlruns.db)
          └────► local artifact storage
                       ▲
                       │
                   MLflow UI


Team / production (what this would need to become for multiple people to share results):

    Training Jobs → MLflow Python SDK → MLflow Tracking Server
                                            /              \
                                     PostgreSQL          S3 / MinIO
                                     (metadata)          (artifacts)
                                            \              /
                                             Model Registry
                                                   │
                                              alias: champion
                                                   │
                                            FastAPI service → /predict
```

The right half of that diagram — a trained model served through a FastAPI endpoint — is exactly [`03-model-deployment-and-monitoring.md`](./03-model-deployment-and-monitoring.md) and [`../FastAPI/04-serving-ml-models.md`](../FastAPI/04-serving-ml-models.md).

## Common Misconceptions

- **"MLflow Tracking and the Model Registry answer the same question."** Tracking answers "what happened during training"; the Registry answers "which model version are we actually managing/deploying." A model can be fully tracked and never registered, or registered from a run that's no longer the best one tracked.
- **"Logging a model is the same as logging a checkpoint file."** `mlflow.<flavor>.log_model` saves a loadable, environment-reconstructable package (your `ResNet18/train.py` does *both* — `mlflow.pytorch.log_model(...)` for the MLflow-native path, and `mlflow.log_artifact(str(CHECKPOINT_PATH))` for the raw `.pth` file — intentionally redundant, for two different consumption patterns).
- **"Stages still make sense to learn."** Only as "historical context you may see in old tutorials" — your own notebook's section 33 says exactly this: don't build a new project around Stages.

## Summary

MLflow Tracking records every run's configuration, results, and artifacts; the Model Registry versions and names models for deployment; aliases are the modern, mutable pointer mechanism that replaces the deprecated Stages system.

## Next

[`03-model-deployment-and-monitoring.md`](./03-model-deployment-and-monitoring.md).

## Practice

[`../Exercises/mlflow.md`](../Exercises/mlflow.md). Project: [`../Projects/04-mlflow-experiment-tracking.md`](../Projects/04-mlflow-experiment-tracking.md).
