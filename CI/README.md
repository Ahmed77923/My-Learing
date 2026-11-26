# CI — GitHub Actions Workflows

This folder holds your original CI/CD workflow definitions: `CD/ci.yaml` (checkout → setup Python → install deps → pytest) and `CD/cd.yml` (checkout → build Docker image → push to GHCR). Nothing here has been modified.

**Taught in depth at:** [`../MLOps/01-ci-cd-for-ml.md`](../MLOps/01-ci-cd-for-ml.md) — including two real gaps identified in these files (a missing root-level `requirements.txt` that `ci.yaml` depends on, and `cd.yml` not actually being gated on `ci.yaml` passing first) worth fixing as a hands-on exercise.
