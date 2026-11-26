# SQL Exercise Solutions

Corresponds to [`../sql.md`](../sql.md). Try every exercise yourself before reading these.

## Beginner

**1.**
```sql
SELECT name, dob FROM patients ORDER BY dob ASC;
```

**2.**
```sql
SELECT specialization, COUNT(*) AS doctor_count
FROM doctors
GROUP BY specialization;
```

**3.**
```sql
SELECT * FROM visits
WHERE visit_date >= CURRENT_DATE - INTERVAL '7 days';
```

## Intermediate

**4.**
```sql
SELECT d.name, COUNT(DISTINCT v.patient_id) AS distinct_patients
FROM doctors d
LEFT JOIN visits v ON d.doctor_id = v.doctor_id
GROUP BY d.doctor_id, d.name;
```
Note `DISTINCT` — without it, a patient visiting the same doctor 3 times would inflate the count to 3 instead of 1.

**5.**
```sql
SELECT p.name
FROM patients p
JOIN visits v ON p.patient_id = v.patient_id
GROUP BY p.patient_id, p.name
HAVING COUNT(DISTINCT v.doctor_id) > 1;
```

**6.**
```sql
SELECT d.name, COALESCE(SUM(t.cost), 0) AS total_revenue
FROM doctors d
LEFT JOIN visits v ON d.doctor_id = v.doctor_id
LEFT JOIN treatment t ON v.visit_id = t.visit_id
GROUP BY d.doctor_id, d.name;
```
`COALESCE(..., 0)` turns a `NULL` sum (a doctor with zero visits) into a real `0` instead of displaying `NULL`.

## Advanced

**7.**
```sql
SELECT patient_id, visit_id, visit_date
FROM (
    SELECT patient_id, visit_id, visit_date,
           RANK() OVER (PARTITION BY patient_id ORDER BY visit_date DESC) AS rnk
    FROM visits
) ranked
WHERE rnk = 1;
```
`PARTITION BY patient_id` restarts the ranking separately per patient — exactly the extension [`../../SQL/03-subqueries-ctes-window-functions.md`](../../SQL/03-subqueries-ctes-window-functions.md) describes.

**8.**
```sql
WITH monthly AS (
    SELECT DATE_TRUNC('month', v.visit_date) AS month, SUM(t.cost) AS revenue
    FROM visits v JOIN treatment t ON v.visit_id = t.visit_id
    GROUP BY month
)
SELECT month, revenue,
       100.0 * (revenue - LAG(revenue) OVER (ORDER BY month)) / LAG(revenue) OVER (ORDER BY month)
       AS pct_change
FROM monthly ORDER BY month;
```

**9.** (on `asssiment.sql`'s schema)
```sql
SELECT p.product_category_name, SUM(pay.payment_value) AS total_revenue
FROM order_items i
JOIN products p ON i.product_id = p.product_id
JOIN orders o ON i.order_id = o.order_id
JOIN order_payments pay ON o.order_id = pay.order_id
GROUP BY p.product_category_name
ORDER BY total_revenue DESC
LIMIT 5;
```
Note this one doesn't need `customer_unique_id` at all — that trap is specific to grouping by customer, not by product category.
