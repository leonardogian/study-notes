-- SQL Aggregations - GROUP BY and Aggregate Functions

-- Basic aggregates
SELECT 
    COUNT(*) AS total_users,
    AVG(age) AS avg_age,
    MIN(age) AS youngest,
    MAX(age) AS oldest,
    SUM(balance) AS total_balance
FROM users;

-- GROUP BY basic
SELECT 
    country,
    COUNT(*) AS user_count
FROM users
GROUP BY country
ORDER BY user_count DESC;

-- Multiple columns
SELECT 
    country,
    city,
    COUNT(*) AS users
FROM users
GROUP BY country, city;

-- HAVING (filter after aggregation)
SELECT 
    category,
    AVG(price) AS avg_price,
    COUNT(*) AS product_count
FROM products
GROUP BY category
HAVING AVG(price) > 50
ORDER BY avg_price DESC;

-- Combining with JOINs
SELECT 
    u.name,
    COUNT(o.id) AS order_count,
    SUM(o.quantity * p.price) AS total_spent
FROM users u
LEFT JOIN orders o ON u.id = o.user_id
LEFT JOIN products p ON o.product_id = p.id
GROUP BY u.id, u.name
HAVING COUNT(o.id) > 0
ORDER BY total_spent DESC;

-- Date-based aggregation
SELECT 
    DATE_TRUNC('month', created_at) AS month,
    COUNT(*) AS orders,
    SUM(total) AS revenue
FROM orders
GROUP BY DATE_TRUNC('month', created_at)
ORDER BY month;

# Updated: 2024-07-13
