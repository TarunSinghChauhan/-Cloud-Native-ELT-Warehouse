WITH source AS (
    SELECT * FROM {{ source('salesforce', 'opportunities') }}
),

renamed AS (
    SELECT
        opportunity_id,
        account_id,
        contact_id,
        stage,
        amount AS opportunity_amount,
        CAST(close_date AS DATE) AS close_date,
        owner_id,
        lead_source,
        created_at AS created_at
    FROM source
)

SELECT * FROM renamed
