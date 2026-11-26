# Project Roadmap

Every project lives in [`../Projects/`](../Projects/README.md). This file is the index: what each project trains, what it depends on, and the order to attempt them in. Projects 1–5 are built on code that already exists in this repository. Projects 6–7 are new progressive curricula (8 projects each) for the tracks you asked to add.

| # | Project | Trains | Depends on | Status source |
|---|---|---|---|---|
| 1 | [CV: ResNet18 on CIFAR-10](../Projects/01-cv-resnet18-cifar10.md) | Transfer learning, feature extraction vs. fine-tuning, MLflow-tracked training, Streamlit inference | Deep Learning, Computer-Vision | Your real `ResNet18/train.py`, `Fine-tuning.ipynb`, `app.py` |
| 2 | [YOLO real-time detection](../Projects/02-yolo-realtime-detection.md) | Object detection inference, confidence/IoU tuning, performance logging | Computer-Vision | Your real `YOLO/yolo-webcam/main.py`, `parameter_experiment.py` |
| 3 | [YOLO helmet-detection case study](../Projects/03-yolo-helmet-detection-case-study.md) | Turning a real-world problem into a CV project: dataset sourcing, class design, ethics | Computer-Vision | Your real `YOLO/README.md` project spec |
| 4 | [MLflow experiment tracking](../Projects/04-mlflow-experiment-tracking.md) | Experiments/runs, params/metrics/artifacts, model registry, aliases | MLOps | Your real `mlflow/mlflow_master_learning_notebook.ipynb`, `ResNet18/train.py` |
| 5 | [FastAPI inventory service](../Projects/05-fastapi-inventory-service.md) | REST CRUD design, Pydantic validation, pytest testing, CI | FastAPI | Your real `fast/main.py`, `fast/test/test_items.py`, `CI/CD/ci.yaml` |
| 6 | [NLP project curriculum (8 projects)](../Projects/06-nlp-project-curriculum.md) | Text preprocessing → spam detection → sentiment analysis → news classification → TF-IDF similarity → NER → summarization → transformer classification | NLP | New track |
| 7 | [RAG project curriculum (8 projects)](../Projects/07-rag-project-curriculum.md) | Semantic search from scratch → PDF search → PDF QA → RAG with citations → RAG evaluation → hybrid + reranking → FastAPI RAG service → production RAG with monitoring | LLMs, RAG, FastAPI | New track |

## Suggested build order

```text
1 (CV)  ─┐
2 (CV)   ├─ build in parallel once Computer-Vision/README.md core concepts are done
3 (CV)  ─┘
4 (MLOps)       ─ do this right after Project 1, since Project 1's training script already uses MLflow
5 (FastAPI)     ─ do this after FastAPI/README.md, independent of the CV projects
6 (NLP, 8 sub-projects) ─ do in order, after NLP/README.md
7 (RAG, 8 sub-projects) ─ do in order, after LLMs/README.md and RAG/README.md; project 7.7 (FastAPI RAG) assumes Project 5 is done
```

## How to know a project is actually finished

A project is not finished when the code runs. It is finished when you can:

1. Explain every design decision in the code out loud without looking at it.
2. Break it on purpose (bad input, missing file, wrong shape) and explain why it breaks.
3. Change one parameter (learning rate, chunk size, confidence threshold) and predict the direction of the effect before running it.
4. Write down, in your own words, what you'd do differently if you built it again.

That fourth point is why every project document in [`../Projects/`](../Projects/README.md) ends with a "What I learned / what I'd improve" section for you to fill in — it's not rhetorical, actually write it.
