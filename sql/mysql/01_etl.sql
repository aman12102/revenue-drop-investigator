-- MySQL 8. Run from the project folder:  mysql --local-infile=1 < sql/mysql/01_etl.sql
CREATE DATABASE IF NOT EXISTS revenue;
USE revenue;
DROP TABLE IF EXISTS staging_sales, sales;

-- Extract: load the raw file as text
CREATE TABLE staging_sales (order_id VARCHAR(20), order_date VARCHAR(20), customer_id VARCHAR(20),
    region VARCHAR(20), city VARCHAR(40), segment VARCHAR(30), product VARCHAR(40), category VARCHAR(30),
    quantity VARCHAR(10), discount VARCHAR(10), unit_price VARCHAR(20));
LOAD DATA LOCAL INFILE 'sales.csv' INTO TABLE staging_sales
    FIELDS TERMINATED BY ',' LINES TERMINATED BY '\n' IGNORE 1 LINES;

-- Transform and load: typed columns by name, so the file's column order is handled here
CREATE TABLE sales (order_id VARCHAR(20) PRIMARY KEY, order_date DATE, customer_id VARCHAR(20),
    region VARCHAR(20), city VARCHAR(40), segment VARCHAR(30), product VARCHAR(40), category VARCHAR(30),
    quantity INT, discount DECIMAL(4,2), unit_price DECIMAL(12,2), INDEX (customer_id), INDEX (order_date));
INSERT INTO sales SELECT order_id, CAST(order_date AS DATE), customer_id, region, city, segment, product,
    category, CAST(quantity AS UNSIGNED), CAST(discount AS DECIMAL(4,2)), CAST(TRIM(unit_price) AS DECIMAL(12,2))
FROM staging_sales;

-- Reconciliation: staging and final row counts and revenue must match
SELECT (SELECT COUNT(*) FROM staging_sales) AS source_rows, COUNT(*) AS loaded_rows,
       (SELECT ROUND(SUM(quantity * unit_price), 2) FROM staging_sales) AS source_revenue,
       ROUND(SUM(quantity * unit_price), 2) AS loaded_revenue
FROM sales;
