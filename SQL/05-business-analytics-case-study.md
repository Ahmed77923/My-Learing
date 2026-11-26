# Business Analytics Case Study

**Status: repo-grounded**, built from your own [`asssiment.sql`](./asssiment.sql).

## Introduction

This file is different from `01`–`04`: instead of introducing new SQL syntax, it shows how the syntax you already know gets assembled to answer real business questions. `asssiment.sql` queries an e-commerce schema (`orders`, `order_payments`, `order_items`, `products`, `customers`) — this is the same table shape used by the public Olist Brazilian E-Commerce dataset on Kaggle.

## Prerequisites

[`01`](./01-fundamentals-select-where-orderby.md), [`02`](./02-joins-and-aggregation.md). [`03`](./03-subqueries-ctes-window-functions.md) is not required but makes the "top N" queries below easier to extend.

## Walking through your queries

### 1. Total revenue

```sql
SELECT SUM(payment_value) AS total_revenue
FROM order_payments;
```

The simplest possible business metric: one aggregate, one table, no grouping. Notice it sums *payments*, not *orders* — an order can have multiple payment rows (e.g., split across a credit card and a voucher), so summing `order_payments.payment_value` is the correct source of truth for revenue, not a count or sum from `orders` itself.

### 2. Average delivery time

```sql
SELECT AVG(order_delivered_customer_date - order_purchase_timestamp) AS avg_delivery_time
FROM orders
WHERE order_delivered_customer_date IS NOT NULL;
```

Two things worth noticing. First, subtracting two timestamps produces an **interval** (a duration), not a number — `AVG` of intervals works, but formatting it for a report needs care (e.g., `EXTRACT(DAY FROM ...)` to get a plain number of days). Second, the `WHERE order_delivered_customer_date IS NOT NULL` filter is doing real work: undelivered orders have a `NULL` delivery date, and including them would either error or (worse) silently skip them in a way that's easy to misinterpret as "average of everything" when it's actually "average of delivered orders only." Always ask what a `NULL` *means* in a given column before aggregating over it.

### 3. Late deliveries

```sql
SELECT COUNT(*) AS late_orders
FROM orders
WHERE order_delivered_customer_date > order_estimated_delivery_date;
```

A business question translated almost word-for-word into SQL: "late" is defined as actual date after estimated date. This is a good habit — write the business definition in plain English first, then translate clause by clause, rather than jumping straight to code and guessing at the definition along the way.

### 4. Top product categories by sales volume

```sql
SELECT p.product_category_name, COUNT(i.product_id) AS total_sold
FROM order_items i
JOIN products p ON i.product_id = p.product_id
GROUP BY p.product_category_name
ORDER BY total_sold DESC
LIMIT 10;
```

The `JOIN → GROUP BY → ORDER BY → LIMIT` pattern from [`02`](./02-joins-and-aggregation.md), applied to a ranking question. `COUNT(i.product_id)` counts *order line items*, i.e. units sold, not distinct products — using `COUNT(DISTINCT i.product_id)` instead would answer a different question ("how many distinct products were ever sold in this category," which would always be small and roughly constant). Picking the right aggregate for the actual business question is usually the hard part; the SQL syntax itself is the easy part.

### 5. Top customers by spending

```sql
SELECT c.customer_unique_id, SUM(p.payment_value) AS total_spent
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
JOIN order_payments p ON o.order_id = p.order_id
GROUP BY c.customer_unique_id
ORDER BY total_spent DESC
LIMIT 10;
```

Notice this groups by `customer_unique_id`, not `customer_id` — in the Olist schema, a single real customer can have multiple `customer_id` values (one per order, by design of the dataset) but one stable `customer_unique_id`. Grouping by the wrong key here would silently undercount loyal customers by splitting their spending across several "different" customer rows. This is the single most common analytics bug: joining/grouping on a key that looks unique but isn't the one that actually identifies the business entity you care about.

## Technical Details — a general template for this kind of question

Every query above follows the same shape, which generalizes to almost any "top N / total X / average Y" business question:

```text
1. Identify the grain of the question (per order? per customer? per category? per day?)
2. Identify which table holds the raw fact (payment_value, product_id, dates)
3. JOIN only the tables needed to connect the fact to the grain
4. GROUP BY the grain's correct identifying key (watch for customer_id vs. customer_unique_id traps)
5. Aggregate with the right function for the actual business question (COUNT vs COUNT DISTINCT vs SUM)
6. ORDER BY + LIMIT if it's a ranking question
```

## Common Misconceptions

- **"More joins always mean a more correct answer."** Extra joins can silently multiply rows (e.g., joining in a one-to-many table before aggregating) and inflate a `SUM` or `COUNT` — always sanity-check totals before and after adding a join.
- **"`COUNT(column)` and `COUNT(DISTINCT column)` are interchangeable."** They answer different questions (occurrences vs. unique values); picking the wrong one is the #4 bug above.

## Summary

Real analytics SQL is mostly about picking the right grain and the right key — the clauses themselves (`JOIN`, `GROUP BY`, `SUM`) are the easy 20%. `asssiment.sql` is a good small set of realistic examples to re-derive from scratch as practice.

## Practice

[`../Exercises/sql.md`](../Exercises/sql.md) — business analytics section. [`../Projects/`](../Projects/README.md) doesn't yet have a dedicated SQL project, but this schema is a good candidate for a self-directed mini-project: pick 3 more business questions and write the queries yourself before checking [`../Exercises/solutions/sql-solutions.md`](../Exercises/solutions/sql-solutions.md).
