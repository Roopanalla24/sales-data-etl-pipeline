
-- 1. Display all sales
SELECT * FROM sales;

-- 2. Calculate total revenue
SELECT SUM(total) AS total_revenue
FROM sales;

-- 3. Find product-wise revenue
SELECT product, SUM(total) AS revenue
FROM sales
GROUP BY product;

-- 4. Find customer-wise spending
SELECT customer, SUM(total) AS spending
FROM sales
GROUP BY customer
ORDER BY spending DESC;

-- 5. Find highest-value order
SELECT *
FROM sales
ORDER BY total DESC
LIMIT 1;
