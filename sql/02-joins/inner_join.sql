-- SQL JOINs - Combining Tables
-- Understanding different join types

-- Sample schema:
-- users (id, name, email)
-- orders (id, user_id, product_id, quantity, created_at)
-- products (id, name, price, category)

-- INNER JOIN: Only matching rows
SELECT 
    u.name,
    o.id AS order_id,
    p.name AS product_name,
    o.quantity
FROM users u
INNER JOIN orders o ON u.id = o.user_id
INNER JOIN products p ON o.product_id = p.id;

-- LEFT JOIN: All from left, matching from right
SELECT 
    u.name,
    COUNT(o.id) AS order_count
FROM users u
LEFT JOIN orders o ON u.id = o.user_id
GROUP BY u.id, u.name;

-- RIGHT JOIN: All from right, matching from left
SELECT 
    p.name AS product,
    COUNT(o.id) AS times_ordered
FROM orders o
RIGHT JOIN products p ON o.product_id = p.id
GROUP BY p.id, p.name;

-- FULL OUTER JOIN: All rows from both tables
SELECT 
    u.name,
    o.id AS order_id
FROM users u
FULL OUTER JOIN orders o ON u.id = o.user_id;

-- Self JOIN
SELECT 
    e.name AS employee,
    m.name AS manager
FROM employees e
LEFT JOIN employees m ON e.manager_id = m.id;

# Updated: 2024-07-10
