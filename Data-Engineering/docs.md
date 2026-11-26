# Data Engineering

Theory and practice for moving data reliably from messy sources into something analyzable: extraction, transformation, loading, modeling, and orchestration.

## Theory

- [01 — ETL/ELT and Pipelines](./01-etl-elt-and-pipelines.md)
- [02 — Warehouses, Lakes, and Modeling](./02-warehouses-lakes-and-modeling.md)
- [03 — Orchestration, Spark, and Kafka](./03-orchestration-spark-and-kafka.md)

## Practical Implementation

- [ETL Pipeline](./etl_pipeline.ipynb) — extract from messy multi-source CSVs, validate/transform, load into a SQLite warehouse table, with a data-quality report.
- [Data Modeling and Warehousing](./data_modeling_and_warehousing.ipynb) — star schema (fact + dimensions) built from the ETL output, with analytical queries.
- [Batch Processing and APIs](./batch_processing_and_apis.ipynb) — chunked batch processing of a larger dataset, plus a real local HTTP API extracted with `urllib`.

## Labs

- [Orchestration Concepts (Spark/Kafka, Docker Compose)](./labs/orchestration_concepts/README.md) — a runnable Compose stack for Kafka+Zookeeper, documented but **not executed in this session** (requires pulling large images). Run it yourself when you have bandwidth.

## Exercises

- [Data Engineering Exercises](../Exercises/data-engineering.md)
