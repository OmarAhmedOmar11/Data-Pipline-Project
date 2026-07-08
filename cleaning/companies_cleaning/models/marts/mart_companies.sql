WITH cleaned AS (
    SELECT * FROM {{ ref('stg_companies') }}
),

classified AS (
    SELECT
        company_number,
        company_name_clean      AS company_name,
        company_status,
        company_type,
        date_of_creation,
        address_line_1,
        locality,
        postal_code_clean       AS postal_code,
        inserted_at,

        -- تصنيف حسب عمر الشركة
        CASE
            WHEN date_of_creation >= CURRENT_DATE - INTERVAL '2 years'  THEN 'New'
            WHEN date_of_creation >= CURRENT_DATE - INTERVAL '5 years'  THEN 'Growing'
            WHEN date_of_creation >= CURRENT_DATE - INTERVAL '10 years' THEN 'Established'
            ELSE 'Mature'
        END AS company_age_category,

        -- تصنيف حسب نوع الشركة
        CASE
            WHEN company_type = 'ltd'                    THEN 'Private Limited'
            WHEN company_type = 'plc'                    THEN 'Public Limited'
            WHEN company_type LIKE '%partnership%'       THEN 'Partnership'
            WHEN company_type LIKE '%llp%'               THEN 'LLP'
            ELSE 'Other'
        END AS company_category,

        -- هل الشركة نشطة؟
        CASE
            WHEN company_status = 'active' THEN TRUE
            ELSE FALSE
        END AS is_active

    FROM cleaned
)

SELECT * FROM classified
