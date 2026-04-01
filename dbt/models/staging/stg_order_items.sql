WITH source AS (
    SELECT * FROM {{ source('ecom_raw', 'order_items') }}
),

renamed AS (
    SELECT
        id AS order_item_id,
        order_id,
        product_id,
        quantity,
        CAST(unit_price AS numeric) AS unit_price
    FROM source
)

SELECT * FROM renamed
