# Docker

**Status: reference material, with one real anchor.** Your own [`../CI/CD/cd.yml`](../CI/CD/cd.yml) already builds and pushes a Docker image (`docker build -t my-image:latest .` → push to GHCR) — this folder explains everything that one-line build command is actually doing, and builds forward from there.

## What's here

| File | Covers |
|---|---|
| [`01-containers-vs-vms-and-architecture.md`](./01-containers-vs-vms-and-architecture.md) | Containers vs. VMs, Docker architecture/Engine/CLI |
| [`02-images-and-dockerfiles.md`](./02-images-and-dockerfiles.md) | Images, containers, Dockerfiles, layers, build context, container lifecycle, multi-stage builds, security basics |
| [`03-volumes-networking-and-compose.md`](./03-volumes-networking-and-compose.md) | Volumes, bind mounts, networking, ports, environment variables, Docker Compose, registries |
| [`04-containerizing-python-fastapi-and-ml.md`](./04-containerizing-python-fastapi-and-ml.md) | Containerizing a Python app, a FastAPI service, and an ML model — applied directly to `../fast/` and `../ResNet18/` |

## Prerequisites

[`../Linux/01-filesystem-and-shell-basics.md`](../Linux/01-filesystem-and-shell-basics.md) (shell comfort), some Python.

## Practice

[`../Exercises/docker.md`](../Exercises/docker.md).
