# SQL Exercises

All exercises use the schema from your own [`../SQL/sql.sql`](../SQL/sql.sql) (`patients`, `doctors`, `visits`, `treatment`) unless noted. Solutions: [`solutions/sql-solutions.md`](./solutions/sql-solutions.md).

## Beginner

1. Write a query listing every patient's name and date of birth, ordered by date of birth, oldest first.
2. Write a query that counts how many doctors each specialization has.
3. Write a query finding all visits in the last 7 days (adapt `sql.sql` query #3's interval).

## Intermediate

4. Write a query listing each doctor's name alongside the number of DISTINCT patients they've treated (not number of visits — a repeat patient should count once).
5. Write a query finding every patient who has been treated by more than one doctor.
6. Using `LEFT JOIN`, write a query listing every doctor and their total revenue from treatments, including doctors with zero visits (who should show $0, not disappear from the result).

## Advanced

7. Write a query using a window function to find each patient's MOST RECENT visit (not just any visit — specifically the latest one per patient).
8. Write a query finding the month-over-month percentage change in total hospital revenue (hint: you'll need `LAG()` — a window function from [`../SQL/03-subqueries-ctes-window-functions.md`](../SQL/03-subqueries-ctes-window-functions.md) not yet covered in your own `sql.sql`).
9. Using the `asssiment.sql` e-commerce schema, write a query finding the top 5 product categories by total revenue (not count — revenue), being careful to use the correct customer identifier per [`../SQL/05-business-analytics-case-study.md`](../SQL/05-business-analytics-case-study.md)'s warning about `customer_id` vs. `customer_unique_id`.
