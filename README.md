 # My Learning Repository

This repository is my personal learning space. I use it to write down what I learn, practice new ideas, and keep small experiments and projects in one place.

It now has two parts, kept deliberately separate:

1. **My original work** — `CI/`, `Deep Learning/`, `fast/`, `mlflow/`, `ResNet18/`, `Sourse/`, `SQL/`, `YOLO/`, and the two pretrained weight files (`yolo11n.pt`, `yolo26n.pt`) at the root. This is the actual code, notebooks, and trained models I've built. No original file was moved, renamed, or had its existing content rewritten when the documentation system below was added — but this part did pick up a few additions on top: a `README.md` in any folder that didn't have one, one extra CI job appended to `CI/CD/ci.yaml` (a smoke test that executes a sample of the new notebooks, on top of the original pytest job), and a full `docs.md` curriculum added inside `SQL/` itself — grounded directly in its original `sql.sql`/`asssiment.sql` queries — since SQL is foundational enough to belong in the roadmap from day one.
2. **A full learning/documentation system** — every other top-level folder. It teaches the concepts behind my own work above, in order, and extends into subjects I haven't started yet (NLP, LLMs, RAG, AI Agents, Generative AI, Time Series, Recommender Systems, Data Engineering, Linux, Docker, and more), connecting all of it back to what I've actually built wherever a real connection exists.

Every subject folder in part 2 now follows the same pattern: a `docs.md` that teaches the theory (linking the numbered `.md` files) and links every practical notebook that lives *inside that same folder* — real, executed `.ipynb` files with actual code, not just notes. There's no separate central notebook folder for these; [`Notebooks/README.md`](./Notebooks/README.md) only indexes the original-work notebooks in part 1.

## Start here

👉 **[`00_Roadmap/README.md`](./00_Roadmap/README.md)** — the roadmap, the dependency map between subjects, the project list, and my progress tracker. Everything else links out from there.

## Topics

- Python, Linux, Docker, SQL
- Mathematics & Statistics
- Data Analysis & Data Engineering
- Machine Learning & Deep Learning (PyTorch)
- Computer Vision (CNNs, ResNet18, YOLO)
- NLP → Transformers → LLMs → Embeddings → RAG → AI Agents
- Generative AI, Time Series, Recommender Systems
- MLOps (CI/CD, MLflow), FastAPI, Software Engineering

## Repository Structure

**My original projects:**
- `Sourse/` — PyTorch, CNN, scikit-learn, and computer vision experiments
- `Deep Learning/` — deep learning notes and mathematics foundations
- `mlflow/` — MLflow experiments and artifacts
- `fast/` — a FastAPI inventory CRUD project, with tests
- `ResNet18/` — ResNet18 built from scratch, fine-tuned, trained, and deployed
- `YOLO/` — YOLO object detection experiments and a real applied project plan
- `SQL/` — original `sql.sql`/`asssiment.sql` queries, now also wrapped in a full `docs.md` curriculum (01–05, notebooks, project) grounded in those same queries
- `CI/` — GitHub Actions CI/CD workflows, plus an added notebook smoke-test job

**The learning system** (see [`00_Roadmap/README.md`](./00_Roadmap/README.md) for the full map):
`00_Roadmap/`, `Python/`, `Mathematics-Statistics/`, `Linux/`, `Docker/`, `Data-Analysis/`, `Data-Engineering/`, `Machine-Learning/`, `NLP/`, `Computer-Vision/`, `LLMs/`, `RAG/`, `AI-Agents/`, `Generative-AI/`, `Time-Series/`, `Recommender-Systems/`, `MLOps/`, `FastAPI/`, `Software-Engineering/`, `Projects/`, `Exercises/`, `Notebooks/`, `Resources/`.

## Learning Notes

When I learn something new, I add code, notebooks, examples, or notes to the relevant folder. This repository is allowed to be experimental and unfinished — the learning system doesn't change that, it just gives the experimentation a map to follow and a place to land once an idea is worth keeping.

## Goals

- Understand machine learning concepts through practice
- Build and improve deep learning models
- Learn how to track and evaluate experiments
- Practice writing clear and reusable code
- Keep a record of my progress
- Follow one coherent path from fundamentals through to LLMs, RAG, and agents, instead of learning each piece in isolation
