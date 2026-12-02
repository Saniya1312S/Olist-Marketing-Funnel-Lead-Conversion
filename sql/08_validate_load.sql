-- 08_validate_load.sql (MySQL 8)
-- Business question: Do loaded MQLs (8,000), deals (842), uniqueness, and date bounds match source files?

SELECT 'mql_row_count_8000' AS check_name, 8000 AS expected_val, COUNT(*) AS actual_val,
       CASE WHEN COUNT(*) = 8000 THEN 'PASS' ELSE 'FAIL' END AS status
FROM olist_raw.raw_mql
UNION ALL
SELECT 'closed_deals_count_842', 842, COUNT(*),
       CASE WHEN COUNT(*) = 842 THEN 'PASS' ELSE 'FAIL' END
FROM olist_raw.raw_closed_deals
UNION ALL
SELECT 'unique_mql_ids_8000', 8000, COUNT(DISTINCT mql_id),
       CASE WHEN COUNT(DISTINCT mql_id) = 8000 THEN 'PASS' ELSE 'FAIL' END
FROM olist_raw.raw_mql
UNION ALL
SELECT 'orphan_deals_zero', 0, SUM(CASE WHEN m.mql_id IS NULL THEN 1 ELSE 0 END),
       CASE WHEN SUM(CASE WHEN m.mql_id IS NULL THEN 1 ELSE 0 END) = 0 THEN 'PASS' ELSE 'FAIL' END
FROM olist_raw.raw_closed_deals d LEFT JOIN olist_raw.raw_mql m ON d.mql_id = m.mql_id;
