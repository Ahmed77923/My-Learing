# Images, Dockerfiles, and the Container Lifecycle

## Introduction

[`../CI/CD/cd.yml`](../CI/CD/cd.yml) runs `docker build -t my-image:latest .` — this file explains exactly what that command needs (a `Dockerfile`) and what it actually produces.

## Prerequisites

[`01-containers-vs-vms-and-architecture.md`](./01-containers-vs-vms-and-architecture.md).

## Core Concepts

### A Dockerfile — the recipe for an image

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000
CMD ["uvicorn", "fast.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

```text
FROM     → start from an existing base image (here, a minimal Python 3.11 install)
WORKDIR  → set the working directory inside the image for subsequent instructions
COPY     → copy files from your machine (the build context) into the image
RUN      → execute a command WHILE BUILDING the image (installing packages, here)
EXPOSE   → document which port the container listens on (doesn't actually publish it — see 03)
CMD      → the command that runs when a CONTAINER starts from this image
```

### Image layers and why instruction order matters

Each Dockerfile instruction creates a new, cached **layer**. Docker only re-runs an instruction (and everything after it) if that instruction or anything it depends on changed since the last build — this is exactly why the Dockerfile above copies `requirements.txt` and runs `pip install` *before* copying the rest of the application code: application code changes far more often than dependencies, so this ordering means a code-only change doesn't force a slow `pip install` layer to be rebuilt from scratch, only the fast `COPY . .` layer and anything after it.

```text
Bad ordering (copies everything first):
  COPY . .            ← changes on EVERY code edit, invalidating everything after it
  RUN pip install ...  ← now re-runs on every single code change, even trivial ones — slow

Good ordering (dependencies first):
  COPY requirements.txt .
  RUN pip install ...  ← only re-runs when requirements.txt itself changes — fast rebuilds
  COPY . .
```

### Build context

The `.` at the end of `docker build -t my-image:latest .` is the **build context** — the directory Docker is allowed to `COPY` files from. A `.dockerignore` file (same syntax as `.gitignore`) excludes files from the build context entirely — critical for this repository specifically, since without one, `COPY . .` would attempt to include `ResNet18/data/cifar-10-python.tar.gz`, `yolo11n.pt`/`yolo26n.pt`, and every `mlruns/` directory into the image, bloating it enormously with files the running application likely doesn't even need inside the container.

```text
# .dockerignore, written for this repository
**/__pycache__/
**/mlruns/
**/data/
*.pt
.git/
```

### Container lifecycle

```bash
docker build -t my-image:latest .      # build an image from a Dockerfile
docker run -d --name myapp my-image:latest   # create AND start a container, detached (-d)
docker ps                               # list running containers
docker stop myapp                        # stop it (graceful, like Linux's kill from ../Linux/02)
docker start myapp                        # start it again (same container, same writable state)
docker rm myapp                           # remove the stopped container entirely
docker logs myapp                         # view the container's stdout/stderr
docker exec -it myapp bash                 # open an interactive shell INSIDE a running container
```

### Multi-stage builds — keeping final images small

```dockerfile
# Stage 1: build dependencies that need compilers/build tools
FROM python:3.11 AS builder
WORKDIR /app
COPY requirements.txt .
RUN pip install --user -r requirements.txt

# Stage 2: copy ONLY the installed packages into a minimal final image
FROM python:3.11-slim
WORKDIR /app
COPY --from=builder /root/.local /root/.local
COPY . .
CMD ["uvicorn", "fast.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

The `builder` stage can include heavy build tools needed only to *compile* dependencies; the final image copies just the resulting installed packages, never the build tools themselves — producing a meaningfully smaller final image than installing everything in one single-stage Dockerfile, without sacrificing anything the running application actually needs.

### Container security basics

```text
Don't run as root inside the container unless you genuinely need to (add a USER instruction).
Don't bake secrets (API keys, tokens) into the image via COPY or ENV — a built image's layers
   can be inspected, and anyone who later pulls the image can extract them. Pass secrets at
   RUNTIME instead (environment variables set on `docker run`, or a secrets manager).
Keep base images updated — an outdated base image can carry known, unpatched vulnerabilities.
```

This directly connects to [`../MLOps/01-ci-cd-for-ml.md`](../MLOps/01-ci-cd-for-ml.md)'s point about `CI/CD/cd.yml` correctly using `${{ secrets.GHCR_TOKEN }}` rather than a hardcoded token — the same principle, applied to what goes inside the image itself rather than the pipeline that builds it.

## Common Misconceptions

- **"Dockerfile instruction order doesn't affect anything beyond readability."** It directly determines build cache efficiency — a poorly-ordered Dockerfile can turn a 2-second rebuild into a multi-minute one for the exact same actual code change.
- **"`COPY . .` only copies the files your application needs."** Without a `.dockerignore`, it copies literally everything in the build context, including large data files, datasets, and version control history — a real, common source of bloated images.
- **"Multi-stage builds are only useful for compiled languages (C++, Go)."** They're equally useful for Python projects with heavy build-time dependencies, or simply to avoid shipping build tools in a production image at all.

## Next

[`03-volumes-networking-and-compose.md`](./03-volumes-networking-and-compose.md).

## Practice

[`../Exercises/docker.md`](../Exercises/docker.md) — write a `.dockerignore` for this actual repository.
