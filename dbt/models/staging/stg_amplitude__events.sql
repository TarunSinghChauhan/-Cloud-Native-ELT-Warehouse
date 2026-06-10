WITH source AS (
    SELECT * FROM {{ source('amplitude', 'events') }}
),

renamed AS (
    SELECT
        event_id,
        user_id,
        event_name,
        event_time AS event_at,
        device_type,
        country,
        session_duration_seconds,
        pages_visited,
        referrer
    FROM source
)

SELECT * FROM renamed
