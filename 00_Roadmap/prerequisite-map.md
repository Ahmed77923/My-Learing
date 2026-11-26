# Prerequisite Map

A quick lookup table: before opening a subject folder, check this entry. If you're missing something listed, go get it first — the docs in that folder will assume you have it.

| Subject | Hard prerequisites | Soft (helpful, not blocking) |
|---|---|---|
| [Python](../Python/README.md) | None | — |
| [Linux](../Linux/README.md) | None | Python |
| [Docker](../Docker/README.md) | Linux (shell basics) | Python, FastAPI |
| [Mathematics-Statistics](../Mathematics-Statistics/README.md) | High-school algebra | Python (for NumPy examples) |
| [SQL](../SQL/README.md) | None | — |
| [Data-Analysis](../Data-Analysis/README.md) | Python, basic statistics (mean/variance) | SQL |
| [Data-Engineering](../Data-Engineering/README.md) | Python, SQL | Docker, Linux |
| [Machine-Learning](../Machine-Learning/README.md) | Python, linear algebra, probability/statistics | Data-Analysis |
| [Deep Learning](../Deep%20Learning/README.md) | Machine-Learning, linear algebra, calculus (derivatives/chain rule) | — |
| [NLP](../NLP/README.md) | Machine-Learning (text classification uses it directly), Deep Learning (for the RNN/LSTM/transformer sections) | — |
| [Computer-Vision](../Computer-Vision/README.md) | Deep Learning (CNNs, backprop) | NLP (for contrasting attention) |
| [LLMs](../LLMs/README.md) | NLP (tokenization, embeddings, transformers), Deep Learning | Computer-Vision (multimodal models reuse CNN/ViT ideas) |
| [RAG](../RAG/README.md) | LLMs (prompting, embeddings), basic information retrieval concepts (nice to pick up inside RAG/02) | SQL (for hybrid/keyword search comparisons) |
| [AI-Agents](../AI-Agents/README.md) | LLMs, RAG (agents usually call a retrieval tool) | Software-Engineering (agents are software with more moving parts) |
| [Generative-AI](../Generative-AI/README.md) | Deep Learning, probability (VAEs need it directly) | Computer-Vision (diffusion is mostly used for images) |
| [Time-Series](../Time-Series/README.md) | Statistics, basic ML | Deep Learning (for the DL-forecasting section) |
| [Recommender-Systems](../Recommender-Systems/README.md) | Machine-Learning, linear algebra (matrix factorization) | Deep Learning (for neural recommenders) |
| [MLOps](../MLOps/README.md) | Machine-Learning or Deep Learning (you need a model to operate on), Git basics | Docker, FastAPI, Linux |
| [FastAPI](../FastAPI/README.md) | Python (functions, type hints, decorators) | Software-Engineering (testing), Docker (deployment) |
| [Software-Engineering](../Software-Engineering/README.md) | Python | Git (used throughout, assumed from your `git status`) |

## Reading this table

- **Hard prerequisite** = the document will use terms and assume comfort with this topic without re-explaining it. Skipping it means you'll be looking up basics mid-document, which breaks flow and retention.
- **Soft prerequisite** = helpful context that makes examples click faster, but the document re-explains enough to follow without it.

## The shortcut version

If you only remember one ordering rule, remember this chain, which is the spine of [`learning-roadmap.md`](./learning-roadmap.md):

```text
Python + Math  →  SQL/Data-Analysis  →  Machine-Learning  →  Deep Learning  →  { Computer-Vision | NLP → LLMs → RAG → AI-Agents }
                                                           ↘  MLOps/FastAPI (operational layer, needed once you have any trained model)
```
