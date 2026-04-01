{{ config(
    materialized='table'
) }}

WITH RECURSIVE date_spine AS (
    SELECT '2020-01-01'::date AS date_day
    UNION ALL
    SELECT (date_day + interval '1 day')::date
    FROM date_spine
    WHERE date_day < '2030-01-01'::date
)

SELECT
    date_day,
    EXTRACT(year FROM date_day) AS year,
    EXTRACT(month FROM date_day) AS month,
    EXTRACT(day FROM date_day) AS day,
    EXTRACT(isodow FROM date_day) AS day_of_week
FROM date_spine
