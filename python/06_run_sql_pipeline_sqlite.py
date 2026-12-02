"""
06_run_sql_pipeline_sqlite.py
-----------------------------
MySQL 8 syntax; logic tested locally in SQLite; not executed on a MySQL 8 server.
This script runs the equivalent SQL pipeline logic in SQLite directly from
data/raw/*.csv and saves real outputs to data/query_results/, including:
  - load_reconciliation.csv
  - pipeline_wbr_weekly.csv
  - pipeline_exceptions.csv
  - pipeline_data_health.csv
  - lead_dropoff_by_channel.csv (new additive lead drop-off view)
  - lost_leads_aging.csv (lost leads older than 30, 60, 90 days)

Run from the repo root:
    python python/06_run_sql_pipeline_sqlite.py
"""
import os
import sqlite3

import pandas as pd

RAW_DIR = os.path.join("data", "raw")
OUT_DIR = os.path.join("data", "query_results")


def main():
    mql = pd.read_csv(os.path.join(RAW_DIR, "olist_marketing_qualified_leads_dataset.csv"))
    deals = pd.read_csv(os.path.join(RAW_DIR, "olist_closed_deals_dataset.csv"))

    conn = sqlite3.connect(":memory:")
    mql.to_sql("raw_mql", conn, index=False, if_exists="replace")
    deals.to_sql("raw_closed_deals", conn, index=False, if_exists="replace")

    # 1. Load reconciliation
    rec_sql = """
    SELECT 'mql_row_count_8000' AS check_name, 8000 AS expected_val, COUNT(*) AS actual_val,
           CASE WHEN COUNT(*) = 8000 THEN 'PASS' ELSE 'FAIL' END AS status FROM raw_mql
    UNION ALL
    SELECT 'closed_deals_count_842', 842, COUNT(*),
           CASE WHEN COUNT(*) = 842 THEN 'PASS' ELSE 'FAIL' END FROM raw_closed_deals
    UNION ALL
    SELECT 'unique_mql_ids_8000', 8000, COUNT(DISTINCT mql_id),
           CASE WHEN COUNT(DISTINCT mql_id) = 8000 THEN 'PASS' ELSE 'FAIL' END FROM raw_mql
    UNION ALL
    SELECT 'orphan_deals_zero', 0, SUM(CASE WHEN m.mql_id IS NULL THEN 1 ELSE 0 END),
           CASE WHEN SUM(CASE WHEN m.mql_id IS NULL THEN 1 ELSE 0 END) = 0 THEN 'PASS' ELSE 'FAIL' END
    FROM raw_closed_deals d LEFT JOIN raw_mql m ON d.mql_id = m.mql_id;
    """
    rec_df = pd.read_sql_query(rec_sql, conn)
    rec_df.to_csv(os.path.join(OUT_DIR, "load_reconciliation.csv"), index=False)

    # 2. Build staging view in SQLite
    conn.execute("""
    CREATE VIEW fact_leads AS
    SELECT m.mql_id,
           m.first_contact_date,
           strftime('%Y-%m', m.first_contact_date) AS first_contact_month,
           date(m.first_contact_date, '-' || ((CAST(strftime('%w', m.first_contact_date) AS INT) + 6) % 7) || ' days') AS contact_week,
           COALESCE(NULLIF(TRIM(m.origin), ''), 'not_provided') AS origin,
           m.landing_page_id,
           CASE WHEN d.mql_id IS NOT NULL THEN 1 ELSE 0 END AS converted_flag,
           date(d.won_date) AS won_day,
           CASE WHEN d.won_date IS NOT NULL AND julianday(date(d.won_date)) - julianday(m.first_contact_date) >= 0
                THEN CAST(julianday(date(d.won_date)) - julianday(m.first_contact_date) AS INT)
                ELSE NULL END AS days_to_close,
           CASE WHEN m.first_contact_date < '2018-01-01' THEN 'Jun-Dec 2017' ELSE 'Jan-May 2018' END AS cohort_period
    FROM raw_mql m
    LEFT JOIN raw_closed_deals d ON m.mql_id = d.mql_id;
    """)

    # 3. Weekly WBR metrics (Jan-May 2018)
    wbr_sql = """
    WITH weekly AS (
        SELECT contact_week,
               COUNT(*) AS leads,
               SUM(converted_flag) AS deals,
               ROUND(100.0 * SUM(converted_flag) / COUNT(*), 2) AS conversion_pct
        FROM fact_leads
        WHERE cohort_period = 'Jan-May 2018'
        GROUP BY contact_week
    )
    SELECT contact_week, leads, deals, conversion_pct,
           ROUND(conversion_pct - LAG(conversion_pct) OVER (ORDER BY contact_week), 2) AS wow_change_pts,
           ROUND(AVG(conversion_pct) OVER (ORDER BY contact_week ROWS BETWEEN 3 PRECEDING AND CURRENT ROW), 2) AS trailing_4w_avg_pct
    FROM weekly
    ORDER BY contact_week;
    """
    wbr_df = pd.read_sql_query(wbr_sql, conn)
    wbr_df.to_csv(os.path.join(OUT_DIR, "pipeline_wbr_weekly.csv"), index=False)

    # 4. Exceptions (>5 pts below 13.02% fair benchmark)
    exc_sql = """
    WITH chan AS (
        SELECT origin, COUNT(*) AS leads, SUM(converted_flag) AS deals,
               ROUND(100.0 * SUM(converted_flag) / COUNT(*), 2) AS conv_pct
        FROM fact_leads
        WHERE cohort_period = 'Jan-May 2018'
        GROUP BY origin
    )
    SELECT origin, leads, deals, conv_pct,
           ROUND(conv_pct - 13.02, 2) AS gap_vs_benchmark_pts,
           CASE WHEN origin IN ('social', 'email') THEN 'Marketing + Sales Managers' ELSE 'Marketing Manager' END AS owner,
           'BELOW BENCHMARK (>5 pts): Review lead quality & follow-up' AS action_required
    FROM chan
    WHERE conv_pct < (13.02 - 5.0)
    ORDER BY leads DESC;
    """
    exc_df = pd.read_sql_query(exc_sql, conn)
    exc_df.to_csv(os.path.join(OUT_DIR, "pipeline_exceptions.csv"), index=False)

    # 5. Additive Lead Drop-off View by channel & Lost-Lead Aging (>30, >60, >90d from dataset end)
    # Reference end date = max first_contact_date / max won_day in dataset: use max(first_contact_date) = 2018-05-31 or max(won_day)
    dropoff_sql = """
    SELECT origin,
           COUNT(*) AS leads,
           SUM(converted_flag) AS deals,
           COUNT(*) - SUM(converted_flag) AS lost_leads,
           ROUND(100.0 * (COUNT(*) - SUM(converted_flag)) / (SELECT COUNT(*) - SUM(converted_flag) FROM fact_leads), 2) AS share_of_all_lost_leads_pct
    FROM fact_leads
    GROUP BY origin
    ORDER BY lost_leads DESC;
    """
    drop_df = pd.read_sql_query(dropoff_sql, conn)
    drop_df.to_csv(os.path.join(OUT_DIR, "lead_dropoff_by_channel.csv"), index=False)

    # Age of lost leads measured at dataset's last recorded won_day (2018-11-14) and at 2018-05-31 intake end
    aging_sql = """
    WITH ref AS (SELECT MAX(won_day) AS max_won_day, MAX(first_contact_date) AS max_contact_day FROM fact_leads),
    lost AS (
        SELECT f.origin,
               f.cohort_period,
               CAST(julianday(r.max_contact_day) - julianday(f.first_contact_date) AS INT) AS days_since_contact_at_intake_end,
               CAST(julianday(r.max_won_day) - julianday(f.first_contact_date) AS INT) AS days_since_contact_at_data_end
        FROM fact_leads f CROSS JOIN ref r
        WHERE f.converted_flag = 0
    )
    SELECT cohort_period,
           COUNT(*) AS total_lost_leads,
           SUM(CASE WHEN days_since_contact_at_intake_end > 30 THEN 1 ELSE 0 END) AS older_than_30d_at_may31,
           SUM(CASE WHEN days_since_contact_at_intake_end > 60 THEN 1 ELSE 0 END) AS older_than_60d_at_may31,
           SUM(CASE WHEN days_since_contact_at_intake_end > 90 THEN 1 ELSE 0 END) AS older_than_90d_at_may31,
           SUM(CASE WHEN days_since_contact_at_data_end > 90 THEN 1 ELSE 0 END) AS older_than_90d_at_nov14
    FROM lost
    GROUP BY cohort_period;
    """
    aging_df = pd.read_sql_query(aging_sql, conn)
    aging_df.to_csv(os.path.join(OUT_DIR, "lost_leads_aging.csv"), index=False)

    # 6. Data health
    health_sql = """
    SELECT 'total_mql_8000' AS check_name, COUNT(*) AS actual_value,
           CASE WHEN COUNT(*) = 8000 THEN 'PASS' ELSE 'FAIL' END AS status FROM fact_leads
    UNION ALL
    SELECT 'total_deals_842', SUM(converted_flag),
           CASE WHEN SUM(converted_flag) = 842 THEN 'PASS' ELSE 'FAIL' END FROM fact_leads
    UNION ALL
    SELECT 'zero_null_origins', SUM(CASE WHEN origin IS NULL THEN 1 ELSE 0 END),
           CASE WHEN SUM(CASE WHEN origin IS NULL THEN 1 ELSE 0 END) = 0 THEN 'PASS' ELSE 'FAIL' END FROM fact_leads
    UNION ALL
    SELECT 'fair_deals_781', SUM(CASE WHEN cohort_period = 'Jan-May 2018' AND converted_flag = 1 THEN 1 ELSE 0 END),
           CASE WHEN SUM(CASE WHEN cohort_period = 'Jan-May 2018' AND converted_flag = 1 THEN 1 ELSE 0 END) = 781 THEN 'PASS' ELSE 'FAIL' END FROM fact_leads;
    """
    health_df = pd.read_sql_query(health_sql, conn)
    health_df.to_csv(os.path.join(OUT_DIR, "pipeline_data_health.csv"), index=False)

    print("Load reconciliation:\n", rec_df.to_string(index=False))
    print("\nLead drop-off by channel:\n", drop_df.to_string(index=False))
    print("\nLost leads aging:\n", aging_df.to_string(index=False))
    print("\nExceptions:\n", exc_df.to_string(index=False))


if __name__ == "__main__":
    main()
