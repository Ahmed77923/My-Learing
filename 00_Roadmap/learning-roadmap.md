# Learning Roadmap

This is the ordered path through the repository. Each stage lists: what to study, what from your *own* repo already demonstrates it, what to build before moving on, and how to tell you're actually ready to move on (not just "I read it").

Stages are sequential. Branches inside a stage (e.g. Computer Vision vs NLP inside Stage 4) can be done in either order or in parallel.

---

## Stage 0 — Tooling (parallel, do anytime)

| Subject | Study | Repo evidence | Build |
|---|---|---|---|
| [Python](../Python/README.md) | Syntax → OOP → concurrency → NumPy/Pandas | Every `.py` and `.ipynb` file in this repo is written in Python | A small CLI script using argparse + type hints |
| [Linux](../Linux/README.md) | Shell, filesystem, permissions, processes, bash scripting | You run training scripts, Docker, and `mlflow server` from a terminal | A bash script that automates running `ResNet18/train.py` and archiving `outputs/` |
| [Docker](../Docker/README.md) | Containers vs VMs, Dockerfile, Compose | `CI/CD/cd.yml` already builds and pushes a Docker image | Containerize `fast/` (the FastAPI app) and run it with `docker run` |

**Ready to move on when:** you can write a 20-line Python script without looking up basic syntax, navigate a Linux filesystem and kill a stuck process from the terminal, and explain the difference between an image and a container out loud.

---

## Stage 1 — Mathematical and Data Foundations

| Subject | Study | Repo evidence | Build |
|---|---|---|---|
| [Mathematics-Statistics](../Mathematics-Statistics/README.md) | Linear algebra → calculus/optimization → probability → statistics → distributions | `Sourse/pandes.py` already uses `binom` and `uniform` distributions; `Deep Learning/Mathematics/README.md` is your own deep-dive into the DL-specific slice of this | Recompute, by hand then in NumPy, one gradient-descent step on a 1-variable quadratic |
| [SQL](../SQL/README.md) | SELECT/WHERE/ORDER BY → JOINs/GROUP BY/HAVING → subqueries/CTEs/window functions → schema design | `SQL/sql.sql` (hospital DB with `RANK() OVER`) and `SQL/asssiment.sql` (e-commerce revenue analysis) are already real, working SQL | Write 5 new queries against the hospital schema that none of your existing files already answer |
| [Data-Analysis](../Data-Analysis/README.md) | Cleaning, EDA, feature engineering, visualization, dashboards | — (reference material; no repo file does EDA yet) | Load `ResNet18/data/cifar-10-batches-py` metadata and produce one EDA notebook (class balance, sample images grid) |

**Ready to move on when:** you can derive the gradient of a simple loss function by hand, and you can write a SQL query with a window function without copying a template.

---

## Stage 2 — Machine Learning

| Subject | Study | Repo evidence | Build |
|---|---|---|---|
| [Machine-Learning](../Machine-Learning/README.md) | Supervised/unsupervised split → the sklearn workflow → classic algorithms (logistic regression, SVM) → evaluation & tuning | `Sourse/DataCampTask.py` already does L1-regularized logistic regression with `GridSearchCV`, OVR vs. softmax multinomial classification, and SVM support-vector analysis | Reproduce `DataCampTask.py`'s GridSearchCV search on a different dataset (e.g. `sklearn.datasets.load_wine`) and report the best `C` |

**Ready to move on when:** you can explain, without notes, why L1 regularization zeroes out coefficients and L2 doesn't, and why softmax regression differs from one-vs-rest.

---

## Stage 3 — Deep Learning Core

| Subject | Study | Repo evidence | Build |
|---|---|---|---|
| [Deep Learning](../Deep%20Learning/README.md) | Neurons/layers/weights → forward pass → loss functions → backprop → gradient descent & optimizers → overfitting/regularization/dropout/batchnorm → PyTorch tensors & autograd | `Sourse/PyTorch.ipynb` (tensors, autograd, `nn.Linear`, training loops, `Dataset`), `Sourse/CNN.ipynb` + `Sourse/app.py` (a `SimpleCNN` trained and deployed with Streamlit) | Train `Sourse`'s `SimpleCNN` for 5 more epochs with a different optimizer and compare the loss curve |

**Ready to move on when:** you can draw a 2-layer network's forward pass and backward pass by hand with made-up numbers and get the same gradient PyTorch's autograd gives you.

---

## Stage 4 — Applied Deep Learning (two branches, any order)

### Branch 4A — Computer Vision

| Subject | Study | Repo evidence | Build |
|---|---|---|---|
| [Computer-Vision](../Computer-Vision/README.md) | CNN internals → object detection fundamentals (IoU, NMS, mAP) → ResNet18 & residual connections → YOLO | `YOLO/note.ipynb` (IoU and NMS implemented from scratch), `ResNet18/ResNet18.ipynb` (ResNet18 built from scratch, `BasicBlock`), `ResNet18/train.py` + `Fine-tuning.ipynb` (3 real fine-tuning strategies), `YOLO/yolo-webcam/main.py` (a real-time logging detection app) | See [Project 1](../Projects/01-cv-resnet18-cifar10.md) and [Project 2](../Projects/02-yolo-realtime-detection.md) |

### Branch 4B — Natural Language Processing → LLMs → RAG → Agents

| Subject | Study | Repo evidence | Build |
|---|---|---|---|
| [NLP](../NLP/README.md) | Preprocessing → text representation (TF-IDF, Word2Vec) → traditional ML for text → DL for text (RNN/LSTM) → transformers for NLP | — (new track; connects DL above to LLMs below) | See [Project 6](../Projects/06-nlp-project-curriculum.md) |
| [LLMs](../LLMs/README.md) | Tokenization & embeddings → transformer architecture → GPT/BERT families → pretraining/fine-tuning/RLHF/LoRA → inference & sampling → prompting/tool use → evaluation/safety → running & deploying | — (new track) | A local model run with Ollama, a prompt-engineering notebook |
| [RAG](../RAG/README.md) | Why RAG → ingestion/chunking → embeddings & vector DBs → retrieval strategies → generation & citations → evaluation → advanced RAG | — (new track) | See [Project 7](../Projects/07-rag-project-curriculum.md) (8 progressive projects) |
| [AI-Agents](../AI-Agents/README.md) | Agent architectures → tool use/planning/memory → multi-agent systems | — (new track) | A tool-using agent that can query your RAG system |

**Ready to move on from Stage 4 when:** you can explain residual connections' effect on gradient flow (CV) *and* why self-attention replaced recurrence (NLP) without re-reading the docs.

---

## Stage 5 — Supporting Tracks (parallel to Stage 4)

| Subject | Study | Repo evidence |
|---|---|---|
| [Time-Series](../Time-Series/README.md) | Decomposition, classical models (ARIMA/ETS), ML/DL forecasting | — (reference material) |
| [Recommender-Systems](../Recommender-Systems/README.md) | Collaborative filtering, content-based, hybrid, deep recommenders | — (reference material) |
| [Generative-AI](../Generative-AI/README.md) | VAEs, GANs, diffusion models, generative AI for text/audio/code | — (reference material) |
| [Data-Engineering](../Data-Engineering/README.md) | ETL/ELT, pipelines, warehouses/lakes, orchestration (Airflow/Spark/Kafka) | — (reference material) |

---

## Stage 6 — Engineering and Operations

| Subject | Study | Repo evidence | Build |
|---|---|---|---|
| [Software-Engineering](../Software-Engineering/README.md) | Clean code, testing, version control, project structure | `fast/test/test_items.py` is already a real pytest suite | — |
| [FastAPI](../FastAPI/README.md) | REST fundamentals & Pydantic → building an API → testing with pytest → serving ML models | `fast/main.py` is a complete CRUD API; `ResNet18/app.py` and `Sourse/app.py` serve models through Streamlit | See [Project 5](../Projects/05-fastapi-inventory-service.md) |
| [MLOps](../MLOps/README.md) | CI/CD for ML → experiment tracking with MLflow → deployment & monitoring | `CI/CD/ci.yaml` + `cd.yml` (GitHub Actions → Docker → GHCR), `mlflow/mlflow_master_learning_notebook.ipynb` (a genuinely deep 68-cell MLflow reference you already wrote) | See [Project 4](../Projects/04-mlflow-experiment-tracking.md) |

**Ready to call yourself done with a stage when** you've completed its "Build" column, not just its "Study" column. Reading without building is the single most common way people fool themselves into thinking they understand something.

---

## What to do right now

Check [`progress-tracker.md`](./progress-tracker.md) for where you've marked yourself, or start at Stage 0/1 if this is your first pass. Re-read [`knowledge-map.md`](./knowledge-map.md) any time a topic feels disconnected from everything else — it almost never is.
