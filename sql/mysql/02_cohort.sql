-- Monthly cohort retention: share of each first-purchase month that buys again N months later
USE revenue;
WITH activity AS (
    SELECT DISTINCT customer_id, PERIOD_DIFF(EXTRACT(YEAR_MONTH FROM order_date), 202401) AS month_no
    FROM sales),
cohorts AS (
    SELECT customer_id, month_no, MIN(month_no) OVER (PARTITION BY customer_id) AS cohort_no
    FROM activity),
counts AS (
    SELECT cohort_no, month_no - cohort_no AS months_after, COUNT(*) AS customers
    FROM cohorts GROUP BY cohort_no, month_no - cohort_no)
SELECT cohort_no, months_after, customers,
       ROUND(100 * customers / FIRST_VALUE(customers) OVER (PARTITION BY cohort_no ORDER BY months_after), 1) AS retention_pct
FROM counts ORDER BY cohort_no, months_after;
