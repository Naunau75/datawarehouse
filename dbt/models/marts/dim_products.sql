{{ config(
    materialized='table'
) }}

WITH source AS (
    SELECT * FROM {{ ref('stg_products') }}
)

SELECT
    product_id,
    product_name,
    category,
    brand,
    price,
    cost,
    (price - cost) AS expected_margin
FROM source
