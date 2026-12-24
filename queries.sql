-- Load sales.csv into a table named sales (SQLite).
-- 1. Revenue and change by region
WITH y AS (
  SELECT region,
         SUM(CASE WHEN order_date LIKE '2024%' THEN quantity * unit_price ELSE 0 END) AS rev_2024,
         SUM(CASE WHEN order_date LIKE '2025%' THEN quantity * unit_price ELSE 0 END) AS rev_2025
  FROM sales GROUP BY region)
SELECT region, rev_2024, rev_2025, rev_2025 - rev_2024 AS change
FROM y ORDER BY change;

-- 2. Units and average price by product
SELECT product, SUBSTR(order_date, 1, 4) AS year, SUM(quantity) AS units,
       SUM(quantity * unit_price) / SUM(quantity) AS average_price
FROM sales GROUP BY product, year ORDER BY product, year;
