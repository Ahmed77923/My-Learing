# Docker

## Overview

Docker packages an application with everything it needs to run (code, runtime,
libraries, config) into a single, portable image, then runs that image as an
isolated **container**. This folder teaches the theory first, then has you
build and run real containers yourself in `labs/`.

## Theory

- [01 - Containers vs VMs and Architecture](./01-containers-vs-vms-and-architecture.md)
- [02 - Images and Dockerfiles](./02-images-and-dockerfiles.md)
- [03 - Volumes, Networking, and Compose](./03-volumes-networking-and-compose.md)
- [04 - Containerizing Python, FastAPI, and ML](./04-containerizing-python-fastapi-and-ml.md)

## Practical Implementation

- [docker.ipynb](./docker.ipynb) — driving the real Docker CLI from Python (`subprocess`), build → run → inspect → stop → remove, against `labs/02_python_container`.

## Labs

Each lab is a real, independently buildable project with its own `Dockerfile`
and a `README.md` containing the exact commands used and the real output
captured when it was tested on this machine.

- [labs/01_first_container](./labs/01_first_container/README.md) — smallest possible image, build/run basics.
- [labs/02_python_container](./labs/02_python_container/README.md) — containerizing a plain Python script.
- [labs/03_volumes](./labs/03_volumes/README.md) — persisting data across container restarts with a named volume.
- [labs/04_networking](./labs/04_networking/README.md) — two containers talking to each other over a user-defined bridge network.
- [labs/05_compose](./labs/05_compose/README.md) — multi-service app with `docker-compose.yml`.
- [labs/06_fastapi](./labs/06_fastapi/README.md) — containerizing a FastAPI service (same style as `../fast/main.py`) and calling it with `curl`.

## Exercises

- [Docker exercises](../Exercises/docker.md)
