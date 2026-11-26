# ETL, ELT, and Data Pipelines

## Introduction

A **data pipeline** is a defined, repeatable sequence of steps that moves data from a source to a destination, transforming it along the way. This file covers the standard patterns for structuring that movement, and the batch-vs-streaming choice that shapes everything downstream.

## Prerequisites

[`../SQL/README.md`](../SQL/README.md).

## Core Concepts

### ETL vs. ELT

```text
ETL (Extract, Transform, Load):
    Extract from source → TRANSFORM in a separate processing step → Load the clean result
    into the destination. Transformation happens BEFORE loading — the destination only ever
    sees clean, modeled data.

ELT (Extract, Load, Transform):
    Extract from source → Load the RAW data directly into the destination → TRANSFORM inside
    the destination itself (using the destination's own compute, e.g. a data warehouse running
    SQL transformations on data it already holds).
```

**Why ELT has become more common with modern cloud data warehouses:** warehouses like Snowflake/BigQuery have become cheap and powerful enough to do the transformation step themselves, directly in SQL, against raw loaded data — this avoids needing a separate transformation engine/step and gives analysts direct access to raw data for ad-hoc exploration (useful for [`../Data-Analysis/01-data-cleaning-and-eda.md`](../Data-Analysis/01-data-cleaning-and-eda.md)-style investigation) in addition to the cleaned, modeled version.

### A pipeline, concretely — extending your own YOLO logging into a real pipeline

```text
Extract:    read frames from a webcam/camera feed (../YOLO/yolo-webcam/main.py already does this)
Transform:  run YOLO inference, compute derived features (box_area, center_x/y — already done
            in that same file), filter out low-confidence noise, standardize timestamps
Load:        write to detections.csv (what your file already does) — a REAL pipeline would
            instead load into a proper database or warehouse table, not a local CSV, so
            multiple consumers (a dashboard, ../Data-Analysis/ queries, a retraining job)
            can all reliably read from one well-defined location
```

Your own `YOLO/yolo-webcam/main.py` is, structurally, a complete small ETL pipeline already — it's just missing the "Load into a shared, queryable destination" step that a production version would add, in favor of simpler local CSV files, which is a perfectly reasonable choice for a single-session logging script, but a real limitation the moment you want several people or jobs to consume the same data reliably.

### Batch vs. streaming processing

```text
Batch:      process accumulated data in scheduled chunks (hourly, daily). Simpler to build and
            reason about; introduces latency equal to the batch interval (data isn't available
            until the next scheduled run processes it).

Streaming:   process each record as it arrives, continuously. Lower latency (near-real-time),
            but meaningfully more complex to build correctly (out-of-order events, exactly-once
            processing guarantees, backpressure when consumers can't keep up with producers).
```

`YOLO/yolo-webcam/main.py` is architecturally closer to streaming (processing each frame as it arrives, continuously) but with a batch-style checkpoint (`if frame_id % 30 == 0:` periodically flushing accumulated results to CSV) — a hybrid pattern that's actually common in practice: stream the processing, batch the durable writes, trading off write frequency against the risk of losing more unsaved data if the process crashes between checkpoints.

### Data pipeline monitoring

The same operational concerns as [`../MLOps/03-model-deployment-and-monitoring.md`](../MLOps/03-model-deployment-and-monitoring.md), applied to a pipeline instead of a deployed model:

```text
Freshness:   is data arriving on the expected schedule, or has the pipeline silently stalled?
Volume:      is the pipeline processing a RANGE of record counts consistent with past runs, or
            did something upstream break and send far fewer (or more) records than expected?
Schema:      did an upstream source change its data format/columns without warning,
            silently breaking a downstream transformation step that assumed the old schema?
```

A pipeline that fails *loudly* (an alert, a failed job) is far preferable to one that fails *silently* (keeps running, but on corrupted or incomplete data) — this is the same philosophy as [`../MLOps/01-ci-cd-for-ml.md`](../MLOps/01-ci-cd-for-ml.md)'s CI catching problems automatically rather than relying on someone noticing manually.

## Common Misconceptions

- **"ELT means you no longer need to clean/validate data at all."** It only changes *where* transformation happens (inside the warehouse vs. in a separate step) — data quality checks ([`02-warehouses-lakes-and-modeling.md`](./02-warehouses-lakes-and-modeling.md)) are still necessary either way.
- **"Streaming is strictly better than batch because it's lower latency."** It's meaningfully more complex to build and operate correctly — batch is the right, simpler choice whenever near-real-time freshness genuinely isn't required by the use case.
- **"A pipeline that's still running without errors is working correctly."** It can run error-free while silently processing stale, incomplete, or malformed data — this is exactly why freshness/volume/schema monitoring exists as a *separate* check from "did the job crash."

## Summary

ETL transforms before loading; ELT loads raw data and transforms inside the destination; batch processing trades latency for simplicity, streaming trades complexity for near-real-time results; monitoring a pipeline needs freshness/volume/schema checks, not just "did it crash," to catch silent failures.

## Next

[`02-warehouses-lakes-and-modeling.md`](./02-warehouses-lakes-and-modeling.md).

## Practice

[`../Exercises/data-engineering.md`](../Exercises/data-engineering.md).
