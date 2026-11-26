# Data Warehouses, Lakes, and Data Modeling

## Introduction

Once data is flowing through a pipeline ([`01-etl-elt-and-pipelines.md`](./01-etl-elt-and-pipelines.md)), it needs somewhere structured to land. This file covers the storage architectures and the schema-design choices that make that landed data actually usable for analysis later.

## Prerequisites

[`01-etl-elt-and-pipelines.md`](./01-etl-elt-and-pipelines.md), [`../SQL/04-database-design-and-optimization.md`](../SQL/04-database-design-and-optimization.md) (normalization).

## Core Concepts

### Data warehouses, lakes, and lakehouses

```text
Data warehouse:  stores STRUCTURED, already-modeled data (tables with defined schemas),
                 optimized for fast analytical SQL queries. Schema is enforced on write —
                 you have to know your schema before loading data in.

Data lake:        stores RAW data in its native format (files — CSV, JSON, images, video),
                 schema is applied on READ, not on write. More flexible, cheaper storage, but
                 requires more discipline to keep organized and queryable (an undisciplined
                 lake becomes a "data swamp" — files nobody can find or trust the meaning of).

Data lakehouse:   combines both — raw data lands in lake-style storage, but with warehouse-like
                 structure, schema enforcement, and transaction guarantees layered on top
                 (e.g. via formats like Delta Lake or Apache Iceberg).
```

**A concrete, direct connection to this repository:** `ResNet18/data/cifar-10-batches-py` and `YOLO`'s pretrained weight files are raw, unmodeled binary artifacts sitting in the filesystem — structurally, this is a tiny data lake. `SQL/`'s hospital and e-commerce schemas (`patients`, `visits`, `orders`) are structured, modeled tables — structurally, a tiny data warehouse. Most real organizations need both: raw assets (model weights, images, logs) in lake-style storage, and structured, queryable business data in a warehouse.

### Data modeling: star and snowflake schemas

A **star schema** organizes a warehouse around one central **fact table** (the measurable events — e.g. `visits`, or `order_items`) surrounded by **dimension tables** (the descriptive context — `patients`, `doctors`, `products`):

```text
            dim_patients
                 │
dim_doctors ─── fact_visits ─── dim_treatment_type
                 │
            dim_dates
```

This is directly recognizable in your own [`../SQL/02-joins-and-aggregation.md`](../SQL/02-joins-and-aggregation.md): `visits` is the fact table (each row is a measurable event — one visit), `patients` and `doctors` are dimension tables providing descriptive context about *who* was involved. A **snowflake schema** is the same idea with dimension tables further normalized into sub-dimensions (e.g. `doctors` splitting into `doctors` + a separate `specializations` table) — trading some query simplicity for stricter normalization ([`../SQL/04-database-design-and-optimization.md`](../SQL/04-database-design-and-optimization.md)).

```text
Star schema:      dimensions are flat/denormalized — simpler queries (fewer joins), some
                  redundancy (e.g. "Cardiology" spelled out on every doctor row with that
                  specialization)
Snowflake schema:  dimensions are further normalized — less redundancy, more joins needed
                  per query
```

### Data quality, as a deliberate practice

```text
Validity:      does a value fall within an allowed/expected range (confidence between 0 and 1)?
Completeness:  are required fields actually populated (not silently NULL)?
Consistency:   does the same real-world entity look the same across different tables/sources
              (the customer_id vs. customer_unique_id trap from
              ../SQL/05-business-analytics-case-study.md is EXACTLY a consistency failure)?
Timeliness:    is the data current enough for its intended use (../Data-Engineering/
              01-etl-elt-and-pipelines.md's freshness monitoring)?
```

Data quality checks are usually implemented as automated assertions run as part of the pipeline itself (e.g. "reject this batch if more than 5% of rows have a NULL `patient_id`") — the same CI-style "fail loudly, automatically" philosophy from [`../MLOps/01-ci-cd-for-ml.md`](../MLOps/01-ci-cd-for-ml.md), applied to data instead of code.

## Common Misconceptions

- **"A data lake is just a data warehouse with a different name."** Schema-on-write (warehouse) vs. schema-on-read (lake) is a fundamental structural difference in when and how strictly structure is enforced, not a naming preference.
- **"Snowflake schemas are always better because they're more normalized."** More joins per query is a real cost — star schemas are often deliberately preferred in analytical warehouses specifically because query simplicity and speed matter more there than storage redundancy does.
- **"Data quality is something you check once, manually, after loading."** Treating it as an automated, continuous pipeline check (like the examples above) catches problems far earlier and far more reliably than periodic manual spot-checks.

## Summary

Warehouses enforce schema on write and optimize for structured analytical queries; lakes store raw data flexibly with schema enforced on read; lakehouses combine both; star/snowflake schemas organize warehouse data around fact and dimension tables, trading query simplicity against normalization; data quality is best enforced as an automated, continuous pipeline check, not a manual afterthought.

## Next

[`03-orchestration-spark-and-kafka.md`](./03-orchestration-spark-and-kafka.md).

## Practice

[`../Exercises/data-engineering.md`](../Exercises/data-engineering.md).
