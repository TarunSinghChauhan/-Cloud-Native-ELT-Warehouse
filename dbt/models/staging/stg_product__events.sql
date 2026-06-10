{{
    config(
        materialized='incremental',
        unique_key='event_id',
        on_schema_change='fail'
    )
}}

WITH source AS (
    SELECT 
        *,
        -- Generate unique uuid for events if missing
        MD5(concat(user_id, event_timestamp, event_type, session_id)) AS event_id
    FROM {{ source('product', 'events') }}
    {% if is_incremental() %}
    WHERE event_timestamp > (SELECT max(event_timestamp) FROM {{ this }})
    {% endif %}
),

renamed AS (
    SELECT
        event_id,
        user_id,
        account_id,
        LOWER(event_type) AS event_type,
        event_timestamp,
        feature_name,
        session_id,
        device_type,
        plan_tier
    FROM source
)

SELECT * FROM renamed
