# Subqueries, CTEs, and Window Functions

## Introduction

`GROUP BY` can answer "total visits per doctor," but it cannot answer "what is the *average* of those per-doctor totals" in a single pass — because by the time you've grouped by doctor, you've lost the ability to aggregate *across* doctors in the same `SELECT`. That's what subqueries, CTEs, and window functions are for: they let you compose multiple layers of aggregation or compare a row to a group without collapsing the group away.

## Prerequisites

[`02-joins-and-aggregation.md`](./02-joins-and-aggregation.md).

## Core Concepts

### Subqueries

```sql
SELECT AVG(visits_count)
FROM (
    SELECT COUNT(visits.visit_id) AS visits_count
    FROM doctors
    LEFT JOIN visits ON doctors.doctor_id = visits.doctor_id
    GROUP BY doctors.doctor_id
) subquery;
```

Query #14 from `sql.sql`. The inner query computes one row per doctor (visits per doctor); the outer query then averages *that* column. This is the general pattern: a subquery in the `FROM` clause produces a temporary result set that behaves like any other table for the outer query. You could not write this as a single flat `GROUP BY`, because "average per doctor" requires grouping by doctor *first*, then discarding that grouping to average *across* doctors — two different grouping granularities in one query, which needs two query levels.

### CTEs (Common Table Expressions)

A CTE is the same idea as a subquery in `FROM`, but named and written before the main query with `WITH`, which makes multi-step logic readable top-to-bottom instead of nested:

```sql
WITH doctor_visit_counts AS (
    SELECT doctors.doctor_id, COUNT(visits.visit_id) AS visits_count
    FROM doctors
    LEFT JOIN visits ON doctors.doctor_id = visits.doctor_id
    GROUP BY doctors.doctor_id
)
SELECT AVG(visits_count)
FROM doctor_visit_counts;
```

This is the exact same query as #14, rewritten as a CTE. Your `sql.sql` doesn't use `WITH` explicitly, but every subquery-in-`FROM`, like #14, can always be rewritten this way, and for anything with more than one nesting level, the CTE form is far easier to read and debug — you can run the CTE body alone to sanity-check it before gluing it to the rest of the query.

### Window Functions

```sql
SELECT doctors.name, COUNT(DISTINCT visits.patient_id),
       RANK() OVER (ORDER BY COUNT(DISTINCT visits.patient_id) DESC)
FROM doctors
JOIN visits ON doctors.doctor_id = visits.doctor_id
GROUP BY doctors.doctor_id, doctors.name
ORDER BY 3;
```

Query #15 — the most advanced query in your file. `RANK() OVER (ORDER BY ...)` is a **window function**: unlike `GROUP BY`, it does **not** collapse rows. Each doctor still gets their own output row, but now carries an extra column showing their rank relative to every other row in the result. This is the critical difference from `GROUP BY`:

```text
GROUP BY        → N rows in, 1 row per group out (detail is lost)
Window function → N rows in, N rows out (detail is kept, plus a computed column)
```

`OVER (...)` defines the **window**: which rows are compared to compute the function. `OVER (ORDER BY x DESC)` ranks over the entire result; `OVER (PARTITION BY doctor_id ORDER BY visit_date)` would instead restart the ranking separately *within* each doctor (not used in your file, but the natural next step — e.g., "rank each patient's visits to a given doctor by recency").

Other common window functions, for reference (not yet in your files):

| Function | Does |
|---|---|
| `RANK()` | 1,2,2,4 — ties share a rank, next rank skips |
| `DENSE_RANK()` | 1,2,2,3 — ties share a rank, no skip |
| `ROW_NUMBER()` | 1,2,3,4 — always unique, ties broken arbitrarily |
| `LAG(col)` / `LEAD(col)` | Value from the previous/next row in the window |
| `SUM(col) OVER (...)` | Running/windowed total instead of a collapsing total |

### Putting it together — "top N per group"

A frequent real-world need your file doesn't cover yet but which follows directly from #15's pattern: "top 2 doctors by patient count, *per specialization*."

```sql
WITH ranked AS (
    SELECT
        d.specialization,
        d.name,
        COUNT(DISTINCT v.patient_id) AS patients,
        RANK() OVER (
            PARTITION BY d.specialization
            ORDER BY COUNT(DISTINCT v.patient_id) DESC
        ) AS rnk
    FROM doctors d
    JOIN visits v ON d.doctor_id = v.doctor_id
    GROUP BY d.specialization, d.doctor_id, d.name
)
SELECT * FROM ranked WHERE rnk <= 2;
```

This is a direct extension of your query #15: add `PARTITION BY`, wrap it in a CTE so you can filter on the computed rank afterward (you cannot put a window function's result directly in `WHERE` in the same query level — another consequence of SQL's execution order from [`01`](./01-fundamentals-select-where-orderby.md)).

## Technical Details

A window function's `OVER` clause is evaluated **after** `GROUP BY`/`HAVING` but **before** the final `ORDER BY`/`LIMIT` in SQL's logical execution order. That's why #15 can rank over an already-grouped result (grouped by doctor) — the grouping happens first, producing one row per doctor, and then `RANK()` runs over those already-collapsed rows.

## Common Misconceptions

- **"Window functions and GROUP BY do the same thing."** They don't — `GROUP BY` reduces row count, window functions never do.
- **"You can filter a window function's output with `WHERE` in the same query."** You can't; `WHERE` runs before window functions are computed, so the column doesn't exist yet. Wrap it in a subquery/CTE and filter the outer layer, as shown above.
- **"RANK() and ROW_NUMBER() are interchangeable."** Only when there are no ties — with ties, `RANK()` leaves gaps and `ROW_NUMBER()` doesn't.

## Summary

Subqueries and CTEs let you layer aggregations; window functions let you annotate each row with a group-relative computation without losing row detail. Query #15 in your own file is already using the most powerful of the three.

## Next

[`04-database-design-and-optimization.md`](./04-database-design-and-optimization.md) — the schema-level concerns (normalization, indexes) that make these queries fast and correct in the first place.

## Practice

[`../Exercises/sql.md`](../Exercises/sql.md) — advanced section (window functions and CTEs).
