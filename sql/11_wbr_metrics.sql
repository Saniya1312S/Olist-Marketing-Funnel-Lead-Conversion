-- 11_wbr_metrics.sql (MySQL 8)
-- Business question: How do weekly leads, deals, and conversion move week-over-week against a trailing 4-week average?

WITH weekly AS (
    SELECT DATE_SUB(first_contact_date, INTERVAL WEEKDAY(first_contact_date) DAY) AS contact_week,
           COUNT(*) AS leads,
           SUM(converted_flag) AS deals,
           ROUND(100.0 * SUM(converted_flag) / COUNT(*), 2) AS conversion_pct
    FROM olist_mart.fact_leads
    WHERE is_fair_benchmark = 1
    GROUP BY DATE_SUB(first_contact_date, INTERVAL WEEKDAY(first_contact_date) DAY)
)
SELECT contact_week,
       leads,
       deals,
       conversion_pct,
       ROUND(conversion_pct - LAG(conversion_pct) OVER (ORDER BY contact_week), 2) AS wow_change_pts,
       ROUND(AVG(conversion_pct) OVER (ORDER BY contact_week ROWS BETWEEN 3 PRECEDING AND CURRENT ROW), 2) AS trailing_4w_avg_pct
FROM weekly
ORDER BY contact_week;
