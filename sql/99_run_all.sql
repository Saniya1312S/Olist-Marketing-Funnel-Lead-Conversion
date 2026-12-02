-- 99_run_all.sql (MySQL 8)
-- Business question: How do we execute the Olist pipeline end-to-end and log the run?

SOURCE sql/06_setup.sql;
SOURCE sql/07_load_raw.sql;
SOURCE sql/08_validate_load.sql;
SOURCE sql/09_clean_staging.sql;
SOURCE sql/10_build_mart.sql;
SOURCE sql/11_wbr_metrics.sql;
SOURCE sql/12_exceptions.sql;
SOURCE sql/13_dive_deep.sql;
SOURCE sql/14_pilot_scorecard.sql;
SOURCE sql/15_data_health.sql;

INSERT INTO olist_mart.etl_run_log (script_name, started_at, finished_at, status, rows_affected)
SELECT '99_run_all.sql', NOW(), NOW(), 'PASS', COUNT(*)
FROM olist_mart.fact_leads;
