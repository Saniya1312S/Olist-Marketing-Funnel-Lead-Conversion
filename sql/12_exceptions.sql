-- 12_exceptions.sql (MySQL 8)
-- Business question: Which channels convert more than 5.0 percentage points below the 13.02% fair-period benchmark?

WITH chan AS (
    SELECT origin,
           COUNT(*) AS leads,
           SUM(converted_flag) AS deals,
           ROUND(100.0 * SUM(converted_flag) / COUNT(*), 2) AS conv_pct
    FROM olist_mart.fact_leads
    WHERE is_fair_benchmark = 1
    GROUP BY origin
)
SELECT origin,
       leads,
       deals,
       conv_pct,
       ROUND(conv_pct - 13.02, 2) AS gap_vs_benchmark_pts,
       CASE WHEN origin IN ('social', 'email') THEN 'Marketing + Sales Managers'
            ELSE 'Marketing Manager' END AS owner,
       'BELOW BENCHMARK (>5 pts): Review lead quality & follow-up' AS action_required
FROM chan
WHERE conv_pct < (13.02 - 5.0)
ORDER BY leads DESC;
