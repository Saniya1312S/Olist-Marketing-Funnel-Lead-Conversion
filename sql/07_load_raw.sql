-- 07_load_raw.sql (MySQL 8)
-- Business question: How do we load the raw MQL and closed-deals CSVs unchanged?

CREATE TABLE IF NOT EXISTS olist_raw.raw_mql (
    mql_id             VARCHAR(64),
    first_contact_date DATE,
    landing_page_id    VARCHAR(64),
    origin             VARCHAR(64)
);

CREATE TABLE IF NOT EXISTS olist_raw.raw_closed_deals (
    mql_id                 VARCHAR(64),
    seller_id              VARCHAR(64),
    sdr_id                 VARCHAR(64),
    sr_id                  VARCHAR(64),
    won_date               DATETIME,
    business_segment       VARCHAR(64),
    lead_type              VARCHAR(64),
    lead_behaviour_profile VARCHAR(64),
    business_type          VARCHAR(64)
);
-- Run LOAD DATA LOCAL INFILE from data/raw/*.csv in MySQL Workbench.
