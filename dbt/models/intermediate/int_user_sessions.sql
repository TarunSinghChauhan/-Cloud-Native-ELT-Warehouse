WITH events AS (
    SELECT
        user_id,
        event_timestamp,
        event_id
    FROM {{ ref('stg_product__events') }}
),

lagged_events AS (
    SELECT
        *,
        LAG(event_timestamp) OVER (PARTITION BY user_id ORDER BY event_timestamp) AS previous_event_at
    FROM events
),

new_session_flag AS (
    SELECT
        *,
        CASE
            WHEN previous_event_at IS NULL THEN 1
            WHEN DATEDIFF('minute', previous_event_at, event_timestamp) >= 30 THEN 1
            ELSE 0
        END AS is_new_session
    FROM lagged_events
),

session_ids AS (
    SELECT
        *,
        SUM(is_new_session) OVER (PARTITION BY user_id ORDER BY event_timestamp ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS session_index
    FROM new_session_flag
)

SELECT
    user_id,
    session_index,
    MD5(CONCAT(user_id, CAST(session_index AS VARCHAR))) AS global_session_id,
    MIN(event_timestamp) AS session_start_at,
    MAX(event_timestamp) AS session_end_at,
    COUNT(event_id) AS event_count
FROM session_ids
GROUP BY 1, 2, 3
