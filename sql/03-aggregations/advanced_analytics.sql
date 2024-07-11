-- Advanced SQL Analytics
-- Business intelligence queries

-- Cohort analysis
WITH cohorts AS (
    SELECT 
        user_id,
        DATE_TRUNC('month', MIN(created_at)) AS cohort_month
    FROM orders
    GROUP BY user_id
),
monthly_activity AS (
    SELECT 
        c.cohort_month,
        DATE_TRUNC('month', o.created_at) AS activity_month,
        COUNT(DISTINCT o.user_id) AS active_users
    FROM orders o
    JOIN cohorts c ON o.user_id = c.user_id
    GROUP BY c.cohort_month, DATE_TRUNC('month', o.created_at)
)
SELECT 
    cohort_month,
    activity_month,
    active_users,
    EXTRACT(MONTH FROM activity_month) - EXTRACT(MONTH FROM cohort_month) AS months_since_cohort
FROM monthly_activity
ORDER BY cohort_month, activity_month;

-- Funnel analysis
SELECT 
    COUNT(*) FILTER (WHERE step >= 1) AS visited_site,
    COUNT(*) FILTER (WHERE step >= 2) AS viewed_product,
    COUNT(*) FILTER (WHERE step >= 3) AS added_to_cart,
    COUNT(*) FILTER (WHERE step >= 4) AS started_checkout,
    COUNT(*) FILTER (WHERE step >= 5) AS completed_purchase,
    ROUND(
        100.0 * COUNT(*) FILTER (WHERE step >= 5) / 
        NULLIF(COUNT(*) FILTER (WHERE step >= 1), 0), 
        2
    ) AS conversion_rate
FROM user_funnel_events
WHERE event_date >= CURRENT_DATE - INTERVAL '30 days';

-- Year-over-year comparison
SELECT 
    DATE_TRUNC('month', created_at) AS month,
    SUM(amount) AS current_year,
    LAG(SUM(amount), 12) OVER (ORDER BY DATE_TRUNC('month', created_at)) AS previous_year,
    ROUND(
        100.0 * (SUM(amount) - LAG(SUM(amount), 12) OVER (ORDER BY DATE_TRUNC('month', created_at))) /
        NULLIF(LAG(SUM(amount), 12) OVER (ORDER BY DATE_TRUNC('month', created_at)), 0),
        2
    ) AS yoy_growth_pct
FROM sales
GROUP BY DATE_TRUNC('month', created_at)
ORDER BY month;

# Updated: 2024-07-11
