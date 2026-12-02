-- 09_clean_staging.sql (MySQL 8)
-- Business question: How do we preserve all 8,000 leads while labelling blank origins and isolating invalid cycle dates?

DROP TABLE IF EXISTS olist_staging.stg_leads;
CREATE TABLE olist_staging.stg_leads AS
SELECT
    m.mql_id,
    m.first_contact_date,
    DATE_FORMAT(m.first_contact_date, '%Y-%m') AS first_contact_month,
    COALESCE(NULLIF(TRIM(m.origin), ''), 'not_provided') AS origin,  -- labels 60 blank rows
    m.landing_page_id,
    CASE WHEN d.mql_id IS NOT NULL THEN 1 ELSE 0 END AS converted_flag,
    DATE(d.won_date) AS won_day,
    CASE WHEN d.won_date IS NOT NULL AND DATEDIFF(DATE(d.won_date), m.first_contact_date) >= 0
         THEN DATEDIFF(DATE(d.won_date), m.first_contact_date)
         ELSE NULL END AS days_to_close,  -- excludes 1 deal won before first contact
    CASE WHEN m.first_contact_date < '2018-01-01' THEN 'Jun-Dec 2017' ELSE 'Jan-May 2018' END AS cohort_period
FROM olist_raw.raw_mql m
LEFT JOIN olist_raw.raw_closed_deals d ON m.mql_id = d.mql_id;
