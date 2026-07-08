WITH source AS (
    SELECT * FROM {{ source('raw', 'raw_companies') }}
),

cleaned AS (
    SELECT
        company_number,
        
       
        TRIM(UPPER(
            REPLACE(REPLACE(REPLACE(
                company_name,
            'LIMITED', 'LTD'),
            'LTD.', 'LTD'),
            '  ', ' ')
        )) AS company_name_clean,
        
     
        LOWER(TRIM(company_status)) AS company_status,
        
      
        LOWER(TRIM(company_type)) AS company_type,
        
        date_of_creation,
        
     
        TRIM(address_line_1) AS address_line_1,
        TRIM(locality)       AS locality,
        UPPER(TRIM(REPLACE(postal_code, ' ', ''))) AS postal_code_clean,
        
        
        inserted_at

    FROM source
    WHERE company_number IS NOT NULL
      AND company_name   IS NOT NULL
)

SELECT * FROM cleaned
