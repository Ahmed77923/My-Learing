# Model Deployment and Monitoring

## Introduction

A tracked, registered model ([`02-experiment-tracking-with-mlflow.md`](./02-experiment-tracking-with-mlflow.md)) that no one can actually query isn't delivering any value yet. **Deployment** is making a model reachable (an API endpoint, a UI); **monitoring** is knowing, after deployment, whether it's still behaving correctly on real-world input — which can silently drift away from what it saw during training.

## Prerequisites

[`02-experiment-tracking-with-mlflow.md`](./02-experiment-tracking-with-mlflow.md), [`../FastAPI/README.md`](../FastAPI/README.md) for the serving layer.

## Core Concepts

### The two deployment patterns already in your repo

**1. Interactive UI deployment** — `ResNet18/app.py` and `Sourse/app.py`:

```python
@st.cache_resource
def load_model():
    checkpoint = torch.load(CHECKPOINT_PATH, map_location=DEVICE, weights_only=True)
    model = models.resnet18(weights=None)
    model.fc = torch.nn.Linear(model.fc.in_features, len(class_names))
    model.load_state_dict(checkpoint["model_state_dict"])
    model.eval()
    return model, class_names, image_size, checkpoint
```

`@st.cache_resource` is important and easy to overlook: without it, Streamlit would reload the checkpoint from disk on *every single user interaction* (every button click re-runs the whole script in Streamlit's execution model) — caching ensures the model is loaded into memory exactly once, not once per click. This pattern is good for demos and internal tools, but it's a single-process, single-machine deployment with no API contract another program could call.

**2. API-based deployment** (what [`../FastAPI/04-serving-ml-models.md`](../FastAPI/04-serving-ml-models.md) builds toward): wrap the same `load_model()`/`predict()` logic behind a FastAPI endpoint instead of a Streamlit page. This is the pattern that scales — other services, a mobile app, or a batch job can all call a `/predict` endpoint, where none of them can "call" a Streamlit page programmatically in any clean way.

### Loading a model from the registry instead of a local file path

Instead of `ResNet18/app.py`'s hardcoded `CHECKPOINT_PATH`, a production deployment loads from the alias established in [`02-experiment-tracking-with-mlflow.md`](./02-experiment-tracking-with-mlflow.md):

```python
import mlflow.pytorch

model = mlflow.pytorch.load_model("models:/resnet18-cifar10@champion")
```

**Why this matters:** the checkpoint path is now a stable reference (`@champion`) instead of a specific file that a human has to remember to update — promoting a newly-trained, better model to production becomes re-pointing the alias in MLflow, with zero code changes in the serving app.

### Monitoring — what to actually watch

Monitoring a deployed model has two layers, and they catch different failure modes:

```text
Operational monitoring   → is the service up, how fast is it responding, is it erroring out
                            (the same concerns as monitoring any web service)

Model quality monitoring → is the model's accuracy on REAL incoming data still what it was
                            when you evaluated it, or has it quietly degraded
```

`YOLO/yolo-webcam/main.py`'s per-frame logging (`inference_time_ms`, `inference_fps`, `detections_count`) is a working example of **operational monitoring** — it tells you the system is running fast enough, but it says nothing about whether the detections are actually *correct*; that would require occasionally checking logged predictions against ground truth, which the script doesn't do (and realistically can't, in real time, without human review).

### Data drift and model drift

```text
Data drift:  the distribution of incoming inputs has changed since training
             (e.g. a traffic camera's lighting conditions shift seasonally,
              or your YOLO helmet-detection project — see ../YOLO/README.md —
              explicitly anticipates this: data from India/Southeast Asia won't
              match Kigali's actual streets, helmets, and motorbikes)

Model drift: the relationship between inputs and the correct output has changed
             (e.g. fashion trends change what "a helmet" typically looks like)
```

Your own `YOLO/README.md` project plan identifies data drift as a real, anticipated risk *before deployment even starts* — "public datasets are mostly from India/Southeast Asia, and helmets/motorbikes/streets differ in Rwanda" — and proposes the correct mitigation: collect and fine-tune on local data rather than assuming a model trained elsewhere transfers perfectly. That's monitoring-informed thinking applied at the *design* stage, which is the ideal time to apply it.

### A monitoring checklist, synthesized from what's already in your repo

```text
[ ] Log every prediction's input metadata and output (YOLO/yolo-webcam/main.py: detections.csv)
[ ] Log system performance per request (YOLO/yolo-webcam/main.py: performance.csv)
[ ] Periodically sample and manually review predictions for quality drift
[ ] Compare the currently-deployed model's metrics (via MLflow) against the training-time metrics
[ ] Have a rollback path: re-point the @champion alias back to the previous version if a new deploy regresses
```

## Common Misconceptions

- **"Once a model is validated, it stays valid."** Real-world input distributions shift over time (seasons, user behavior, new product categories) — a model's accuracy at deploy time is not a permanent guarantee.
- **"Logging predictions is the same as monitoring quality."** Logging is necessary but not sufficient — someone (or some automated process) still has to compare those logged predictions against ground truth or expected ranges to detect degradation.
- **"A Streamlit demo and a production deployment are the same kind of thing, just with different UI."** They differ in more than UI — programmatic callability, scaling to concurrent users, and separation of model-serving logic from presentation logic are all different between the two.

## Summary

Deployment makes a tracked model reachable; monitoring is the ongoing discipline of checking that it's still correct on real traffic, not just fast. Your own repo already demonstrates the operational half (performance logging in `YOLO/yolo-webcam/main.py`) and a correct design-time instinct about data drift (`YOLO/README.md`'s Rwanda-specific data concern) — the model-quality monitoring half is the natural next thing to build.

## Practice

[`../Exercises/mlflow.md`](../Exercises/mlflow.md) — deployment section. Project: [`../Projects/04-mlflow-experiment-tracking.md`](../Projects/04-mlflow-experiment-tracking.md), [`../Projects/05-fastapi-inventory-service.md`](../Projects/05-fastapi-inventory-service.md).
