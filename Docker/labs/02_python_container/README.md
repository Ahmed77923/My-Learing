# Lab 02 — Python Container

## Goal

Containerize a real Python script: pick a base image, copy code in, set the
run command.

## Files

- `app.py` — prints Python version, platform, and hostname (to show it's
  actually running inside the container's own mini-Linux environment, not
  your host).
- `Dockerfile` — `python:3.12-slim` base, `WORKDIR /app`, `COPY`, `CMD`.

## Instructions

```bash
cd Docker/labs/02_python_container
docker build -t lab02-python-container .
docker run --rm lab02-python-container
```

## Expected Output (actually captured on this machine)

```
Running inside a container!
Python version: 3.12.16
Platform: Linux-7.3.3-200.fc44.x86_64-x86_64-with-glibc2.41
Hostname: c94db197e4b2
```

The `Hostname` is the container's own short ID — proof the process is
isolated from the host, which has a different hostname. This image is reused
by [`../../docker.ipynb`](../../docker.ipynb), so it's left built rather than
removed immediately.

## Tasks

1. Change the base image to `python:3.12-alpine` and compare `docker images`
   size against the `-slim` version.
2. Add a `requirements.txt` with one package (e.g. `requests`) and a
   `RUN pip install -r requirements.txt` step. Rebuild and notice Docker
   caches that layer unless `requirements.txt` changes.
3. Pass an environment variable with `docker run -e NAME=you lab02-python-container`
   and read it in `app.py` via `os.environ`.

## Challenge

Multi-stage build: use one stage to `pip install` into a venv, and a second,
smaller final stage that only copies the venv — compare final image sizes.
