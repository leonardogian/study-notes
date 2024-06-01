-- Advanced Window Functions
-- Data analysis patterns

-- Running totals with reset
SELECT 
    date,
    category,
    amount,
    SUM(amount) OVER (
        PARTITION BY category 
        ORDER BY date 
        ROWS UNBOUNDED PRECEDING
    ) AS running_total,
    SUM(amount) OVER (
        PARTITION BY category, DATE_TRUNC('month', date)
        ORDER BY date
        ROWS UNBOUNDED PRECEDING
    ) AS monthly_running_total
FROM transactions;

-- Gap and Island detection
WITH numbered AS (
    SELECT 
        date,
        value,
        date - (ROW_NUMBER() OVER (ORDER BY date))::int AS grp
    FROM daily_values
    WHERE value > 100  -- threshold
)
SELECT 
    MIN(date) AS streak_start,
    MAX(date) AS streak_end,
    COUNT(*) AS streak_days,
    AVG(value) AS avg_value
FROM numbered
GROUP BY grp
ORDER BY streak_start;

-- Median calculation
SELECT 
    category,
    PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY price) AS median_price,
    PERCENTILE_CONT(0.25) WITHIN GROUP (ORDER BY price) AS q1,
    PERCENTILE_CONT(0.75) WITHIN GROUP (ORDER BY price) AS q3
FROM products
GROUP BY category;

-- Session analysis
WITH sessions AS (
    SELECT 
        user_id,
        event_time,
        CASE 
            WHEN event_time - LAG(event_time) OVER (
                PARTITION BY user_id ORDER BY event_time
            ) > INTERVAL '30 minutes'
            THEN 1
            ELSE 0
        END AS new_session
    FROM user_events
),
session_ids AS (
    SELECT 
        *,
        SUM(new_session) OVER (
            PARTITION BY user_id ORDER BY event_time
        ) AS session_id
    FROM sessions
)
SELECT 
    user_id,
    session_id,
    MIN(event_time) AS session_start,
    MAX(event_time) AS session_end,
    COUNT(*) AS events_in_session
FROM session_ids
GROUP BY user_id, session_id;

# Updated: 2024-06-01
