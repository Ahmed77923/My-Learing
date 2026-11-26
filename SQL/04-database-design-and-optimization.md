# Database Design and Query Optimization

**Status: reference material.** Your `sql.sql` and `asssiment.sql` files write queries *against* existing schemas, but don't demonstrate schema design, indexing, or execution-plan analysis. This document teaches those as general knowledge — nothing below has a line of your own code to point to yet, unlike `01`–`03`.

## Introduction

### Why schema design matters

A badly designed schema makes every query downstream slower, harder to write, or outright wrong. Your `sql.sql` file already contains one real design example — the university schema:

```sql
CREATE TABLE department (department_id INT PRIMARY KEY, department_name VARCHAR(100));
CREATE TABLE student (student_id INT PRIMARY KEY, name VARCHAR(100), email VARCHAR(100),
    department_id INT, enrollment_year INT,
    FOREIGN KEY (department_id) REFERENCES department(department_id));
```

This is already **normalized**: `department_name` lives in exactly one place (`department`), and `student` merely references it by `department_id`. If department names were duplicated onto every student row instead, renaming a department would require updating every student row — and a typo in one row would silently create a "new," different department that no query expects.

## Core Concepts

### Normalization (why it exists, in practice)

Normalization is a series of rules for eliminating redundant data by splitting it into smaller, linked tables.

- **1NF**: every column holds a single atomic value (no comma-separated lists stuffed into one column).
- **2NF**: every non-key column depends on the *whole* primary key, not part of it (relevant for composite keys).
- **3NF**: every non-key column depends *only* on the key, not on another non-key column. Your `department`/`student` split is a working 3NF example: `department_name` depends on `department_id`, not on anything in `student`, so it doesn't belong in `student`.

**Why it matters:** redundancy isn't just wasted disk space — it's a correctness hazard. Two copies of the same fact can disagree, and nothing in the database stops that from happening once data is duplicated.

**Why you sometimes break the rules on purpose (denormalization):** read-heavy analytics systems sometimes duplicate data deliberately to avoid expensive joins at query time. This is a real engineering trade-off (write complexity/storage vs. read speed), not a mistake — but it should be a *decision*, not an accident.

### Primary keys and foreign keys

A **primary key** uniquely identifies a row (`patient_id` in `patients`). A **foreign key** is a column in one table that must match a primary key in another (`visits.doctor_id` must exist in `doctors.doctor_id`) — this is a **referential integrity** constraint: the database itself rejects a visit row pointing at a doctor that doesn't exist, rather than relying on application code to check.

### Indexes

An index is a separate, sorted data structure (typically a B-tree) that lets the database find rows matching a condition without scanning the entire table. Without an index on `visits.visit_date`, your query #3 (`WHERE visit_date >= CURRENT_DATE - INTERVAL '30 days'`) has to read every row in `visits` to check the condition — a **full table scan**. With an index on `visit_date`, the database can jump almost directly to the relevant range.

```text
No index:  scan all N rows, check condition on each  → O(N)
B-tree index: binary-search-like lookup               → O(log N) to find the start, then scan matches
```

**The cost nobody mentions first:** indexes aren't free. Every `INSERT`/`UPDATE`/`DELETE` has to update every index on that table too, and indexes take disk space. You index columns that are *frequently filtered or joined on*, not every column.

**What to index in your own schema, as a concrete exercise:** `visits.patient_id` and `visits.doctor_id` (used in nearly every JOIN in `sql.sql`), and `visits.visit_date` (used in range filters).

### Query optimization and execution plans

Every major SQL engine (PostgreSQL, MySQL) has an `EXPLAIN` command that shows *how* the database intends to execute a query — whether it will use an index or a full scan, what order it joins tables in, and an estimated row count at each step.

```sql
EXPLAIN SELECT * FROM visits WHERE visit_date >= CURRENT_DATE - INTERVAL '30 days';
```

Reading an execution plan is the only reliable way to know *why* a query is slow — guessing is how people add indexes that never get used. The habit to build: when a query feels slow, run `EXPLAIN` (or `EXPLAIN ANALYZE` to get actual, not estimated, timings) before changing anything.

### Transactions and ACID

A **transaction** groups multiple statements so they succeed or fail together (`BEGIN ... COMMIT` / `ROLLBACK`). This matters the moment you have more than one related write — e.g., recording a `visits` row and a `treatment` row for the same appointment should either both happen or neither happen, never half.

ACID is the guarantee a transactional database makes:

| Property | Guarantee |
|---|---|
| **A**tomicity | All statements in a transaction succeed, or none do |
| **C**onsistency | Every transaction leaves the database satisfying its constraints (foreign keys, etc.) |
| **I**solation | Concurrent transactions don't see each other's half-finished work |
| **D**urability | Once committed, a transaction survives a crash |

## Common Misconceptions

- **"More indexes are always better."** Every index slows down writes and costs storage; index what you actually filter/join on, not everything.
- **"Normalization is always the right choice."** It's the right *default*; denormalization is a legitimate, deliberate trade-off for read-heavy analytical workloads.
- **"`EXPLAIN` tells you how long the query actually took."** `EXPLAIN` alone shows the *planned* execution with estimates; `EXPLAIN ANALYZE` actually runs the query and reports real timings.

## Summary

Good schema design (normalization, correct keys) prevents whole categories of bugs before you write a single query. Indexes and execution plans are how you make correct queries fast at scale, and `EXPLAIN` is how you stop guessing about performance.

## Next

[`05-business-analytics-case-study.md`](./05-business-analytics-case-study.md) — applying all of SQL to a real analytics problem, grounded in your `asssiment.sql`.

## Practice

[`../Exercises/sql.md`](../Exercises/sql.md) — schema design section.
