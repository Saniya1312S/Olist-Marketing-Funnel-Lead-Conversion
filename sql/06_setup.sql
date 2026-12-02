-- 06_setup.sql (MySQL 8)
-- Business question: How do we organize raw, staging, and mart layers for the funnel pipeline?

CREATE DATABASE IF NOT EXISTS olist_raw;
CREATE DATABASE IF NOT EXISTS olist_staging;
CREATE DATABASE IF NOT EXISTS olist_mart;

CREATE TABLE IF NOT EXISTS olist_mart.etl_run_log (
    run_id        INT AUTO_INCREMENT PRIMARY KEY,
    script_name   VARCHAR(64) NOT NULL,
    started_at    DATETIME    NOT NULL,
    finished_at   DATETIME    NOT NULL,
    status        VARCHAR(16) NOT NULL,
    rows_affected INT         NOT NULL
);
