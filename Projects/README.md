# Projects

This folder is where reading turns into building. Projects 1–5 are built directly on your own existing code; Projects 6–7 are full progressive curricula (8 sub-projects each) for the NLP and RAG tracks you asked to add.

| # | Project | Primary subject | Depends on |
|---|---|---|---|
| 1 | [CV: ResNet18 on CIFAR-10](./01-cv-resnet18-cifar10.md) | [Computer-Vision](../Computer-Vision/README.md) | `../ResNet18/` |
| 2 | [YOLO real-time detection](./02-yolo-realtime-detection.md) | [Computer-Vision](../Computer-Vision/README.md) | `../YOLO/` |
| 3 | [YOLO helmet-detection case study](./03-yolo-helmet-detection-case-study.md) | [Computer-Vision](../Computer-Vision/README.md) | `../YOLO/README.md` |
| 4 | [MLflow experiment tracking](./04-mlflow-experiment-tracking.md) | [MLOps](../MLOps/README.md) | `../mlflow/`, `../ResNet18/train.py` |
| 5 | [FastAPI inventory service](./05-fastapi-inventory-service.md) | [FastAPI](../FastAPI/README.md) | `../fast/` |
| 6 | [NLP project curriculum](./06-nlp-project-curriculum.md) (8 projects) | [NLP](../NLP/README.md) | — |
| 7 | [RAG project curriculum](./07-rag-project-curriculum.md) (8 projects) | [LLMs](../LLMs/README.md), [RAG](../RAG/README.md) | [Project 5](./05-fastapi-inventory-service.md) for its final stage |

See [`../00_Roadmap/project-roadmap.md`](../00_Roadmap/project-roadmap.md) for suggested build order and what each project trains.

## How to use these documents

Each project document gives you: the problem, the architecture, the tools, and a step-by-step implementation path — but deliberately stops short of a complete, copy-pasteable solution for every step. Where your own repository already has a working implementation (Projects 1, 2, 4, 5), the document walks through *that real code*, since there's no value in re-deriving something you've already built — the learning there is in understanding it deeply, extending it, and treating it as a worked example. Where there's no existing implementation (Projects 3, 6, 7), you're expected to write the code yourself, using the referenced subject docs, and only check [`../Exercises/solutions/`](../Exercises/solutions/) if you get stuck.
