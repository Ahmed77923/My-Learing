# Data Engineering

**Status: reference material.** No file in this repository builds a data pipeline today, but [`../YOLO/yolo-webcam/main.py`](../YOLO/yolo-webcam/main.py)'s periodic-checkpoint CSV writing is a small, real instance of the same concerns this folder covers at scale.

## What's here

| File | Covers |
|---|---|
| [`01-etl-elt-and-pipelines.md`](./01-etl-elt-and-pipelines.md) | Data engineering fundamentals, ETL vs. ELT, batch vs. streaming processing, data pipeline monitoring |
| [`02-warehouses-lakes-and-modeling.md`](./02-warehouses-lakes-and-modeling.md) | Data warehouses, lakes, lakehouses, data modeling, star/snowflake schema, data quality |
| [`03-orchestration-spark-and-kafka.md`](./03-orchestration-spark-and-kafka.md) | Orchestration (Airflow), distributed processing (Spark), streaming (Kafka) |

## Data Analysis vs. Data Science vs. Data Engineering — the distinction worth being precise about

```text
Data Analysis:     answers specific business questions from existing, already-accessible data
                   (../Data-Analysis/README.md)
Data Science:      builds predictive/statistical models from data (../Machine-Learning/,
                   ../Deep Learning/)
Data Engineering:  builds and maintains the SYSTEMS that reliably get data from its source to
                   wherever analysts/scientists/models can actually use it (this folder)
```

Without data engineering, the first two disciplines are working from whatever data happens to already be conveniently available — data engineering is what makes "a reliable, current, correctly-structured dataset exists to analyze" true in the first place, at any real scale.

## Prerequisites

[`../SQL/README.md`](../SQL/README.md), [`../Python/README.md`](../Python/README.md).

## Practice

[`../Exercises/data-engineering.md`](../Exercises/data-engineering.md).
