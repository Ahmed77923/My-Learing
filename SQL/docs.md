# SQL

See [`README.md`](./README.md) for the full narrative overview. This page is the index that connects
theory to runnable code.

## Theory

- [`01-fundamentals-select-where-orderby.md`](./01-fundamentals-select-where-orderby.md)
- [`02-joins-and-aggregation.md`](./02-joins-and-aggregation.md)
- [`03-subqueries-ctes-window-functions.md`](./03-subqueries-ctes-window-functions.md)
- [`04-database-design-and-optimization.md`](./04-database-design-and-optimization.md)
- [`05-business-analytics-case-study.md`](./05-business-analytics-case-study.md)

## Original practice scripts (unchanged)

- [`sql.sql`](./sql.sql) — hospital DB (patients/doctors/visits/treatment) + a university schema
- [`asssiment.sql`](./asssiment.sql) — e-commerce analytics (Olist-shaped schema)

## Practical Implementation

All notebooks below build a real SQLite database in-memory from Python (`sqlite3` + `pandas`), run
real SQL against it, and show real query output — no server setup required, and every notebook is
self-contained (run top to bottom with "Restart & Run All").

- [`sql_fundamentals.ipynb`](./sql_fundamentals.ipynb) — `CREATE TABLE`, `INSERT`, `SELECT`,
  `WHERE`, `ORDER BY`, `LIMIT`, `DISTINCT` on the hospital schema.
- [`joins_and_aggregation.ipynb`](./joins_and_aggregation.ipynb) — `INNER`/`LEFT` joins, simulating
  `RIGHT JOIN`, `GROUP BY`, `HAVING`, aggregate functions.
- [`subqueries_ctes_window_functions.ipynb`](./subqueries_ctes_window_functions.ipynb) — correlated
  and non-correlated subqueries, `WITH` CTEs, `RANK()`/`ROW_NUMBER()`/running totals.
- [`database_design_and_optimization.ipynb`](./database_design_and_optimization.ipynb) —
  unnormalized vs. 3NF, indexes + `EXPLAIN QUERY PLAN` with timed before/after, transactions.
- [`projects/business_analytics_case_study.ipynb`](./projects/business_analytics_case_study.ipynb) —
  reproduces every query in `asssiment.sql` on a synthetic Olist-shaped dataset: revenue, delivery
  delays, top categories, top customers, monthly trend chart, RFM segmentation.

## Exercises

- [`../Exercises/sql.md`](../Exercises/sql.md)
- [`../Exercises/solutions/sql-solutions.md`](../Exercises/solutions/sql-solutions.md)

Each notebook above also has its own `## 8. Exercises` and `## 9. Challenge` sections to work
inside the notebook itself before checking the standalone exercise files.
