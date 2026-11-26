# 00_Roadmap — Start Here

This folder is the control tower for the whole repository. Everything you study, build, and practice elsewhere links back to here, and this folder links out to everywhere else.

## What's in this folder

| File | Purpose |
|---|---|
| [`learning-roadmap.md`](./learning-roadmap.md) | The ordered curriculum: what to study first, what depends on what, what to build after each stage. |
| [`knowledge-map.md`](./knowledge-map.md) | A Mermaid diagram of how every subject in this repository connects to every other subject. |
| [`prerequisite-map.md`](./prerequisite-map.md) | Per-subject prerequisite lists — "before you open folder X, you should already be comfortable with Y and Z." |
| [`project-roadmap.md`](./project-roadmap.md) | Every project in [`../Projects/`](../Projects/README.md), the skills each one trains, and the order to build them in. |
| [`progress-tracker.md`](./progress-tracker.md) | A checklist you fill in yourself as you complete topics and projects. |

## How this repository is organized

Two kinds of things live in this repository, and they are kept physically separate on purpose:

1. **Your original work** — `CI/`, `Deep Learning/`, `fast/`, `mlflow/`, `ResNet18/`, `Sourse/`, `SQL/`, `YOLO/`, and the two pretrained weight files at the root (`yolo11n.pt`, `yolo26n.pt`). These are your actual code, notebooks, trained checkpoints, and experiment logs. **Nothing in this documentation system moves, renames, or rewrites these.** Where it was useful, a short `README.md` was added inside a folder that didn't have one (e.g. `SQL/README.md`), but existing notebooks, scripts, `.sql` files, and model weights are untouched.
2. **The learning system** — every other top-level folder (`Python/`, `Mathematics-Statistics/`, `Machine-Learning/`, `NLP/`, `Computer-Vision/`, `LLMs/`, `RAG/`, `MLOps/`, `FastAPI/`, etc.). These teach the concepts behind your original work, connect them to subjects you haven't started yet (like LLMs, RAG, and NLP), and point back to the real files in group 1 as worked examples wherever one exists.

A document is **repo-grounded** when it teaches directly from your own files (ResNet18 training script, the MLflow master notebook, your SQL assignments). A document is **reference material** when the topic has no code of yours yet (Linux, Docker, Data Engineering, Time-Series, Recommender Systems, AI Agents, Generative AI). Every README in a reference-material folder says so explicitly in its first paragraph, so you always know whether you're reading about something you've built or something you're about to build.

## How to actually use this

1. Read [`learning-roadmap.md`](./learning-roadmap.md) once, fully, before touching any subject folder. It tells you the order and why the order matters.
2. Open [`knowledge-map.md`](./knowledge-map.md) whenever you feel lost about "why am I learning this now" — it shows the dependency chain visually.
3. Before starting a subject, check its entry in [`prerequisite-map.md`](./prerequisite-map.md). If you're missing a prerequisite, go get it first — don't push through a topic you don't have the foundation for.
4. After finishing a subject's core concepts, go build the matching project from [`project-roadmap.md`](./project-roadmap.md) / [`../Projects/`](../Projects/README.md) before moving to the next subject. Reading is not the same as understanding; building is how you find out whether you actually understood it.
5. Update [`progress-tracker.md`](./progress-tracker.md) as you go. It is the only file in this repository that is meant to change constantly — everything else is reference material, this one is your logbook.

## The one-sentence test

For any topic in this repository, you are not done with it until you can answer, from memory, in your own words:

> **What is it → why does it exist → how does it work internally → how do I implement it → how do I use it in a real project → how do I know I actually understand it (not just recognize it)?**

That six-part chain is the backbone of every document in this repository. If a document you're reading doesn't let you answer all six for its topic, that's a gap to flag, not a gap to ignore.
