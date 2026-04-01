WITH source AS (
    SELECT * FROM {{ source('ecom_raw', 'orders') }}
),

renamed AS (
    SELECT
        id AS order_id,
        customer_id,
        status, -- e.g. 'completed', 'returned', 'processing'
        created_at AS order_date,
        CAST(total_amount AS numeric) AS total_amount
    FROM source
)

SELECT * FROM renamed
