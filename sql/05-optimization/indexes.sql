-- SQL Optimization - Indexes and Query Performance

-- Creating indexes
CREATE INDEX idx_users_email ON users(email);

CREATE INDEX idx_orders_user_date 
ON orders(user_id, created_at);

-- Unique index
CREATE UNIQUE INDEX idx_users_email_unique 
ON users(email);

-- Partial index
CREATE INDEX idx_active_users 
ON users(email) 
WHERE is_active = true;

-- Expression index
CREATE INDEX idx_users_lower_email 
ON users(LOWER(email));

-- Explain query plan
EXPLAIN ANALYZE
SELECT * FROM users WHERE email = 'test@example.com';

-- Common optimization patterns

-- Use covering indexes
CREATE INDEX idx_products_category_price 
ON products(category, price) 
INCLUDE (name);

-- Avoid SELECT *
-- Bad
SELECT * FROM large_table WHERE id = 1;
-- Good
SELECT id, name, email FROM large_table WHERE id = 1;

-- Use EXISTS instead of IN for large subqueries
-- Instead of:
SELECT * FROM users 
WHERE id IN (SELECT user_id FROM orders);

-- Use:
SELECT * FROM users u
WHERE EXISTS (
    SELECT 1 FROM orders o WHERE o.user_id = u.id
);

-- Batch operations for large updates
UPDATE users SET status = 'archived'
WHERE created_at < '2020-01-01'
LIMIT 1000;

# Updated: 2024-05-30
