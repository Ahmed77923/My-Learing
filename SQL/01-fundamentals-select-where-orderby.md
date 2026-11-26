# SQL Fundamentals: SELECT, WHERE, ORDER BY

## Introduction

### What is SQL?

SQL (Structured Query Language) is the language used to ask relational databases for data, or to change the data they hold. A relational database stores data in **tables** — a table is a grid of **rows** (one record each, e.g. one patient) and **columns** (one attribute each, e.g. `name`, `gender`, `dob`).

### Why does it exist?

Before SQL (and the relational model it's built on), applications stored data in ad-hoc files and had to write custom code to search, filter, and join that data. SQL standardized this: you describe *what* data you want declaratively, and the database engine figures out *how* to get it efficiently. "Declarative" is the key word — you don't write a loop that scans rows; you write a sentence that describes the shape of the answer, and the query planner decides the mechanics.

### Where it's used

Anywhere structured data lives: application backends, analytics dashboards, the MLflow backend store (`mlflow/mlruns.db` in this repo *is* a SQLite database), billing systems, hospital records systems (which is exactly the schema your `sql.sql` practices on).

## Prerequisites

None — this is the entry point for SQL. See [`../00_Roadmap/prerequisite-map.md`](../00_Roadmap/prerequisite-map.md).

## Core Concepts

### Tables, rows, columns

A table has a fixed set of **columns** (each with a data type — text, integer, date, etc.) and a variable number of **rows**. Your `patients` table (inferred from `sql.sql`) has columns including `patient_id`, `name`, `gender`, `dob`.

### SELECT — choosing columns

```sql
SELECT name, gender, dob
FROM patients;
```

This is query #1 from your own `sql.sql`. `SELECT` lists which columns you want back. `SELECT *` means "all columns" — convenient while exploring, but a bad habit in production code because it breaks silently if someone adds a column you didn't expect.

**Common misconception:** `SELECT` does not mean "select rows" — `WHERE` does that. `SELECT` only controls which *columns* appear in the output, before any row filtering is even discussed.

### WHERE — filtering rows

```sql
SELECT *
FROM visits
WHERE visit_date >= CURRENT_DATE - INTERVAL '30 days';
```

This is query #3 from `sql.sql`: it keeps only rows where the condition is true. `CURRENT_DATE - INTERVAL '30 days'` is PostgreSQL syntax for "30 days before today" — notice the query is *relative to execution time*, so running it today gives different rows than running it a month from now. That's a real, easy-to-miss gotcha: a query that looked correct in testing can silently return a different answer in production as time passes.

Comparison operators: `=`, `!=` (or `<>`), `<`, `>`, `<=`, `>=`. Logical combinators: `AND`, `OR`, `NOT`. Pattern matching: `LIKE '%term%'` for substring search. Set membership: `IN (1, 2, 3)`. Null checks: `IS NULL` / `IS NOT NULL` (never `= NULL` — NULL is not a value, so equality comparisons against it always evaluate to NULL, not true).

### ORDER BY — sorting

```sql
SELECT doctors.name, COUNT(visits.visit_id)
FROM doctors
JOIN visits ON doctors.doctor_id = visits.doctor_id
GROUP BY doctors.doctor_id, doctors.name
ORDER BY COUNT(visits.visit_id) DESC
LIMIT 1;
```

This is query #13 from `sql.sql` ("doctor with highest visits"). `ORDER BY ... DESC` sorts descending; default is ascending (`ASC`). `LIMIT 1` caps the result to the top row — together, `ORDER BY x DESC LIMIT 1` is the standard SQL idiom for "give me the single highest."

### DISTINCT

```sql
SELECT DISTINCT patients.name, doctors.name
FROM visits
JOIN patients ON visits.patient_id = patients.patient_id
JOIN doctors ON visits.doctor_id = doctors.doctor_id;
```

Query #7 from `sql.sql`. Without `DISTINCT`, a patient who visited the same doctor three times would appear three times. `DISTINCT` collapses exact duplicate rows in the *final output* — it operates after columns are selected, so two rows that differ only in a column you didn't select will look identical and get collapsed.

## Technical Details — execution order (why this matters)

SQL is written in one order but **executed** in a different logical order. Knowing this order explains several "why doesn't this work" moments:

```text
FROM   → which tables
JOIN   → combine with other tables
WHERE  → filter rows (before grouping)
GROUP BY → collapse rows into groups
HAVING → filter groups (after grouping)
SELECT → pick columns/expressions
ORDER BY → sort the result
LIMIT  → cap the result
```

This is why you *cannot* write `WHERE COUNT(*) > 5` — at the point `WHERE` runs, grouping hasn't happened yet, so `COUNT(*)` doesn't exist yet. You need `HAVING` for that (covered in [`02-joins-and-aggregation.md`](./02-joins-and-aggregation.md)).

## Common Misconceptions

- **"`SELECT *` is harmless for exploring."** It's fine for exploring, but never leave it in application code — adding a column later silently changes every consumer's output shape.
- **"ORDER BY happens where it's written, so early."** It's one of the *last* steps logically — you can `ORDER BY` an aggregate computed in `SELECT` precisely because `SELECT` already ran.
- **"NULL behaves like zero or empty string."** It doesn't. `NULL = NULL` evaluates to `NULL` (neither true nor false), not `TRUE`.

## Summary

| Clause | Answers |
|---|---|
| `SELECT` | Which columns? |
| `WHERE` | Which rows (before grouping)? |
| `ORDER BY` | In what order? |
| `LIMIT` | How many? |
| `DISTINCT` | Collapse identical output rows? |

## Next

[`02-joins-and-aggregation.md`](./02-joins-and-aggregation.md) — combining tables and summarizing groups of rows.

## Practice

[`../Exercises/sql.md`](../Exercises/sql.md) has beginner exercises for this file.
