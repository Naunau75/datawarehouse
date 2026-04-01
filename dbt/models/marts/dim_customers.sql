{{ config(
    materialized='table'
) }}

-- This demonstrates a Slowly Changing Dimension (SCD) Type 2 concept logic.
-- In a real dbt project, we would likely use a dbt snapshot, but for a 
-- straightforward SQL implementation demonstrating the concept:
WITH customer_history AS (
    SELECT 
        customer_id,
        first_name,
        last_name,
        email,
        phone,
        address,
        city,
        country,
        updated_at AS valid_from,
        -- Generate surrogate key
        md5(customer_id || address || updated_at) AS customer_key,
        -- Find the next update date to set the valid_to
        LEAD(updated_at) OVER (PARTITION BY customer_id ORDER BY updated_at) AS valid_to
    FROM {{ ref('stg_customers') }}
)

SELECT
    customer_key,
    customer_id,
    first_name,
    last_name,
    email,
    phone,
    address,
    city,
    country,
    valid_from,
    COALESCE(valid_to, '9999-12-31'::timestamp) AS valid_to,
    CASE WHEN valid_to IS NULL THEN TRUE ELSE FALSE END AS is_current_record
FROM customer_history
