-- 10_build_mart.sql (MySQL 8)
-- Business question: How do we expose a clean lead fact view joined to channel and cohort-period dimensions?

CREATE OR REPLACE VIEW olist_mart.dim_channel AS
SELECT 'organic_search' AS origin, 'Search' AS channel_group, 'SCALE' AS action_tier UNION ALL
SELECT 'paid_search', 'Search', 'SCALE (check CAC)' UNION ALL
SELECT 'direct_traffic', 'Other known', 'SCALE' UNION ALL
SELECT 'social', 'Social + email', 'REVIEW QUALITY' UNION ALL
SELECT 'email', 'Social + email', 'REVIEW QUALITY' UNION ALL
SELECT 'unknown', 'Unknown / blank', 'FIX TRACKING' UNION ALL
SELECT 'not_provided', 'Unknown / blank', 'FIX TRACKING' UNION ALL
SELECT 'referral', 'Other known', 'WATCH' UNION ALL
SELECT 'display', 'Other known', 'WATCH' UNION ALL
SELECT 'other', 'Other known', 'WATCH' UNION ALL
SELECT 'other_publicities', 'Other known', 'WATCH';

CREATE OR REPLACE VIEW olist_mart.dim_cohort_period AS
SELECT 'Jun-Dec 2017' AS cohort_period, 0 AS is_fair_benchmark UNION ALL
SELECT 'Jan-May 2018', 1;

CREATE OR REPLACE VIEW olist_mart.fact_leads AS
SELECT s.*, c.channel_group, c.action_tier, p.is_fair_benchmark
FROM olist_staging.stg_leads s
JOIN olist_mart.dim_channel c ON s.origin = c.origin
JOIN olist_mart.dim_cohort_period p ON s.cohort_period = p.cohort_period;
