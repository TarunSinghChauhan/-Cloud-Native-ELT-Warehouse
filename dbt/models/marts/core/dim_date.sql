{{ config(materialized='table') }}

WITH date_spine AS (
    {{ dbt_utils.date_spine(
        datepart="day",
        start_date="cast('2023-01-01' as date)",
        end_date="cast('2025-01-01' as date)"
    )
    }}
)

SELECT
    date_day,
    EXTRACT(year FROM date_day) AS year,
    EXTRACT(month FROM date_day) AS month,
    EXTRACT(day FROM date_day) AS day,
    EXTRACT(dayofweek FROM date_day) AS day_of_week,
    EXTRACT(quarter FROM date_day) AS quarter,
    TO_CHAR(date_day, 'MMMM') AS month_name
FROM date_spine
