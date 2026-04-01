WITH source AS (
    SELECT * FROM {{ source('ecom_raw', 'products') }}
),

renamed AS (
    SELECT
        id AS product_id,
        name AS product_name,
        category,
        brand,
        CAST(price AS numeric) AS price,
        CAST(cost AS numeric) AS cost
    FROM source
)

SELECT * FROM renamed
