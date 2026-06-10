{{ config(materialized='table') }}

WITH customers AS (
    -- In a real scenario, this might source from a dbt snapshot for SCD Type 2
    SELECT 
        customer_id,
        account_id,
        user_id,
        name AS customer_name,
        email,
        country,
        plan_tier,
        created_at
    FROM {{ source('stripe', 'payments') }} -- Simulating customer info coming from source system
    QUALIFY ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY created_at DESC) = 1
)

SELECT * FROM customers
