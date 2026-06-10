{{ config(materialized='table') }}

WITH daily_engagement AS (
    SELECT
        user_id,
        DATE_TRUNC('day', event_timestamp) AS event_date,
        COUNT(*) AS event_count
    FROM {{ ref('stg_product__events') }}
    GROUP BY 1, 2
),

active_users AS (
    SELECT
        event_date,
        COUNT(DISTINCT user_id) AS dau,
        -- WAU/MAU would typically use a window function over dates
        COUNT(DISTINCT CASE WHEN event_date >= DATEADD('day', -7, event_date) THEN user_id END) AS wau_approx,
        COUNT(DISTINCT CASE WHEN event_date >= DATEADD('day', -30, event_date) THEN user_id END) AS mau_approx
    FROM daily_engagement
    GROUP BY 1
)

SELECT * FROM active_users
