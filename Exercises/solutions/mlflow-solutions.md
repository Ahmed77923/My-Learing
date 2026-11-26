# MLflow / MLOps Exercise Solutions

Corresponds to [`../mlflow.md`](../mlflow.md).

## Beginner

**1–2.** Confirm in the MLflow UI (`mlflow ui --backend-store-uri sqlite:///mlflow/mlruns.db`) that your run appears under the correct experiment with the exact params/metrics you logged — if the UI looks empty, re-check that its `--backend-store-uri` matches `mlflow.get_tracking_uri()` exactly, per [`../../MLOps/02-experiment-tracking-with-mlflow.md`](../../MLOps/02-experiment-tracking-with-mlflow.md)'s debugging note.

**3.**
```text
# requirements.txt (repository root)
fastapi
uvicorn
pytest
httpx
```
Run `pip install -r requirements.txt` in a fresh virtual environment and confirm it succeeds with no errors — this is the exact fix [`../../MLOps/01-ci-cd-for-ml.md`](../../MLOps/01-ci-cd-for-ml.md) identifies as missing.

## Intermediate

**4.**
```python
import mlflow
runs = mlflow.search_runs(experiment_names=["your_experiment"], order_by=["metrics.accuracy DESC"])
best_run_id = runs.iloc[0]["run_id"]
```

**5.**
```python
from mlflow import MlflowClient
client = MlflowClient()
model_info = mlflow.sklearn.log_model(model, name="model", registered_model_name="my_model", run_id=best_run_id)
client.set_registered_model_alias("my_model", "champion", model_info.registered_model_version)

# fresh script:
loaded = mlflow.sklearn.load_model("models:/my_model@champion")
```

**6.** Combine `ci.yaml`'s test job and `cd.yml`'s build/push job into one workflow file with two sequential jobs (`build-and-run` declaring `needs: test`), or use a `workflow_run` trigger on `cd.yml` keyed to `ci.yaml`'s completion with a success conclusion check.

## Advanced

**7.** Train a 4th model, register it as a new version of the same registered model name, then `client.set_registered_model_alias("my_model", "champion", new_version)` — rerun the exact same loading script from exercise 5 with zero code changes and confirm `loaded.predict(...)` now reflects the new model's behavior.

**8.**
```python
with mlflow.start_run(run_name="search_parent"):
    for lr in [0.001, 0.01]:
        for batch_size in [16, 32]:
            with mlflow.start_run(run_name=f"lr={lr}_bs={batch_size}", nested=True):
                mlflow.log_params({"lr": lr, "batch_size": batch_size})
                mlflow.log_metric("score", your_training_function(lr, batch_size))
```
Then `mlflow.search_runs(...)` filtered to child runs, sorted by `metrics.score`.

**9.** Combine [`../../FastAPI/04-serving-ml-models.md`](../../FastAPI/04-serving-ml-models.md)'s endpoint pattern with `mlflow.pytorch.load_model("models:/resnet18-cifar10@champion")` at startup instead of `torch.load(CHECKPOINT_PATH)`.
