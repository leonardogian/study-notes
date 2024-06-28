-- SQL Basics: SELECT statements
-- Learning fundamental queries

-- Basic SELECT
SELECT * FROM users;

SELECT name, email FROM users;

-- WHERE clause
SELECT * FROM users WHERE age > 18;

SELECT * FROM products 
WHERE price BETWEEN 10 AND 100;

-- Pattern matching
SELECT * FROM users 
WHERE email LIKE '%@gmail.com';

SELECT * FROM products 
WHERE name LIKE 'Phone%';

-- NULL handling
SELECT * FROM users WHERE phone IS NULL;
SELECT * FROM users WHERE phone IS NOT NULL;

-- IN operator
SELECT * FROM users 
WHERE country IN ('Brazil', 'Argentina', 'Chile');

-- ORDER BY
SELECT * FROM products 
ORDER BY price DESC;

SELECT * FROM users 
ORDER BY created_at DESC, name ASC;

-- LIMIT and OFFSET
SELECT * FROM products 
ORDER BY price DESC 
LIMIT 10 OFFSET 20;

-- DISTINCT
SELECT DISTINCT category FROM products;

-- Aliases
SELECT 
    first_name AS name,
    email AS contact
FROM users;

# Updated: 2024-06-28
