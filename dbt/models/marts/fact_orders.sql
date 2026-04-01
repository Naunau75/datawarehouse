{{ config(
    materialized='table'
) }}

WITH stg_orders AS (
    SELECT * FROM {{ ref('stg_orders') }}
),

orders_agg AS (
    SELECT
        order_id,
        customer_id,
        order_date,
        status,
        total_amount
    FROM stg_orders
)

SELECT
    o.order_id,
    o.customer_id,
    c.customer_key, -- join logic to SCD2 depending on order_date
    o.order_date,
    o.status,
    o.total_amount
FROM orders_agg o
LEFT JOIN {{ ref('dim_customers') }} c
    ON o.customer_id = c.customer_id
    AND o.order_date >= c.valid_from 
    AND o.order_date < c.valid_to
