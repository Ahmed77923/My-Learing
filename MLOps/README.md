# MLOps

Practical notebooks + full index: [`docs.md`](./docs.md).

**Status: repo-grounded.** Built from your own [`../CI/CD/ci.yaml`](../CI/CD/ci.yaml), [`../CI/CD/cd.yml`](../CI/CD/cd.yml), and the genuinely thorough [`../mlflow/mlflow_master_learning_notebook.ipynb`](../mlflow/mlflow_master_learning_notebook.ipynb) (68 cells covering Tracking through the Model Registry) you already wrote.

## What's here

| File | Covers | Grounded in |
|---|---|---|
| [`01-ci-cd-for-ml.md`](./01-ci-cd-for-ml.md) | What CI/CD means, GitHub Actions, build pipelines, testing ML/software projects automatically, Docker image build & push | `../CI/CD/ci.yaml`, `../CI/CD/cd.yml`, `../fast/test/test_items.py` |
| [`02-experiment-tracking-with-mlflow.md`](./02-experiment-tracking-with-mlflow.md) | Experiments, runs, params/metrics/tags/artifacts, model logging, signatures, search, Model Registry, aliases vs. deprecated Stages | `../mlflow/mlflow_master_learning_notebook.ipynb`, `../mlflow/mlflow.ipynb`, `../ResNet18/train.py` |
| [`03-model-deployment-and-monitoring.md`](./03-model-deployment-and-monitoring.md) | Taking a tracked model to a served endpoint, and watching it once it's live | `../ResNet18/app.py`, `../YOLO/yolo-webcam/main.py`'s performance logging |

Related, untouched original folders: [`../CI/`](../CI/README.md), [`../mlflow/`](../mlflow/README.md).

## Why MLOps comes after you already have a trained model

MLOps is the discipline of operating machine learning *as software* — versioning experiments the way you version code, testing pipelines the way you test functions, and deploying/monitoring models the way you deploy/monitor any service. It only makes sense once [`../Machine-Learning/`](../Machine-Learning/README.md) or [`../Deep Learning/`](../Deep%20Learning/README.md) has actually produced something worth operating.

## Prerequisites

A trained model (any of your ResNet18/YOLO/sklearn work qualifies), basic Git. See [`../00_Roadmap/prerequisite-map.md`](../00_Roadmap/prerequisite-map.md).

## Practice

[`../Exercises/mlflow.md`](../Exercises/mlflow.md). Project: [`../Projects/04-mlflow-experiment-tracking.md`](../Projects/04-mlflow-experiment-tracking.md).
