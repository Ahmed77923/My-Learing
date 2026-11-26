# Serving ML Models

**Status: repo-grounded**, contrasting your own [`../ResNet18/app.py`](../ResNet18/app.py) / [`../Sourse/app.py`](../Sourse/app.py) (Streamlit) against the FastAPI pattern this file builds.

## Introduction

[`../ResNet18/app.py`](../ResNet18/app.py) already does real ML serving — it loads a checkpoint, preprocesses an uploaded image, runs inference, and shows ranked predictions. This file takes that exact logic and reframes it as a FastAPI endpoint instead of a Streamlit page, to show when each approach fits and how the underlying model-serving logic is identical either way.

## Prerequisites

[`01`](./01-rest-fundamentals-and-pydantic.md)–[`03`](./03-testing-with-pytest.md), [`../Computer-Vision/03-architectures-resnet18.md`](../Computer-Vision/03-architectures-resnet18.md).

## Core Concepts

### Streamlit vs. FastAPI for model serving — not a better/worse choice, a different-purpose choice

```text
Streamlit (ResNet18/app.py, Sourse/app.py):
  + Fast to build a usable UI directly in Python, no separate frontend needed
  + Great for demos, internal tools, a human directly interacting with the model
  - Not callable programmatically by another service in any standard way
  - Re-runs the whole script on every interaction (mitigated by @st.cache_resource)

FastAPI (what this file builds):
  + A stable, documented HTTP contract (see 01-rest-fundamentals-and-pydantic.md's response_model)
  + Callable by any other program — a mobile app, a batch job, another microservice
  + Testable with pytest the way 03-testing-with-pytest.md describes
  - Needs a separate frontend if a human needs to interact with it directly
```

Both approaches reuse the *exact same* model-loading and prediction logic underneath — the difference is entirely in what wraps around it.

### Converting `ResNet18/app.py`'s core logic into a FastAPI endpoint

`ResNet18/app.py`'s actual model logic, unchanged:

```python
@st.cache_resource
def load_model():
    checkpoint = torch.load(CHECKPOINT_PATH, map_location=DEVICE, weights_only=True)
    class_names = checkpoint.get("class_names", DEFAULT_CLASS_NAMES)
    model = models.resnet18(weights=None)
    model.fc = torch.nn.Linear(model.fc.in_features, len(class_names))
    model.load_state_dict(checkpoint["model_state_dict"])
    model.eval()
    return model, class_names

def predict(image, model, class_names, image_size):
    transform = transforms.Compose([...])
    tensor = transform(image).unsqueeze(0).to(DEVICE)
    with torch.inference_mode():
        probabilities = F.softmax(model(tensor), dim=1)[0]
    scores, indices = torch.topk(probabilities, k=5)
    return [(class_names[i.item()], s.item()) for s, i in zip(scores, indices)]
```

Wrapped as a FastAPI service, following exactly the patterns from [`01`](./01-rest-fundamentals-and-pydantic.md) and [`02`](./02-building-the-api.md):

```python
from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel
from PIL import Image
import io

app = FastAPI(title="ResNet18 CIFAR-10 Classifier")

# Load once at startup — the FastAPI equivalent of @st.cache_resource
model, class_names = load_model()

class Prediction(BaseModel):
    label: str
    confidence: float

@app.post("/predict", response_model=list[Prediction])
async def predict_endpoint(file: UploadFile = File(...)):
    image = Image.open(io.BytesIO(await file.read())).convert("RGB")
    results = predict(image, model, class_names, image_size=224)
    return [Prediction(label=label, confidence=score) for label, score in results]
```

Notice the model is loaded **once, at module import time** (not per-request) — the same intent as Streamlit's `@st.cache_resource`, just expressed as an ordinary module-level variable instead of a decorator, because a FastAPI app's module is only imported once per process regardless.

### Why `response_model=list[Prediction]` matters here specifically

Just like [`01-rest-fundamentals-and-pydantic.md`](./01-rest-fundamentals-and-pydantic.md#response_model--validating-what-you-send-back-not-just-what-you-receive), declaring the output shape means any consumer of this endpoint gets a guaranteed, documented, machine-checkable response format — `[{"label": "cat", "confidence": 0.94}, ...]` — instead of having to guess at an ad-hoc dict shape or parse Streamlit's rendered HTML (which isn't even an option for a non-browser client).

### Testing a model-serving endpoint

The exact same `TestClient` pattern from [`03-testing-with-pytest.md`](./03-testing-with-pytest.md) applies directly:

```python
def test_predict_returns_top5(client, sample_cat_image_bytes):
    response = client.post("/predict", files={"file": ("cat.png", sample_cat_image_bytes, "image/png")})
    assert response.status_code == 200
    results = response.json()
    assert len(results) == 5
    assert all(0.0 <= r["confidence"] <= 1.0 for r in results)
```

This test doesn't assert the model got the *correct* label for the test image — model-correctness testing is a different concern ([`../Machine-Learning/03-model-evaluation-and-tuning.md`](../Machine-Learning/03-model-evaluation-and-tuning.md)'s territory, done offline against a labeled test set) from API-contract testing, which only verifies the endpoint behaves correctly as an API (right shape, right status code, valid probability range) regardless of whether the underlying model is currently accurate.

### Connecting to the Model Registry

Instead of a hardcoded `CHECKPOINT_PATH`, [`../MLOps/03-model-deployment-and-monitoring.md`](../MLOps/03-model-deployment-and-monitoring.md) describes loading via `mlflow.pytorch.load_model("models:/resnet18-cifar10@champion")` — the FastAPI startup logic above would call that instead of `torch.load(...)` directly, making "which model is currently live" a question answered by MLflow's alias pointer, not by which file happens to sit in a local `artifacts/` folder.

## Common Misconceptions

- **"A model API needs a different testing approach than a CRUD API."** The HTTP-contract testing is identical (status codes, response shape) — only the *content* of what you're testing differs. Model-quality testing is a separate, additional concern, not a replacement for API testing.
- **"Loading the model inside the endpoint function is fine since Python caches imports."** It isn't cached automatically — loading inside the request-handling function would reload the checkpoint from disk on every single request, exactly the mistake `@st.cache_resource` exists to prevent in the Streamlit version.
- **"Once you have a FastAPI endpoint, you don't need the Streamlit app anymore."** They serve different consumers — keeping both (API for programmatic access, Streamlit for human exploration) is a completely reasonable, common real-world setup.

## Summary

The model-loading and prediction logic is identical whether it's wrapped in a Streamlit script or a FastAPI endpoint; what changes is the interface around it and who/what can call it. Testing an ML endpoint means testing the API contract directly and the model's actual correctness separately, offline.

## Practice

[`../Exercises/fastapi.md`](../Exercises/fastapi.md) — build this endpoint for real against your own `ResNet18/artifacts/best_resnet18.pth`. Project: [`../Projects/05-fastapi-inventory-service.md`](../Projects/05-fastapi-inventory-service.md), [`../Projects/01-cv-resnet18-cifar10.md`](../Projects/01-cv-resnet18-cifar10.md).
