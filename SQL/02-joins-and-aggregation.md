# JOINs, GROUP BY, and HAVING

## Introduction

### Why JOINs exist

Relational databases avoid storing the same information twice by splitting data across tables (this is called **normalization** — more in [`04-database-design-and-optimization.md`](./04-database-design-and-optimization.md)). Your hospital DB keeps `patients`, `doctors`, and `visits` separate instead of one giant flat table repeating every doctor's specialization on every visit row. A **JOIN** is how you stitch those tables back together at query time.

### Why GROUP BY / HAVING exist

Raw rows are rarely the answer you want ("how many visits did each doctor have" isn't a property of any single row — it's a property of a *group* of rows). `GROUP BY` collapses rows sharing a key into one summary row per group; `HAVING` filters those summary rows.

## Prerequisites

[`01-fundamentals-select-where-orderby.md`](./01-fundamentals-select-where-orderby.md).

## Core Concepts

### INNER JOIN

```sql
SELECT patients.name, doctors.name, visits.visit_date
FROM visits
JOIN patients ON visits.patient_id = patients.patient_id
JOIN doctors ON visits.doctor_id = doctors.doctor_id;
```

Query #6 from `sql.sql`. Plain `JOIN` means `INNER JOIN`: a row survives only if it has a match on *both* sides of the `ON` condition. A visit with a `doctor_id` that doesn't exist in `doctors` (data corruption) would silently disappear from this result — inner joins never warn you about missing matches, they just drop the row.

### LEFT JOIN

```sql
SELECT doctors.name, COUNT(visits.visit_id)
FROM doctors
LEFT JOIN visits ON doctors.doctor_id = visits.doctor_id
GROUP BY doctors.doctor_id, doctors.name;
```

Query #11. `LEFT JOIN` keeps **every** row from the left table (`doctors`), even if there's no matching row on the right (`visits`) — unmatched columns come back as `NULL`. This is why #11 uses `LEFT JOIN`, not `JOIN`: a doctor with zero visits should still show up with a count of 0, not disappear from the report. If you'd used `JOIN` here, doctors with no visits would silently vanish — a very common real-world bug.

**The pattern that finds "has none":**

```sql
SELECT p.name
FROM patients p
LEFT JOIN visits v ON p.patient_id = v.patient_id
LEFT JOIN treatment t ON v.visit_id = t.visit_id
WHERE t.treatment_id IS NULL;
```

Query #23 ("patients who never received treatment"). The trick: `LEFT JOIN` then filter for `IS NULL` on a column that can only be non-null if a match existed. This is the standard SQL idiom for "find things with no related record," and it only works because `LEFT JOIN` preserves the unmatched row with NULLs instead of dropping it.

### RIGHT JOIN and FULL OUTER JOIN

`RIGHT JOIN` is the mirror of `LEFT JOIN` (keep everything from the right table). `FULL OUTER JOIN` keeps unmatched rows from *both* sides. Neither appears in your files, but they complete the picture:

```text
INNER JOIN       → only matching rows from both sides
LEFT JOIN        → all of left + matches from right (NULL if none)
RIGHT JOIN       → all of right + matches from left (NULL if none)
FULL OUTER JOIN  → all rows from both sides, matched where possible
```

### GROUP BY

```sql
SELECT doctors.name, COUNT(visits.visit_id)
FROM doctors
LEFT JOIN visits ON doctors.doctor_id = visits.doctor_id
GROUP BY doctors.doctor_id, doctors.name;
```

Every column in `SELECT` that isn't wrapped in an aggregate function (`COUNT`, `SUM`, `AVG`, `MIN`, `MAX`) **must** appear in `GROUP BY`. Notice query #11 groups by both `doctor_id` and `name` — grouping by `name` alone would be fragile if two different doctors happened to share a name (the database wouldn't know they're different groups unless the grouping key is actually unique).

### HAVING vs. WHERE

```sql
SELECT doctors.name, COUNT(visits.visit_id)
FROM doctors
JOIN visits ON doctors.doctor_id = visits.doctor_id
GROUP BY doctors.doctor_id, doctors.name
HAVING COUNT(visits.visit_id) > 50;
```

Query #12. `WHERE` filters rows *before* grouping; `HAVING` filters groups *after* grouping — and only `HAVING` can reference an aggregate like `COUNT(visits.visit_id)`, because that value doesn't exist until grouping has happened. This is the single most common SQL interview question for a reason: it directly tests whether you understand execution order (see [`01`](./01-fundamentals-select-where-orderby.md#technical-details--execution-order-why-this-matters)).

### Aggregation functions

| Function | Does |
|---|---|
| `COUNT(*)` / `COUNT(col)` | Number of rows / non-null values |
| `SUM(col)` | Total |
| `AVG(col)` | Mean |
| `MIN(col)` / `MAX(col)` | Smallest / largest |

```sql
SELECT SUM(cost) AS total_hospital_revenue
FROM treatment;
```

Query #16 — a single aggregate with no `GROUP BY` treats the *entire table* as one group.

## Technical Details — how a JOIN is actually computed

Conceptually, `A JOIN B ON A.x = B.x` is: form every pair of (row from A, row from B), keep only pairs where `A.x = B.x` is true. Real database engines never materialize the full cross product — they use indexes or hash tables to find matches efficiently — but reasoning about *correctness* (not performance) by imagining the brute-force cross product is a reliable way to predict what a JOIN will return.

## Common Misconceptions

- **"JOIN order in the query changes the result."** For inner joins it doesn't (joins are commutative and associative for matching purposes) — but for `LEFT`/`RIGHT` joins, order absolutely changes which side's unmatched rows are preserved.
- **"`HAVING` is just a slower `WHERE`."** They operate at different stages and `WHERE` cannot see aggregates — they're not interchangeable, not just a performance choice.
- **"Multiple JOINs in one query are joined all at once."** Logically, joins are applied left to right, pairwise, building up an intermediate result each step.

## Summary

JOIN brings tables together; GROUP BY collapses rows into summaries; HAVING filters those summaries. `WHERE` filters raw rows before any of that happens.

## Next

[`03-subqueries-ctes-window-functions.md`](./03-subqueries-ctes-window-functions.md) — for "top N per group" and ranking problems that plain GROUP BY can't express.

## Practice

[`../Exercises/sql.md`](../Exercises/sql.md) — intermediate section.
