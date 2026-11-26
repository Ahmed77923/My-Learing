# Project 7: RAG Project Curriculum (8 Progressive Projects)

Each project builds on the last — do not skip to a framework (LangChain/LlamaIndex) before building the from-scratch version first, per [`../RAG/README.md`](../RAG/README.md)'s ground rule.

---

## 7.1 Basic Semantic Search From Scratch

**Problem statement:** given a small collection of text documents, find the most relevant ones to a query, using embeddings — no framework, no vector database.
**Architecture:** embed every document once (offline) → embed the query → cosine similarity against every document → rank. Exactly [`../RAG/02-embeddings-and-vector-databases.md`](../RAG/02-embeddings-and-vector-databases.md)'s naive linear scan.
**Tools:** `sentence-transformers`, NumPy.
**Implementation steps:** read [`../RAG/00-why-rag-and-architecture.md`](../RAG/00-why-rag-and-architecture.md) and [`02-embeddings-and-vector-databases.md`](../RAG/02-embeddings-and-vector-databases.md) → embed every `.md` file in this repository's `../Computer-Vision/` folder → implement the naive search function from that file yourself, by hand → query it with a few questions you already know the answer to.
**Testing:** verify a query about "residual connections" actually ranks [`../Computer-Vision/03-architectures-resnet18.md`](../Computer-Vision/03-architectures-resnet18.md) highest.
**Common errors:** using raw dot product on unnormalized embeddings instead of cosine similarity.
**Improvements:** compare against [Project 5 of the NLP curriculum](./06-nlp-project-curriculum.md)'s TF-IDF similarity on the same queries — note where each approach wins.
**What I learned:** *fill in after completing.*

---

## 7.2 Search Over a PDF Document Collection

**Problem statement:** extend 7.1 to real PDFs, confronting actual parsing and chunking problems.
**Architecture:** PDF parsing → cleaning → chunking → embedding → the same search from 7.1, now at chunk granularity instead of whole-document granularity.
**Tools:** `pypdf`, `sentence-transformers`.
**Implementation steps:** read [`../RAG/01-ingestion-and-chunking.md`](../RAG/01-ingestion-and-chunking.md) → find 2-3 real PDFs (research papers, manuals) → extract text → spot-check the extraction against the original (watch for scrambled columns/tables) → chunk with overlap → embed → search.
**Testing:** manually verify at least one chunk boundary doesn't awkwardly split a sentence that matters for a test query's answer.
**Common errors:** trusting PDF extraction blindly without spot-checking — this is the single most likely silent failure point, per [`../RAG/01-ingestion-and-chunking.md`](../RAG/01-ingestion-and-chunking.md).
**Improvements:** try two different chunk sizes and compare retrieval quality on the same test queries.
**What I learned:** *fill in after completing.*

---

## 7.3 PDF Question-Answering System

**Problem statement:** extend 7.2 to actually answer questions, not just retrieve relevant chunks.
**Architecture:** 7.2's retrieval → context construction → prompt construction → LLM generation ([`../RAG/04-generation-and-citations.md`](../RAG/04-generation-and-citations.md)).
**Tools:** 7.2's stack + an LLM (local via Ollama, [`../LLMs/08-running-and-deploying-llms.md`](../LLMs/08-running-and-deploying-llms.md), or a hosted API).
**Implementation steps:** read [`../RAG/04-generation-and-citations.md`](../RAG/04-generation-and-citations.md) → build the context-construction and prompt-construction functions from that file → wire retrieval → prompt → generate.
**Testing:** ask a question the PDFs genuinely don't cover — confirm the system says so, rather than hallucinating an answer (the explicit prompt instruction from that file).
**Common errors:** omitting the "say so if the sources don't cover this" instruction and getting confident, unfounded answers as a result.
**Improvements:** add the low temperature setting from [`../LLMs/05-inference-and-sampling.md`](../LLMs/05-inference-and-sampling.md) and compare answer consistency against a higher temperature on the same question asked 3 times.
**What I learned:** *fill in after completing.*

---

## 7.4 RAG With Citations

**Problem statement:** extend 7.3 so every claim in the answer traces back to a specific, verifiable source chunk.
**Architecture:** 7.3 + the `[Source N]` labeling and citation-extraction pattern from [`../RAG/04-generation-and-citations.md`](../RAG/04-generation-and-citations.md).
**Tools:** same as 7.3.
**Implementation steps:** label each retrieved chunk with a source marker before building the prompt → instruct the model explicitly to cite → parse citations back out of the generated answer → display the answer with clickable/referenced sources.
**Testing:** for 10 test questions, manually check whether each cited source ACTUALLY supports the claim next to it — this is you doing [`../RAG/05-evaluation.md`](../RAG/05-evaluation.md)'s faithfulness check by hand, before automating it in 7.5.
**Common errors:** assuming citation presence means citation correctness (the exact gap [`../RAG/04-generation-and-citations.md`](../RAG/04-generation-and-citations.md) and [`05-evaluation.md`](../RAG/05-evaluation.md) both flag).
**Improvements:** surface a confidence/similarity score alongside each citation so a user can judge source relevance themselves.
**What I learned:** *fill in after completing.*

---

## 7.5 RAG Evaluation Pipeline

**Problem statement:** automate what you did manually in 7.4 — systematically measure retrieval quality and faithfulness across a test set, not just a few spot checks.
**Architecture:** [`../RAG/05-evaluation.md`](../RAG/05-evaluation.md)'s full breakdown: a labeled (query, relevant chunk IDs) test set for retrieval metrics, plus an LLM-as-judge faithfulness/relevance check for generation.
**Tools:** your 7.4 pipeline + an LLM for judging.
**Implementation steps:** read [`../RAG/05-evaluation.md`](../RAG/05-evaluation.md) in full → build a 15-20 question test set with known-relevant source chunks → compute precision@k/recall@k → write an LLM-as-judge prompt that scores faithfulness given (context, answer) pairs → run the full breakdown and categorize every failure using that file's four-quadrant diagnostic (bad retrieval vs. bad generation).
**Testing:** the "test" here IS the deliverable — but validate your LLM-judge against a handful of cases you've manually graded yourself, to confirm the judge's scores roughly agree with your own judgment.
**Common errors:** tracking only one blended score instead of the separate retrieval/faithfulness/relevance breakdown, losing the ability to diagnose WHERE a failure came from.
**Improvements:** use this pipeline to A/B test two different chunk sizes from 7.2, with a real, quantified answer instead of a guess.
**What I learned:** *fill in after completing.*

---

## 7.6 Hybrid Retrieval With Reranking

**Problem statement:** improve retrieval quality using the full toolkit from [`../RAG/03-retrieval-strategies.md`](../RAG/03-retrieval-strategies.md) — BM25, hybrid fusion, and cross-encoder reranking — and measure the improvement using 7.5's evaluation pipeline.
**Architecture:** semantic search (7.1) + BM25 search → RRF fusion → cross-encoder reranking → top-k to generation.
**Tools:** `rank_bm25` (or similar), a cross-encoder model (e.g. from `sentence-transformers`).
**Implementation steps:** read [`../RAG/03-retrieval-strategies.md`](../RAG/03-retrieval-strategies.md) → implement BM25 search over the same corpus from 7.2 → implement RRF to combine it with semantic search → add a reranking step over the combined top-50 → re-run 7.5's evaluation pipeline on this new retrieval stage, holding generation constant, to isolate the retrieval improvement specifically.
**Testing:** confirm the reranked results actually improve precision@k over semantic-only retrieval on your 7.5 test set — don't just assume it helped.
**Common errors:** changing retrieval AND generation at once, making it impossible to attribute any evaluation score change to the retrieval improvement specifically.
**Improvements:** add query expansion or multi-query retrieval from the same file and measure the additional effect.
**What I learned:** *fill in after completing.*

---

## 7.7 Advanced RAG Application Using FastAPI

**Problem statement:** wrap 7.6's full pipeline behind a real API, following [`../FastAPI/README.md`](../FastAPI/README.md)'s patterns directly, using [Project 5](./05-fastapi-inventory-service.md) as your structural template.
**Architecture:** `POST /query` endpoint → runs the full ingestion-once/retrieve-and-generate-per-request pipeline → `response_model` enforcing a structured `{answer, citations}` response ([`../FastAPI/01-rest-fundamentals-and-pydantic.md`](../FastAPI/01-rest-fundamentals-and-pydantic.md)).
**Tools:** FastAPI, pytest, your 7.6 pipeline.
**Implementation steps:** read [`../FastAPI/02-building-the-api.md`](../FastAPI/02-building-the-api.md) and [`03-testing-with-pytest.md`](../FastAPI/03-testing-with-pytest.md) → define Pydantic request/response models → wire the endpoint → write `TestClient` tests covering both a normal query and a query with no relevant sources (should return the "insufficient sources" response, not a hallucinated one, per [`../RAG/04-generation-and-citations.md`](../RAG/04-generation-and-citations.md)).
**Testing:** exactly [`../FastAPI/03-testing-with-pytest.md`](../FastAPI/03-testing-with-pytest.md)'s discipline — test the "sources insufficient" failure path explicitly, not just the happy path.
**Common errors:** reloading the embedding model or re-ingesting documents on every request instead of once at startup (the same mistake flagged in [`../FastAPI/04-serving-ml-models.md`](../FastAPI/04-serving-ml-models.md)).
**Improvements:** add request logging (query, retrieved chunk IDs, answer) directly, setting up for 7.8's monitoring.
**What I learned:** *fill in after completing.*

---

## 7.8 Production RAG With Monitoring

**Problem statement:** take 7.7's API to a genuinely production-oriented state — continuous evaluation, monitoring, and a path to update the knowledge base without downtime.
**Architecture:** 7.7 + request/response logging ([`../MLOps/03-model-deployment-and-monitoring.md`](../MLOps/03-model-deployment-and-monitoring.md)) + a scheduled job re-running 7.5's evaluation pipeline against the logged real queries + incremental re-ingestion for new/updated documents ([`../RAG/01-ingestion-and-chunking.md`](../RAG/01-ingestion-and-chunking.md)'s pipeline discipline).
**Tools:** 7.7's stack + a simple scheduler (cron, or [`../Data-Engineering/03-orchestration-spark-and-kafka.md`](../Data-Engineering/03-orchestration-spark-and-kafka.md)'s Airflow for the ambitious version).
**Implementation steps:** read [`../MLOps/03-model-deployment-and-monitoring.md`](../MLOps/03-model-deployment-and-monitoring.md) and [`../RAG/06-advanced-rag-and-deployment.md`](../RAG/06-advanced-rag-and-deployment.md)'s production section → add structured logging to every request → build a small dashboard (or even just a periodic report, [`../Data-Analysis/03-business-analytics-and-dashboards.md`](../Data-Analysis/03-business-analytics-and-dashboards.md)) over the logged faithfulness/relevance scores over time → implement incremental ingestion (only re-embed new/changed documents, not the whole corpus) and verify it with a real document update.
**Testing:** simulate a document update and confirm only that document's chunks get re-embedded, not the entire corpus — directly testing the incrementality, not just correctness.
**Common errors:** re-ingesting the entire corpus on every update (works, but doesn't scale, and defeats the purpose of this final project step); no rollback path if a prompt or retrieval change regresses quality.
**Improvements:** containerize the whole thing with [`../Docker/03-volumes-networking-and-compose.md`](../Docker/03-volumes-networking-and-compose.md)'s Compose pattern (API + vector database as two services).
**What I learned:** *fill in after completing — this is the capstone of the entire RAG track: what's the single biggest operational concern you didn't anticipate until building this stage?*
