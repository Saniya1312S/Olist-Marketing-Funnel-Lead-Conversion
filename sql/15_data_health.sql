-- 15_data_health.sql (MySQL 8)
-- Business question: Do all funnel data-health and completeness checks pass at 100%?

CREATE OR REPLACE VIEW olist_mart.data_health_checks AS
SELECT 'total_mql_8000' AS check_name, COUNT(*) AS actual_value,
       CASE WHEN COUNT(*) = 8000 THEN 'PASS' ELSE 'FAIL' END AS status
FROM olist_mart.fact_leads
UNION ALL
SELECT 'total_deals_842', SUM(converted_flag),
       CASE WHEN SUM(converted_flag) = 842 THEN 'PASS' ELSE 'FAIL' END
FROM olist_mart.fact_leads
UNION ALL
SELECT 'zero_null_origins', SUM(CASE WHEN origin IS NULL THEN 1 ELSE 0 END),
       CASE WHEN SUM(CASE WHEN origin IS NULL THEN 1 ELSE 0 END) = 0 THEN 'PASS' ELSE 'FAIL' END
FROM olist_mart.fact_leads
UNION ALL
SELECT 'monthly_deal_completeness_post_2017', SUM(CASE WHEN is_fair_benchmark = 1 AND converted_flag = 1 THEN 1 ELSE 0 END),
       CASE WHEN SUM(CASE WHEN is_fair_benchmark = 1 AND converted_flag = 1 THEN 1 ELSE 0 END) = 781 THEN 'PASS' ELSE 'FAIL' END
FROM olist_mart.fact_leads;
