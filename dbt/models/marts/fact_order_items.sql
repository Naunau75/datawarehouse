{{ config(
    materialized='table'
) }}

WITH stg_order_items AS (
    SELECT * FROM {{ ref('stg_order_items') }}
),

stg_orders AS (
    SELECT order_id, status FROM {{ ref('stg_orders') }}
),

dim_products AS (
    SELECT * FROM {{ ref('dim_products') }}
)

SELECT
    oi.order_item_id,
    oi.order_id,
    oi.product_id,
    p.category,
    oi.quantity,
    oi.unit_price,
    p.cost AS unit_cost,
    (oi.unit_price * oi.quantity) AS total_revenue,
    ((oi.unit_price - p.cost) * oi.quantity) AS total_margin,
    o.status AS order_status
FROM stg_order_items oi
LEFT JOIN stg_orders o ON oi.order_id = o.order_id
LEFT JOIN dim_products p ON oi.product_id = p.product_id
