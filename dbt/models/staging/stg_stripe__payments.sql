WITH source AS (
    SELECT * FROM {{ source('stripe', 'payments') }}
),

renamed AS (
    SELECT
        payment_id,
        customer_id,
        amount / 100.0 AS amount_usd, -- assuming storage in cents
        currency,
        LOWER(status) AS status,
        payment_method,
        metadata_plan_tier AS plan_tier,
        created_at AS payment_at
    FROM source
)

SELECT * FROM renamed
