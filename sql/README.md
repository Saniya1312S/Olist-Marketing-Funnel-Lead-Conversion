# SQL Data Pipeline — From Clicks to Customers

Plain-English ETL and monitoring flow from raw Kaggle CSVs to WBR, exceptions, and pilot scorecards (MySQL 8 syntax; logic tested locally in SQLite; not executed on a MySQL 8 server — `python/06_run_sql_pipeline_sqlite.py` saves outputs to `data/query_results/`).

```mermaid
flowchart LR
    A["olist_mql.csv & olist_closed_deals.csv"] --> B["06_setup & 07_load_raw"]
    B --> C["08_validate_load (load_reconciliation.csv)"]
    C --> D["09_clean_staging (not_provided + 1 neg-day guard)"]
    D --> E["10_build_mart (fact_leads + dim_channel + dim_cohort)"]
    E --> F["11_wbr_metrics & 12_exceptions & 13_dive_deep"]
    E --> G["14_pilot_scorecard & 15_data_health"]
```

*How to read this diagram: Follow left-to-right from raw MQL/deal CSVs (`06`–`07`), load checks (`08`), and staging cleanup (`09`) into the funnel mart (`10`) that feeds WBR, exceptions, and pilot scorecards (`11`–`15`).*

| Script | Purpose |
|---|---|
| `01`–`05` (existing) | Original database setup, load, cleaning, 12 core queries, 9 showcase queries |
| `06_setup.sql` | Create `olist_raw`, `olist_staging`, `olist_mart` schemas + `etl_run_log` |
| `07_load_raw.sql` | Load raw MQL and closed-deal CSVs unchanged via `LOAD DATA LOCAL INFILE` |
| `08_validate_load.sql` | Reconcile `8,000` leads, `842` deals, nulls, unique `mql_id`, date range |
| `09_clean_staging.sql` | Fill `60` blank origins as `not_provided` and null `1` negative `days_to_close` |
| `10_build_mart.sql` | Fact view `fact_leads` joined to `dim_channel` and `dim_cohort_period` |
| `11_wbr_metrics.sql` | Weekly leads, deals, conversion, `LAG()` WoW change, trailing 4-week avg |
| `12_exceptions.sql` | Channels falling >5 pts below `13.0%` fair benchmark |
| `13_dive_deep.sql` | Pre-Dec 2017 recording-start check (`first won_date = 2017-12-05`) |
| `14_pilot_scorecard.sql` | Baseline vs empty pilot columns for Day-30 follow-up pilot |
| `15_data_health.sql` | `data_health_checks` view with `PASS` / `FAIL` and pass rate |
| `99_run_all.sql` | Master MySQL 8 orchestration script logging to `etl_run_log` |
