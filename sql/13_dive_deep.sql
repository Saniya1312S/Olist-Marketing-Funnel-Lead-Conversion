-- 13_dive_deep.sql (MySQL 8)
-- Business question: Why do Jun-Dec 2017 leads show 3.0% conversion and a 216-day median cycle?

SELECT MIN(won_day) AS first_recorded_deal_date,
       MAX(won_day) AS last_recorded_deal_date
FROM olist_mart.fact_leads
WHERE converted_flag = 1;

SELECT cohort_period,
       COUNT(*) AS leads,
       SUM(converted_flag) AS deals,
       ROUND(100.0 * SUM(converted_flag) / COUNT(*), 2) AS conv_pct
FROM olist_mart.fact_leads
GROUP BY cohort_period;
