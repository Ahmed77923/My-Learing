# Orchestration, Distributed Processing, and Streaming

## Introduction

This file covers the three tools most associated with data engineering at scale: Airflow (scheduling and dependency management for pipelines), Spark (distributed processing of data too large for one machine), and Kafka (handling continuous streams of events). None appear in this repository today, but each solves a specific scaling problem that [`01-etl-elt-and-pipelines.md`](./01-etl-elt-and-pipelines.md)'s concepts eventually run into.

## Prerequisites

[`01-etl-elt-and-pipelines.md`](./01-etl-elt-and-pipelines.md), [`02-warehouses-lakes-and-modeling.md`](./02-warehouses-lakes-and-modeling.md).

## Core Concepts

### Apache Airflow — orchestration

A real pipeline usually has multiple steps with dependencies ("transform step 2 can't run until extract step 1 finishes") and needs to run on a schedule, with retries on failure and alerting when something breaks repeatedly. Airflow expresses a pipeline as a **DAG** (Directed Acyclic Graph) of tasks:

```python
from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime

with DAG("detection_pipeline", schedule="@daily", start_date=datetime(2026, 1, 1)) as dag:
    extract = PythonOperator(task_id="extract", python_callable=extract_frames)
    transform = PythonOperator(task_id="transform", python_callable=run_yolo_inference)
    load = PythonOperator(task_id="load", python_callable=load_to_warehouse)

    extract >> transform >> load   # defines the DEPENDENCY order
```

**Why "Directed Acyclic" matters precisely:** *directed* means dependencies have a clear direction (extract must finish before transform starts, not the reverse); *acyclic* means no task can depend on itself, even indirectly through a chain — a cycle would make it logically impossible to determine a valid execution order at all (which task runs first if A depends on B and B depends on A?). This is exactly the DAG discipline that makes an orchestrator able to compute a correct execution order and detect scheduling conflicts automatically.

### Apache Spark — distributed processing

When a dataset is too large to fit in one machine's memory (or processing it on one machine would take too long), Spark distributes both the data and the computation across a cluster of machines:

```python
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("DetectionAnalysis").getOrCreate()
df = spark.read.csv("detections/*.csv", header=True, inferSchema=True)
summary = df.groupBy("class_name").agg({"confidence": "avg"})
```

Notice `df.groupBy(...)` looks almost identical to pandas' `df.groupby(...)` ([`../Python/04-data-stack-numpy-pandas-viz-sklearn.md`](../Python/04-data-stack-numpy-pandas-viz-sklearn.md)) — this is deliberate; Spark's DataFrame API was designed to feel familiar to pandas/SQL users. **The real difference is underneath:** Spark automatically splits the data across many machines' memory and CPU, executing the same logical operation (`groupBy`/`agg`) as a distributed computation — pandas, by contrast, is inherently single-machine, bounded by that one machine's RAM. The practical rule: use pandas while your data comfortably fits in memory on one machine; reach for Spark specifically once it doesn't.

### Apache Kafka — streaming

Kafka is a distributed **message queue/event streaming platform**: producers publish events to named **topics**; any number of consumers can independently read from a topic, at their own pace, without the producer needing to know who's listening or waiting for them to catch up.

```text
Producer (e.g. YOLO/yolo-webcam/main.py, modified to publish instead of writing directly to CSV)
      │
      ▼
Kafka topic: "detections"
      │
      ├──► Consumer A: writes to a database/warehouse
      ├──► Consumer B: updates a live dashboard
      └──► Consumer C: triggers an alert if a specific class is detected
```

**Why this decoupling matters:** without Kafka (or something like it), `YOLO/yolo-webcam/main.py`'s own code would need to directly know about and write to every single downstream consumer (the database, the dashboard, the alerting system) — adding a new consumer would mean modifying the producer's code. With a message queue in between, the producer only ever needs to know about the topic; any number of consumers can be added or removed independently, with zero changes to the producer.

## Technical Details — when you actually need these tools, vs. when you don't

```text
Airflow needed when:   you have multiple pipeline steps with real dependencies, running on a
                       schedule, where manual re-running on failure isn't acceptable — NOT
                       needed for a single script run manually or via a simple cron job.
Spark needed when:     your data genuinely doesn't fit comfortably in one machine's memory, or
                       a computation on it would take hours on one machine — NOT needed for
                       anything pandas already handles in seconds/minutes.
Kafka needed when:     multiple INDEPENDENT consumers need the same stream of events in
                       near-real-time — NOT needed for a single producer writing to a single
                       destination, which a direct write (as your own YOLO script does) handles
                       perfectly well.
```

This is worth stating explicitly because these tools are frequently reached for by habit/resume-building rather than actual need — every one of them adds real operational complexity (a cluster to run, a scheduler to maintain) that should be justified by an actual scale or coordination problem, not adopted preemptively.

## Common Misconceptions

- **"Spark is always faster than pandas."** For data that fits comfortably in memory on one machine, pandas is often faster in practice — Spark's distributed overhead (coordinating across a cluster) only pays off once a single machine genuinely can't handle the data or computation alone.
- **"Kafka is a database."** It's a message queue/log of events, typically with a retention window, not a queryable, indexed store of current state the way a database is — consumers typically process its events and write results into an actual database or warehouse.
- **"You need Airflow/Spark/Kafka to be a 'real' data engineer."** Plenty of real, valuable data engineering work (exactly what [`01-etl-elt-and-pipelines.md`](./01-etl-elt-and-pipelines.md) and [`02-warehouses-lakes-and-modeling.md`](./02-warehouses-lakes-and-modeling.md) cover) happens at a scale where none of these three tools are actually necessary yet.

## Summary

Airflow orchestrates multi-step pipelines with dependencies as DAGs; Spark distributes processing across a cluster once data outgrows one machine; Kafka decouples event producers from any number of independent consumers for near-real-time streaming — each solves a specific scaling problem, and each adds real operational complexity that should be justified by that problem actually existing, not adopted by default.

## Practice

[`../Exercises/data-engineering.md`](../Exercises/data-engineering.md) — sketch an Airflow DAG (on paper) for a daily pipeline that re-runs `ResNet18/train.py` and archives results, using [`../Linux/04-bash-scripting-and-troubleshooting.md`](../Linux/04-bash-scripting-and-troubleshooting.md)'s archiving script as the task logic.
