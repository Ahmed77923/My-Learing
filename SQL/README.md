# SQL

Practical notebooks + full index: [`docs.md`](./docs.md).

**Status: repo-grounded.** Your own `sql.sql` and `asssiment.sql` in this folder are real, working queries — the curriculum below is built directly from them, not from generic textbook examples.

## What's here

| File | Covers | Grounded in |
|---|---|---|
| [`01-fundamentals-select-where-orderby.md`](./01-fundamentals-select-where-orderby.md) | Databases, tables, SELECT, WHERE, ORDER BY, LIMIT, DISTINCT | `sql.sql` queries 1–3 |
| [`02-joins-and-aggregation.md`](./02-joins-and-aggregation.md) | JOIN types, GROUP BY, HAVING, aggregations | `sql.sql` queries 4–21 (the hospital database) |
| [`03-subqueries-ctes-window-functions.md`](./03-subqueries-ctes-window-functions.md) | Subqueries, CTEs, window functions (`RANK() OVER`), ranking, partitioning | `sql.sql` query 15 and the average-visits subquery |
| [`04-database-design-and-optimization.md`](./04-database-design-and-optimization.md) | Schema design, normalization, indexes, query optimization, execution plans, ACID/transactions | General reference — your files don't yet demonstrate indexing or EXPLAIN plans, flagged inline |
| [`05-business-analytics-case-study.md`](./05-business-analytics-case-study.md) | Applying all of the above to a real analytics problem | `asssiment.sql` (e-commerce revenue/delivery/customer analysis) |

Your original files, unchanged: [`sql.sql`](./sql.sql), [`asssiment.sql`](./asssiment.sql).

## The two schemas you're actually working with

**Hospital DB** (`sql.sql`): `patients`, `doctors`, `visits`, `treatment` — plus a small `department/student/course/enrollment/grades` university schema later in the same file, used for a separate exam-practice section.

**E-commerce DB** (`asssiment.sql`): `orders`, `order_payments`, `order_items`, `products`, `customers` — this is the schema structure used by the Brazilian E-Commerce (Olist) public dataset on Kaggle; recognizing that lets you look up the full schema if you ever want to run these queries against real data.

## Why SQL comes this early in the roadmap

Every other track in this repository eventually needs to pull structured data from somewhere: feature engineering in [Machine-Learning](../Machine-Learning/README.md), RAG metadata filters in [RAG](../RAG/03-retrieval-strategies.md), and experiment metadata in [MLOps](../MLOps/01-ci-cd-for-ml.md) (MLflow's own backend store is literally a SQL database — see `mlflow/mlruns.db`). SQL is infrastructure, not a one-off subject.

## Prerequisites

None. See [`../00_Roadmap/prerequisite-map.md`](../00_Roadmap/prerequisite-map.md).

## Practice

Exercises (beginner → advanced, solutions kept separate so you actually try first): [`../Exercises/sql.md`](../Exercises/sql.md) / [`../Exercises/solutions/sql-solutions.md`](../Exercises/solutions/sql-solutions.md).
