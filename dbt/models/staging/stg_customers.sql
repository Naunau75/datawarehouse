WITH source AS (
    SELECT * FROM {{ source('ecom_raw', 'customers') }}
),

renamed AS (
    SELECT
        id AS customer_id,
        first_name,
        last_name,
        email,
        phone,
        address,
        city,
        country,
        updated_at
    FROM source
)

SELECT * FROM renamed
