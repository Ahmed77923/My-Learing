# CI/CD for ML

**Status: repo-grounded**, from your own [`../CI/CD/ci.yaml`](../CI/CD/ci.yaml) and [`../CI/CD/cd.yml`](../CI/CD/cd.yml).

## Introduction

### What CI/CD means

**Continuous Integration (CI)**: every time code changes (a push or pull request), automatically check it still works — install dependencies, run the test suite, flag failures immediately, before the change reaches anyone else. **Continuous Deployment/Delivery (CD)**: once CI passes, automatically package and ship the change (build a container image, push it, deploy it) without a human manually repeating those steps by hand.

### Why it exists

Without CI, "it works on my machine" is the entire quality bar — a change can silently break something another part of the codebase depends on, and nobody finds out until it's already in production. Without CD, every deployment is a manual, error-prone, unrepeatable ritual. Both exist to make "did this change break anything" and "is this change actually live" fast, automatic, and consistent questions to answer.

## Prerequisites

Basic Git (commits, pushes, pull requests), and ideally a project with an actual test suite — your [`../fast/`](../fast/README.md) FastAPI project with [`../fast/test/test_items.py`](../fast/test/test_items.py) already has one.

## Core Concepts

### Your CI pipeline, read line by line

```yaml
name: CI
on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout repository
        uses: actions/checkout@v4
      - name: Setup Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.11"
      - name: Install dependencies
        run: |
          python -m pip install --upgrade pip
          pip install -r requirements.txt
      - name: Test
        run: |
          python -m pytest -v
```

This is `CI/CD/ci.yaml`, unedited. The pipeline diagram you wrote as a comment above it is exactly right:

```text
Developer → git push/PR → GitHub Actions → Checkout code → Setup Python →
Install dependencies → Lint/Validate → Run tests → Success ✅ / Failure ❌
```

`on:` defines the **trigger** — this workflow runs on every push to `main` and every pull request targeting `main`. `jobs.test.runs-on` picks the virtual machine image GitHub provisions to run the job. Each `steps` entry either reuses a published **GitHub Action** (`uses:`) or runs raw shell commands (`run:`). `actions/checkout@v4` is required before anything else — without it, the runner is an empty machine with no access to your repository's files at all.

**A real gap worth noticing (document, don't silently fix):** this workflow runs `pip install -r requirements.txt` and `pytest -v` from the repo root, but your `fast/` project's tests (`fast/test/test_items.py`, which imports `from fast.main import app`) need `fast`'s own dependencies (`fastapi`, `httpx` for `TestClient`) and there is currently no `requirements.txt` at the repository root — only inside `Sourse/` and `YOLO/yolo-webcam/`. As written, this CI job would fail at the "Install dependencies" step the moment it actually runs, because the file it references doesn't exist at that path. This is exactly the kind of thing CI is supposed to catch *before* you find out the hard way — which means right now, this pipeline needs a root-level `requirements.txt` (or a corrected path) before it can actually protect `fast/`.

### Your CD pipeline, read line by line

```yaml
name: CD
on:
  push:
    branches: [main]

jobs:
  build-and-run:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout repository
        uses: actions/checkout@v4
      - name: Build Docker Image
        run: docker build -t my-image:latest .
      - name: Push Docker Image to GHCR
        run: |
          echo "${{ secrets.GHCR_TOKEN }}" | docker login ghcr.io -u ${{ github.actor }} --password-stdin
          docker tag my-image:latest ghcr.io/${{ github.repository_owner }}/my-image:latest
          docker push ghcr.io/${{ github.repository_owner }}/my-image:latest
```

This is `CI/CD/cd.yml`, unedited, matching your own documented diagram:

```text
Code → CI passes → Build Docker Image → Push Docker Image → GHCR → Deploy to VPS
```

Note this file's `on:` trigger fires on every push to `main` directly — it is **not configured to depend on the CI workflow passing first**. In a correctly wired pipeline, CD should only run after CI succeeds (commonly done either by combining both into one workflow with sequential jobs, or using `workflow_run` triggers), otherwise a broken change could still get built and pushed as a Docker image even though its tests just failed. This is the same category of gap as the `requirements.txt` issue above — worth fixing deliberately, not silently.

`${{ secrets.GHCR_TOKEN }}` and `${{ github.actor }}` are **GitHub Actions expression syntax** — `secrets.*` pulls from encrypted repository secrets (never hardcode a token in the YAML itself), `github.*` exposes metadata about the triggering event (who pushed, which repo). **GHCR** is the GitHub Container Registry — `ghcr.io/<owner>/<image>` — a place to store built Docker images so a deployment target (a VPS, in your diagram) can pull and run them without needing the Dockerfile or build toolchain itself.

### Testing ML projects automatically — what's different from testing ordinary software

Ordinary CI (like the pipeline above) answers "does the code run and pass its tests." For ML projects specifically, a complete CI/CD setup usually layers on top of that:

```text
Code tests        → does the code run without errors (your fast/ test suite is exactly this)
Data validation    → does new/incoming data match the expected schema and ranges
Model validation   → does a newly trained model meet a minimum quality bar (e.g. accuracy ≥ threshold)
                     BEFORE it's allowed to replace the currently deployed model
```

Your `ResNet18/train.py` doesn't currently gate deployment on a quality threshold — it always saves whatever checkpoint had the best validation loss during that run, and a human (you) decides whether to actually promote it. Automating that last decision (compare the new run's metrics against the currently deployed model's metrics in MLflow, and only proceed if better) is the natural next step connecting this file to [`02-experiment-tracking-with-mlflow.md`](./02-experiment-tracking-with-mlflow.md).

## Common Misconceptions

- **"CI and CD are the same thing, just different names for the same pipeline."** They answer different questions (does it work vs. is it live) and, as your own two separate files (`ci.yaml`, `cd.yml`) correctly demonstrate, are often deliberately kept as separate workflows.
- **"If the YAML has no syntax errors, the pipeline is correct."** Your own `ci.yaml` is syntactically fine but references a `requirements.txt` that doesn't exist at the path it's run from — syntactic validity and logical correctness are different checks.
- **"Secrets can just be pasted into the workflow file for convenience."** `secrets.GHCR_TOKEN` exists specifically so credentials never appear in version-controlled, potentially public, YAML — pasting a real token into a workflow file is a credential leak the moment that commit is pushed.

## Summary

CI automatically verifies a change didn't break anything; CD automatically ships a verified change. Your own `ci.yaml`/`cd.yml` are a real, working skeleton of this — with two concrete gaps (missing root `requirements.txt`, and CD not actually gated on CI passing) worth fixing as a hands-on exercise.

## Next

[`02-experiment-tracking-with-mlflow.md`](./02-experiment-tracking-with-mlflow.md).

## Practice

[`../Exercises/mlflow.md`](../Exercises/mlflow.md) has a CI/CD-fixing exercise based on the two gaps described above.
