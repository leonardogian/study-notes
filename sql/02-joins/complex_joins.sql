-- Complex JOIN patterns for data analysis
-- Advanced SQL study notes

-- Multiple table joins with aggregation
SELECT 
    c.name AS customer,
    COUNT(DISTINCT o.id) AS total_orders,
    SUM(oi.quantity * p.price) AS total_spent,
    AVG(p.price) AS avg_product_price
FROM customers c
LEFT JOIN orders o ON c.id = o.customer_id
LEFT JOIN order_items oi ON o.id = oi.order_id
LEFT JOIN products p ON oi.product_id = p.id
WHERE o.created_at >= DATE_TRUNC('year', CURRENT_DATE)
GROUP BY c.id, c.name
HAVING COUNT(DISTINCT o.id) > 0
ORDER BY total_spent DESC
LIMIT 100;

-- Self-join for hierarchical data
WITH RECURSIVE org_tree AS (
    -- Base case: top-level employees
    SELECT 
        id, 
        name, 
        manager_id, 
        1 AS level,
        name::TEXT AS path
    FROM employees 
    WHERE manager_id IS NULL
    
    UNION ALL
    
    -- Recursive case: subordinates
    SELECT 
        e.id, 
        e.name, 
        e.manager_id, 
        ot.level + 1,
        ot.path || ' > ' || e.name
    FROM employees e
    INNER JOIN org_tree ot ON e.manager_id = ot.id
)
SELECT * FROM org_tree ORDER BY path;

-- Cross join for date dimension
SELECT 
    d.date,
    COALESCE(s.revenue, 0) AS revenue,
    COALESCE(s.orders, 0) AS orders
FROM (
    SELECT generate_series(
        '2024-01-01'::date,
        CURRENT_DATE,
        '1 day'::interval
    )::date AS date
) d
LEFT JOIN daily_sales s ON d.date = s.sale_date
ORDER BY d.date;

# Updated: 2024-05-16
