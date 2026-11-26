# Volumes, Networking, and Docker Compose

## Introduction

A container's own filesystem is, by default, ephemeral and isolated — this file covers how to persist data beyond a container's lifetime, how containers talk to the outside world (and each other), and how to run multiple related containers together as one unit.

## Prerequisites

[`02-images-and-dockerfiles.md`](./02-images-and-dockerfiles.md).

## Core Concepts

### Volumes and bind mounts — persisting data

```bash
# Named volume — Docker manages WHERE this actually lives on the host
docker run -v mlflow_data:/mlflow/data my-mlflow-image

# Bind mount — YOU specify the exact host path, mapped directly into the container
docker run -v "/home/ahmed_alsafi/Desktop/My learing/My-Learing/mlflow:/app/mlflow" my-image
```

```text
Without a volume: data written inside a container (a trained model checkpoint, an MLflow
                   database) disappears the moment `docker rm` removes that container.

Named volume:      Docker-managed persistent storage, survives container removal, portable
                   across different host machines without caring about host filesystem paths.

Bind mount:         directly maps a specific HOST directory/file into the container — useful
                   for development (edit code on the host, see changes immediately reflected
                   inside a running container) or for sharing a specific existing directory
                   like this repository's own mlflow/mlruns.db.
```

**Why this matters directly for this repository:** if you containerized `ResNet18/train.py` as-is, its checkpoint (`artifacts/best_resnet18.pth`) and MLflow database (`mlflow.db`) would be written *inside* the container's ephemeral filesystem by default — removing the container would silently destroy a completed training run's entire output. A volume or bind mount mapping `ResNet18/artifacts/` to a host directory is what prevents that.

### Networking and ports

```bash
docker run -p 8000:8000 my-fastapi-image     # map HOST port 8000 -> CONTAINER port 8000
docker run -p 5050:5000 my-mlflow-image       # HOST port 5050 -> CONTAINER port 5000 (can differ!)
```

A container's network is isolated from the host by default — `EXPOSE 8000` in a Dockerfile ([`02`](./02-images-and-dockerfiles.md)) only documents intent; `-p host_port:container_port` on `docker run` is what actually makes a container's port reachable from outside it at all. This is a very common first-time confusion: a container can be running perfectly correctly, with the application genuinely listening on port 8000 *inside* the container, and still be completely unreachable from your browser if you forgot `-p`.

### Docker Compose — running multiple containers together

```yaml
# docker-compose.yml
services:
  api:
    build: ./fast
    ports:
      - "8000:8000"
    depends_on:
      - mlflow

  mlflow:
    image: ghcr.io/mlflow/mlflow
    ports:
      - "5000:5000"
    volumes:
      - ./mlflow:/mlflow
    command: mlflow server --backend-store-uri sqlite:///mlflow/mlruns.db --host 0.0.0.0
```

```bash
docker compose up -d        # build/start every service defined above, in the right dependency order
docker compose down          # stop and remove them all together
docker compose logs -f api   # follow logs for just the "api" service
```

Compose exists specifically for the case your own repository is heading toward: a FastAPI service ([`../fast/`](../fast/README.md)) that needs to talk to an MLflow tracking server ([`../mlflow/`](../mlflow/README.md)) — rather than manually running two separate `docker run` commands and manually wiring their networking together, Compose declares the whole multi-container application as one file, and `depends_on` ensures `mlflow` starts before `api` tries to reach it.

### Registries

```bash
docker tag my-image:latest ghcr.io/owner/my-image:latest
docker push ghcr.io/owner/my-image:latest
docker pull ghcr.io/owner/my-image:latest
```

This is `../CI/CD/cd.yml`, exactly — a **registry** (GHCR here, Docker Hub is the other common default) is where built images are stored and retrieved from, the same role a package registry (PyPI for `pip`) plays for Python packages, just for container images instead.

## Common Misconceptions

- **"`EXPOSE` in a Dockerfile makes a port reachable from the host."** It's documentation only — `-p` on `docker run` (or `ports:` in Compose) is what actually publishes a port to the host.
- **"Data written inside a container is automatically safe."** Without a volume or bind mount, it's deleted the moment the container is removed — this is the single most common way people lose a trained model checkpoint or database the first time they containerize an ML workflow.
- **"Docker Compose is a replacement for Docker itself."** It's an orchestration layer on top of plain `docker` commands, specifically for coordinating multiple related containers — a single-container app has no real need for it.

## Summary

Volumes and bind mounts persist data beyond a container's own ephemeral filesystem; `-p` actually publishes a port to the host (unlike `EXPOSE`, which only documents intent); Docker Compose coordinates multiple related containers (like a FastAPI service and an MLflow server) as one declared unit; registries (GHCR, Docker Hub) store and distribute built images, exactly as your own `CI/CD/cd.yml` already does.

## Next

[`04-containerizing-python-fastapi-and-ml.md`](./04-containerizing-python-fastapi-and-ml.md) — applying all of this directly to your own repository's code.

## Practice

[`../Exercises/docker.md`](../Exercises/docker.md).
