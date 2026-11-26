# Knowledge Map

This is the dependency graph for the entire repository: every arrow means "the thing above should be comfortable before the thing below." It is not a strict waterfall — you can start Linux or Docker in parallel with anything — but within a branch (e.g. the AI branch), the order matters.

## The full map

```mermaid
flowchart TD
    PY["Python/<br/>syntax, OOP, concurrency, NumPy/Pandas"]
    LIN["Linux/<br/>shell, permissions, processes, bash"]
    MATH["Mathematics-Statistics/<br/>linear algebra, calculus, probability, statistics"]
    SQLT["SQL/<br/>SELECT → joins → window functions"]

    PY --> MATH
    PY --> SQLT
    LIN -.optional, parallel.-> PY

    MATH --> ML["Machine-Learning/<br/>supervised/unsupervised, sklearn workflow"]
    SQLT --> DA["Data-Analysis/<br/>cleaning, EDA, feature engineering"]
    DA --> ML

    ML --> DL["Deep Learning/<br/>neural nets, backprop, PyTorch"]
    DA --> DE["Data-Engineering/<br/>ETL, pipelines, warehouses"]

    DL --> NLP["NLP/<br/>text preprocessing → representations → DL for text"]
    DL --> CV["Computer-Vision/<br/>CNNs → ResNet18 → YOLO"]
    DL --> TS["Time-Series/<br/>forecasting"]
    DL --> GEN["Generative-AI/<br/>VAEs, GANs, diffusion"]
    ML --> REC["Recommender-Systems/<br/>collaborative & content filtering"]

    NLP --> TRANS["Transformers<br/>(taught inside NLP/06 and LLMs/02)"]
    TRANS --> LLM["LLMs/<br/>pretraining → fine-tuning → inference → deployment"]
    LLM --> EMB["Embeddings<br/>(taught inside LLMs/01 and RAG/03)"]
    EMB --> RAG["RAG/<br/>ingestion → retrieval → generation → evaluation"]
    RAG --> AGENT["AI-Agents/<br/>tool use, planning, memory, multi-agent"]
    LLM --> AGENT

    ML --> MLOPS["MLOps/<br/>CI/CD, experiment tracking, deployment, monitoring"]
    DL --> MLOPS
    PY --> SWE["Software-Engineering/<br/>clean code, testing, version control"]
    SWE --> API["FastAPI/<br/>REST APIs, Pydantic, pytest, serving ML models"]
    API --> MLOPS

    LIN --> DOCKER["Docker/<br/>containers, Dockerfiles, Compose"]
    DOCKER --> MLOPS

    classDef grounded fill:#1f6feb,stroke:#0d419d,color:#fff;
    classDef reference fill:#6e7781,stroke:#484f58,color:#fff;
    classDef newtrack fill:#8957e5,stroke:#5a32a3,color:#fff;

    class ML,DL,CV,SQLT,MLOPS,API grounded
    class PY,LIN,MATH,DA,DE,TS,REC,GEN,SWE,DOCKER reference
    class NLP,LLM,RAG,AGENT newtrack
```

**Legend:**
- **Blue** = directly grounded in your existing repo files (ResNet18, YOLO, MLflow notebooks, SQL assignments, FastAPI project).
- **Purple** = the AI path you explicitly asked to add (NLP → Transformers → LLMs → Embeddings → RAG → Agents) — new content, written to connect tightly to the blue nodes (NLP and Computer-Vision both sit on top of Deep Learning; LLMs reuse the Transformer material NLP introduces).
- **Gray** = reference-material subjects with no code of yours yet (Python, Linux, Mathematics-Statistics, Data-Analysis, Data-Engineering, Time-Series, Recommender-Systems, Generative-AI, Software-Engineering, Docker). Still built with real depth, just explicitly flagged as "general knowledge, not yet applied in this repo" in each README.

## Why the AI branch is drawn the way it is

A lot of people try to jump straight to "LLMs" or "RAG" without the chain underneath them. The map is explicit about why that fails:

```text
Deep Learning (what a neural network is, how it trains)
      ↓
NLP (how you turn text into something a neural network can train on)
      ↓
Transformers (the specific architecture that made modern NLP and LLMs possible)
      ↓
LLMs (transformers scaled up, pretrained on next-token prediction, then fine-tuned)
      ↓
Embeddings (a byproduct of language models: text → vectors that capture meaning)
      ↓
RAG (use those embeddings to retrieve relevant text and feed it to an LLM at inference time)
      ↓
AI Agents (an LLM that can call tools, retrieve from RAG, and plan multi-step tasks)
```

If you only read [`LLMs/`](../LLMs/README.md) and skip [`NLP/`](../NLP/README.md), you'll be able to recite "attention is all you need" without being able to explain why tokenization exists or why embeddings have the geometric properties RAG depends on. Follow the arrows.

## Cross-links from this map

- Full written roadmap with stages and projects: [`learning-roadmap.md`](./learning-roadmap.md)
- Per-subject prerequisite checklists: [`prerequisite-map.md`](./prerequisite-map.md)
- What to build at each stage: [`project-roadmap.md`](./project-roadmap.md)
- A narrower, AI-specific version of this same diagram with more detail: [`../Resources/README.md`](../Resources/README.md) and [`../LLMs/README.md`](../LLMs/README.md#how-llms-connect-to-everything-else)
