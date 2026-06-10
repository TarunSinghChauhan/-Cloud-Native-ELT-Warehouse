{% macro test_row_count_anomaly(model, threshold=0.2) %}

WITH counts AS (
    SELECT 
        COUNT(*) AS row_count,
        MIN(inserted_at) AS run_time -- assuming an audit col
    FROM {{ model }}
),

historical AS (
    -- Simulating historical check; in reality search an audit table
    SELECT AVG(row_count) as avg_count FROM (
        SELECT COUNT(*) as row_count FROM {{ model }}
    )
)

SELECT * FROM counts, historical
WHERE ABS(counts.row_count - historical.avg_count) / historical.avg_count > {{ threshold }}

{% endmacro %}
