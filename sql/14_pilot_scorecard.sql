-- 14_pilot_scorecard.sql (MySQL 8)
-- Business question: How do we track the Day-30 follow-up pilot against the Jan-May 2018 fair baseline?

CREATE OR REPLACE VIEW olist_mart.pilot_scorecard_view AS
SELECT 'Day-30 Follow-Up & Wolf Nurture' AS pilot_name,
       COUNT(*) AS baseline_fair_leads,
       SUM(converted_flag) AS baseline_fair_deals,
       ROUND(100.0 * SUM(CASE WHEN days_to_close <= 30 THEN 1 ELSE 0 END) / COUNT(days_to_close), 1) AS baseline_pct_closed_30d,
       NULL AS pilot_control_pct_30d,
       NULL AS pilot_treatment_pct_30d,
       'PENDING PILOT' AS decision_status
FROM olist_mart.fact_leads
WHERE is_fair_benchmark = 1;
