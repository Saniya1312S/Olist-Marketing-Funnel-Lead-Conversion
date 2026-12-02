# Interview Kit — From Clicks to Customers: Funnel Conversion and Lead Drop-off Analytics

> **Real-world analogy:** Seller acquisition works like a B2B sales funnel—lead intake -> SDR qualification -> consultative closing—where Marketing owns lead quality and Sales owns speed-to-lead and Day-30 follow-up.
>
> **BI tool transferability:** This is an Excel-led project (`6` native PivotTables, `6` charts, `22` `Checks`) paired with an optional interactive HTML demo; the underlying star-style SQL views transfer cleanly to Tableau or QuickSight.

---

## 1. 60-Second Spoken Pitch

> Only `10.5%` of Olist's `8,000` leads (`842` deals) sign up as sellers, and naive totals hide a major reporting trap. Using Python, MySQL 8 SQL tested locally in SQLite, and a `15`-sheet Excel workbook with `6` native PivotTables, I audited all `8,000` leads and caught that the first closed deal appears on `5 December 2017`. Because earlier months miss wins, `Jan–May 2018` (`13.0%` conversion, `12.5`-day median close) is the fair benchmark. There, Search drives `55.1%` of wins (`14.74%`), while `social` and `email` convert at `5.72%` (`social` takes `23` median days), and `14.4%` of leads have no recorded source (`21.0%` conversion). I recommend fixing `social` and `email` qualification (`R1`, cost data needed before any budget move), making source tracking mandatory (`R3`), and adding a `30`-day follow-up routine (`R4`, speed-only). Closing half the `social + email` gap yields an estimated `63.0` extra deals, testable in a `30`-day signal / `60–90`-day SDR pilot.

---

## 2. Two-Minute Explanation Script (No Notes)

1. **Business problem:** Only `10.5%` of Olist's `8,000` leads (`842` deals) sign up as sellers, while budget and sales rep capacity are limited.
2. **Data & validation:** I left-joined the `8,000` MQLs and `842` closed deals in Python and MySQL 8 without deleting rows (preserving `60` blank origins as `not_provided` and isolating `1` negative-day deal from timing stats), verified by `sql/08_validate_load.sql` (`4/4 PASS`) and `python/verify_numbers.py` (`32/32 PASS` from `data/raw/*.csv`).
3. **Three key findings:** (1) Deal recording appears incomplete before December 2017 (first deal `5 Dec 2017`), making `Jun-Dec 2017` look like `3.0%` (`216`d median) vs the fair `Jan-May 2018` benchmark (`13.0%`, `12.5`d median, `70.6%` within 30 days); (2) Search drives `55.1%` of fair deals (`14.7%`), while `social` (`6.3%`, `23`d median) and `email` (`4.0%`) bring `24.5%` of all lost leads; (3) `14.4%` unattributed fair leads (`unknown` / `not_provided`) convert at `21.0%`.
4. **Recommendation, estimate & pilot:** I proposed a lead-quality and follow-up fix on `social` and `email` (`R1`; cost data needed before any budget change), enforcing mandatory UTM/source capture (`R3`), and setting a Day-30 follow-up pilot (`R4`). Using `25% / 50% / 75%` gap closure toward Search (`14.74%`), I estimated `social + email` improvements could yield `31.5 / 63.0 / 94.5` extra deals (`+4.0% / +8.1% / +12.1%`), with first signal at `30` days and confirmation in `60–90` days (via a 50/50 SDR split test).
5. **Next step:** Confirm pre-Dec 2017 and May 2018 logging with the data owner, and connect ad-spend data to evaluate `paid_search` CAC.

---

## 3. Concepts in Plain Words (One-Page Quick Reference)

- **95% Wilson confidence range:** A safe low-to-high band around a small channel's conversion rate. For `display` (`5` sign-ups in `75` fair leads = `6.7%`), the range is `2.9%` to `14.7%`, warning against deciding on small channels alone.
- **Source not recorded:** Leads whose marketing origin is `'unknown'` or blank (`not_provided`). In `Jan–May 2018`, they are `14.4%` of leads (`861`) and convert at `21.0%`, hiding a quarter of seller wins.
- **What a pilot is:** A `50/50` split test on incoming `social` and `email` leads comparing faster Day-30 SDR follow-up against standard handling.
- **First sign vs confirmed:** "First sign" (`30` days, when `70.6%` of fair deals close) shows early direction; "confirmed" (`60–90` days) covers slower `social` (`P75 = 64.5`d) and `wolf` deals.
- **Why estimates, not results:** Public Kaggle data has no ad spend, CAC, or live test, so `31.5 / 63.0 / 94.5` are labelled projections.

---

## 4. Three STAR Stories

### Story A — Dive Deep (Pre-December 2017 Recording Trap)
- **Situation:** Headline conversion (`10.5%`) and `90+`-day cycle share (`17.8%`) made the funnel look sluggish and late-2017 marketing look broken (`3.0%`).
- **Task:** Determine whether 2017 truly underperformed or if a data-coverage boundary caused both anomalies.
- **Action:** Queried `MIN(won_day)` and monthly won deals (`sql/13_dive_deep.sql`, `sql/05` A7) and ran a fixed-window cohort close curve (`sql/05` A5).
- **Result (Proposed):** Found the first deal was won on `5 Dec 2017`, meaning `Jun-Nov 2017` leads only appear if they closed late (`216`d median). Separated `Jan-May 2018` (`13.0%`, `12.5`d median, `13.2% > 90d`) as the fair benchmark and added a monthly completeness check in `sql/15_data_health.sql`.

### Story B — Bias for Action (Time-to-Result Matrix & Exception Alerts)
- **Situation:** Marketing lacked a channel-specific timeline for when campaign changes should show up in closed deals.
- **Task:** Turn fair-period conversion and cycle-length distributions into an operational decision table and weekly exception alert.
- **Action:** Built `Action_Matrix` (Time-to-Result percentiles per channel) and `Exceptions` (flagging channels `> 5` pts below `13.0%`) in `excel/Olist_Funnel_Dashboard.xlsx` via Excel COM without breaking the 6 native PivotTables.
- **Result (Estimated):** Highlighted that `social` takes `23.0` median days (`P75 = 64.5`d) vs `13.0`d for Search, setting realistic `30`-day signal / `60–90`-day confirmation windows for `R1` (`31.5 / 63.0 / 94.5` estimated extra deals).

### Story C — Ownership of Data Accuracy (Reconciliation Across 4 Tools)
- **Situation:** Results lived across Python, MySQL 8, Excel (`6` PivotTables), and an HTML dashboard.
- **Task:** Ensure zero drift between tools and protect the native PivotTables during Excel upgrades.
- **Action:** Built `python/verify_numbers.py` recomputing `32` checks directly from `data/raw/*.csv`, extended Excel via COM (`Checks` `22/22 OK`), and audited every `R1`/`R4` formula (`31.5 / 63.0 / 94.5` coincidence documented).
- **Result:** Reconciled `8,000` MQLs, `842` deals, and `5,998 / 781` fair-period counts across all tools.

---

## 3. Five Likely SQL Questions (with Repo References)

1. **Q: How did you join the tables without losing non-converted leads?**
   - **A:** `sql/09_clean_staging.sql` (`LEFT JOIN raw_closed_deals ON m.mql_id = d.mql_id`) keeps all `8,000` MQLs, labels `60` blank origins as `not_provided`, and nulls `1` negative `days_to_close` row.
2. **Q: Show a window function used for channel comparison.**
   - **A:** `sql/05_sql_showcase_advanced.sql` (`A1`) uses `SUM() OVER ()` to compare each channel's share of leads vs share of deals (`social`: `16.9%` of leads vs `8.9%` of deals = `-8.0` pts).
3. **Q: How did you check for duplicate or orphan keys on load?**
   - **A:** `sql/08_validate_load.sql` verifies `COUNT(DISTINCT mql_id) = 8,000` and `0` orphan closed deals via `LEFT JOIN ... WHERE m.mql_id IS NULL`.
4. **Q: How did you build the weekly WBR query?**
   - **A:** `sql/11_wbr_metrics.sql` groups fair-period leads by Monday intake week and applies `LAG(conversion_pct) OVER (ORDER BY contact_week)` + a `ROWS BETWEEN 3 PRECEDING AND CURRENT ROW` trailing 4-week average.
5. **Q: How did you prove the pre-Dec 2017 recording issue in SQL?**
   - **A:** `sql/05_sql_showcase_advanced.sql` (`A7`, recursive date spine + running total) and `sql/13_dive_deep.sql` show `0` deals won before `2017-12-05`.

---

## 4. Resume Bullets & Honest Limitation

- **Resume bullets:**
  - Audited `8,000` marketing leads and `842` seller deals in Python, MySQL 8 (`32` queries across analysis & ETL), and Excel, uncovering a pre-December 2017 deal-recording gap that understated baseline conversion (`10.5%` vs `13.0%` fair) and inflated `90+`-day cycle share (`17.8%` vs `13.2%`).
  - Built a Channel Action Matrix with Time-to-Result percentiles, a `Lead_Dropoff` view, and a `22`-check Excel workbook (`6` native PivotTables, `6` charts) plus an interactive HTML dashboard, showing Search generates `55%` of fair deals (`14.7%`) while Social lags (`6.3%`, `23`d median) and `14.4%` unattributed leads convert at `21.0%`.
  - Estimated via a gap-closure model that fixing Social/Email qualification (`25%–75%` gap toward Search) could yield `31.5 / 63.0 / 94.5` (estimate) extra seller deals (`+4.0%` to `+12.1%`) over a 5-month cohort, validated via a `30`-day signal / `60–90`-day holdout design.
- **Honest limitation:** Public Kaggle data has no ad spend, CAC, seller LTV, or middle-stage SDR logs, and no live pilot has been run yet; `R1`/`R3`/`R4` impact numbers are labelled estimates, and `paid_search` scaling explicitly requires cost data first.
