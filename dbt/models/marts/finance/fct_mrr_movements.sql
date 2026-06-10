{{ config(materialized='table') }}

WITH subscriptions AS (
    SELECT * FROM {{ ref('int_customer_subscriptions') }}
),

mrr_movements AS (
    SELECT
        customer_id,
        month,
        movement_type,
        CASE 
            WHEN movement_type = 'New' THEN monthly_revenue 
            ELSE 0 
        END AS new_mrr,
        CASE 
            WHEN movement_type = 'Expansion' THEN monthly_revenue - prev_month_revenue 
            ELSE 0 
        END AS expansion_mrr,
        CASE 
            WHEN movement_type = 'Contraction' THEN monthly_revenue - prev_month_revenue 
            ELSE 0 
        END AS contraction_mrr,
        monthly_revenue AS ending_mrr
    FROM subscriptions
)

SELECT * FROM mrr_movements
