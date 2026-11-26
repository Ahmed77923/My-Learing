# Containerizing Python, FastAPI, and an ML Model

## Introduction

This file is the practical capstone of the Docker folder: three progressively more realistic Dockerfiles, each one applied directly to real code in this repository.

## Prerequisites

[`01`](./01-containers-vs-vms-and-architecture.md)–[`03-volumes-networking-and-compose.md`](./03-volumes-networking-and-compose.md).

## Core Concepts

### 1. A plain Python script

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["python", "DataCampTask.py"]
```

Build and run this against `../Sourse/` (with its own real `requirements.txt`):

```bash
docker build -t sourse-experiments ./Sourse
docker run --rm sourse-experiments
```

`--rm` automatically removes the container after it exits — appropriate for a one-shot script with no state worth keeping in the container itself (though you'd still want a volume for anything it writes, per [`03`](./03-volumes-networking-and-compose.md)).

### 2. Containerizing your own `fast/` FastAPI service

```dockerfile
FROM python:3.11-slim
WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY fast/ ./fast/

EXPOSE 8000
CMD ["uvicorn", "fast.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

**Why `--host 0.0.0.0`, not `127.0.0.1`:** inside a container, `127.0.0.1` means "only reachable from within this container" — the same loopback concept from [`../Linux/03-networking-and-ssh.md`](../Linux/03-networking-and-ssh.md). `uvicorn`'s default, if unspecified, is actually `127.0.0.1`, which would make the service completely unreachable even with a correct `-p 8000:8000` on `docker run` — this is one of the most common first-time container networking bugs specifically for Python web services, and it has nothing to do with the `-p` flag being wrong.

```bash
docker build -t fast-inventory-api .
docker run -d -p 8000:8000 --name fast-api fast-inventory-api
curl http://localhost:8000/
```

Testing it inside CI, before deployment, reuses exactly [`../FastAPI/03-testing-with-pytest.md`](../FastAPI/03-testing-with-pytest.md)'s suite — you'd typically run `pytest` as part of the image build or in a separate CI step (as `../CI/CD/ci.yaml` already does) *before* ever building the deployable image, rather than testing only after the image is built.

### 3. Containerizing ML inference — `ResNet18/app.py`, served as an API

Combining [`../FastAPI/04-serving-ml-models.md`](../FastAPI/04-serving-ml-models.md)'s FastAPI-wrapped ResNet18 endpoint with everything in this folder:

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY ResNet18/ ./ResNet18/

EXPOSE 8000
CMD ["uvicorn", "ResNet18.api:app", "--host", "0.0.0.0", "--port", "8000"]
```

```bash
docker build -t resnet18-api .
docker run -d -p 8000:8000 \
    -v "$(pwd)/ResNet18/artifacts:/app/ResNet18/artifacts:ro" \
    --name resnet18-api resnet18-api
```

Two deliberate choices worth naming: the checkpoint directory is mounted as a **bind mount**, not baked into the image with `COPY` — this keeps the image itself small and lets you swap in a newly-trained checkpoint (e.g. after promoting a new `@champion` alias, [`../MLOps/02-experiment-tracking-with-mlflow.md`](../MLOps/02-experiment-tracking-with-mlflow.md)) without rebuilding the image at all. `:ro` (read-only) is a small but real security/safety improvement: the running container has no ability to modify or delete your actual trained checkpoint files on the host, even if something inside the container misbehaves.

### GPU access — the one real wrinkle for ML containers specifically

Running a CUDA-accelerated PyTorch model inside a container needs the host's GPU drivers exposed into the container, via the NVIDIA Container Toolkit:

```bash
docker run --gpus all -p 8000:8000 resnet18-api
```

Without `--gpus all` (and the toolkit installed on the host), `torch.cuda.is_available()` inside the container will simply return `False` even on a machine with a perfectly good GPU — the container has no visibility into host hardware by default, consistent with the isolation model from [`01-containers-vs-vms-and-architecture.md`](./01-containers-vs-vms-and-architecture.md), and GPU access specifically has to be deliberately punched through that isolation.

## Common Misconceptions

- **"If `uvicorn` runs without error inside the container, the service is correctly deployed."** It can run perfectly and still be completely unreachable from outside due to the `0.0.0.0` vs `127.0.0.1` binding mistake, or a missing `-p` flag — always verify with `curl` from outside the container, not just by checking the container's own logs.
- **"Baking a model checkpoint into the image with `COPY` is simpler, so it's the right choice."** It is simpler, but it means every new trained model requires a full image rebuild and redeploy — a volume/bind mount decouples "ship new code" from "ship a new model," which is usually the more useful separation in practice.
- **"GPU support works automatically inside any container, same as on the host."** It requires explicit extra setup (the NVIDIA Container Toolkit, plus `--gpus all`) — never assumed by default.

## Summary

Containerizing a plain script, a FastAPI service, and an ML inference endpoint all follow the same Dockerfile shape, with ML-specific wrinkles: bind-mount model checkpoints rather than baking them in, bind to `0.0.0.0` not `127.0.0.1` inside the container, and explicitly enable GPU passthrough if the model needs it.

## Practice

[`../Exercises/docker.md`](../Exercises/docker.md) — containerize `fast/` for real and verify it with `curl`, then (optional, if you have a GPU) containerize `ResNet18/app.py`'s inference logic as an API per [`../FastAPI/04-serving-ml-models.md`](../FastAPI/04-serving-ml-models.md) and this file.
