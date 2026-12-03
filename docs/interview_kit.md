# Interview Kit — From Clicks to Customers (Olist Funnel Conversion)

> **Truth note:** Public Olist Marketing Funnel Kaggle dataset (`8,000` MQLs, `842` closed deals). No ad spend or CAC exists in the data. Every impact figure is an **estimate / projection**, not a real company result.

---

## 1. 30-Second and 60-Second Spoken Pitches

- **30-second pitch:** "Only 10.5% of 8,000 marketplace leads sign up as sellers, but pre-December 2017 deals were not recorded, hiding the true 13.0% conversion rate in Jan–May 2018. Using Excel with 6 PivotTables, Python, and SQL, I showed Search drives 55.1% of fair-period wins at 14.74% while Social and Email convert at 5.72% and take nearly twice as long. Fixing Social and Email qualification and 24-hour follow-up could add an estimated 63.0 extra deals at 50% gap closure, tested in a 30/90-day split test."
- **60-second pitch:** "Only one in ten marketplace leads signs up as a seller, and naive totals hide a major reporting trap. I audited 8,000 public Kaggle seller leads and their closed deals using Excel, Python, and structured queries. Two findings drive the plan. First, deal recording starts in December 2017, so earlier months look broken while the fair five-month window converts at 13.0%. Second, search generates over half of all wins, whereas social and email bring high lead volume at low conversion and take nearly twice as long to close. I recommend fixing social and email lead qualification and follow-up speed, capturing missing lead sources on intake forms, and enforcing a thirty-day follow-up routine. Closing half the social and email gap yields an estimated 63.0 extra deals, testable in a thirty-day split test with full confirmation in ninety days."

---

## 2. Two-Minute Story (No Notes)

1. **Problem:** Olist acquires online sellers from landing-page Marketing Qualified Leads (`8,000` MQLs, `842` won deals = `10.5%`). With limited marketing budget and rep capacity, teams must distinguish channels that produce sellers from channels that only generate raw leads.
2. **Data Trap Caught:** No closed deal appears before `5 December 2017`, so `Jun–Dec 2017` shows `3.0%` conversion and a `216`-day median close. Isolating the fair `Jan–May 2018` window (`5,998` leads, `781` deals) reveals the true `13.0%` baseline and `12.5`-day median close.
3. **Key Findings:** Search (`organic_search` `14.7%` + `paid_search` `14.8%`) delivers `48.6%` of fair leads and `55.1%` of wins (`430` deals). Social (`6.3%`, `23.0`-day median) and Email (`4.0%`) bring `23.3%` of fair leads (`1,398`) for only `10.2%` of wins (`80`) and `24.5%` of all lost leads (`1,753`). Meanwhile, `14.4%` of fair leads (`861`) have source not recorded (`unknown` / `not_provided`), hiding `23.2%` of wins (`181` deals). Finally, `70.6%` of deals close within `30` days, while `wolf`-profile buyers take `36.0` median days.
4. **Recommendation & Pilot:** R1 fixes Social/Email qualification and 24-hour SDR response (`+63.0` Base deals est., `30d` signal / `60–90d` confirm); R3 enforces mandatory UTM source capture (`90.5` hidden deals attributed at `50%`, `14d` / `30d`); R4 adds a Day-30 cadence and `wolf` track (`63.0` deals closed `<=30d` sooner, speed only).

---

## 3. Ten-Minute Walkthrough Outline (9 Headings)

1. **Business Context & Funnel Limits** — Two stages only (`MQL` -> `Won`), zero CAC/ad-spend data, `95%` zero declared revenue.
2. **The Pre-December 2017 Logging Trap** — Why `10.5%` understates `13.0%` and inflates `90+` day tails (`17.8%` vs `13.2%`).
3. **Tool Choice (Excel Main + Python + SQL)** — Why `8,000` rows belong in Excel with 6 native PivotTables, backed by SQL/Python audit.
4. **Channel Performance: Search vs Social & Email** — `14.74%` vs `5.72%` (`9.01`-pt gap) and `23.0`-day social lag.
5. **Source-Not-Recorded Attribution Gap** — `861` fair leads (`14.4%`) producing `181` wins (`23.2%`).
6. **Sales Cycle & Lead Profiles (`wolf` vs `cat`/`eagle`)** — `70.6%` `<=30d` vs `36.0`-day `wolf` median.
7. **Prioritised Recommendations (R1, R3, R4 & R2/R5)** — Non-additive rule (`R1` and `R4` both `63.0` by coincidence).
8. **Excel Workbook Walkthrough** — `Start_Here`, `Dashboard`, `PivotTables` (`6` PivotTables), `Impact_Calculator`, `WBR_View`, `Checks` (`22/22` OK).
9. **Split-Test Governance & Next Steps** — `30/60/90`-day windows, data-owner check on May 2018 (`10.0%` vs `13.4%`), and CAC join.

---

## 4. Concepts in Plain Words (One-Page Quick Reference)

- **Fair period (`Jan–May 2018`):** Months where both MQLs and closed deals are properly logged (`13.0%` conversion vs `3.0%` in `2017`).
- **Source not recorded:** Leads missing a marketing tag (`unknown` `813` + `not_provided` `48` in fair period = `14.4%` of leads, `23.2%` of wins).
- **Right-censoring:** Recent leads (e.g., May 2018) that haven't had a full `90` days to close by the dataset cutoff (`10.0%` vs `13.4%` expected).
- **A likely range (the 95% Wilson range):** Confidence band showing why tiny channels (`display` `75` leads: `2.9%–14.7%`) should not drive big budget moves alone.
- **Speed vs volume impact:** `R1` estimates *extra* deals from higher conversion (`+63.0`), whereas `R4` moves existing `31–90` day deals into `<=30` days (`63.0` faster closes, zero extra deals).

---

## 5. Recommendation Summary Table

| ID | Recommendation & Owner | Low / Base / High Estimate | First Signal / Confirm |
|---|---|---|---|
| **R1** | Fix social & email quality + 24h SDR response (Marketing + Sales) | `+31.5 / +63.0 / +94.5` extra deals (`25/50/75%` of `9.01`-pt gap) | `30d` (`70.6% <=30d`) / `60–90d` |
| **R3** | Mandatory UTM source capture on forms (Sales/BI Ops) | `45.2 / 90.5 / 135.8` hidden wins attributed (`25/50/75%` of `181`) | `14d` / `30d` (`<5%` target) |
| **R4** | Day-30 follow-up & `wolf` track (Sales Manager) | `31.5 / 63.0 / 94.5` deals closed `<=30d` sooner *(speed only)* | `30d` / `60–90d` (`>=78.7% <=30d`) |
| **R2 / R5** | Protect Search & join CAC; 30d cohort WBR + May 2018 check | Enablers (no unverified spend move) | Immediate / weekly WBR |

---

## 6. Tool & Method Questions (Excel vs Python vs SQL)

- **Why Excel as the main BI tool?** With `8,000` MQLs (`<1%` of Excel's `1,048,576`-row limit) and spreadsheet-first sales/marketing managers, Excel with `6` native PivotTables and `6` charts is directly actionable without extra BI licenses.
- **Why keep `excel/Olist_Funnel_Dashboard.xlsx` edited via COM only?** Saving with `openpyxl` strips Excel's native PivotTable caches and charts; Excel COM preserves all `6` PivotTables, `6` charts, and recalculates `22/22` `Checks`.
- **What is `dashboard/olist_funnel_dashboard.html`?** An optional interactive HTML demo for browser viewing, kept clearly separate from the main Excel deliverable.

---

## 7. Code & File Walkthrough

- `python/03_statistical_tests.py` — Fair-period audit (`Jan–May 2018`) and 95% Wilson ranges for small channels.
- `python/04_build_olist_impact_data.py` — Computes R1, R3, R4 Low/Base/High estimates and WBR baseline metrics.
- `python/05_extend_olist_excel.py` & `excel/Olist_Funnel_Dashboard.xlsx` — `16` sheets (`Start_Here`, `Dashboard`, `PivotTables`, `Impact_Calculator`, `WBR_View`, `Exceptions`, `Pilot_Scorecard`, `Checks` `22/22` OK).
- `python/06_run_sql_pipeline_sqlite.py` & `sql/01`–`15` — Runs 21 SQL queries locally in SQLite.
- `python/verify_numbers.py` — Executes `32/32` automated data verification checks.

---

## 8. Dashboard & Image Walkthrough

- [`excel/dashboard_screenshot.png`](../excel/dashboard_screenshot.png) — Full-page `Dashboard` tab (`8` KPI cards, `6` charts, origin/landing-page tables, `ALL CHECKS PASS` footer; *note: captured before `Start_Here` and the `6` added decision tabs*).
- [`documents/images/dashboard_header.png`](../documents/images/dashboard_header.png) — Top KPI banner (`8,000` MQLs, `842` deals, `10.5%` all-month vs `13.0%` fair, `14.0` median days) and monthly cohort trend.
- [`documents/images/chart5_volume_vs_value.png`](../documents/images/chart5_volume_vs_value.png) — Lead share vs seller sign-up share (`Search`: `48.5%` leads -> `55.3%` wins; `Social + Email`: `23.0%` -> `10.7%`).

---

## 9. Ten Likely Interview Q&As (5 Technical + 5 Business)

**Technical**
1. *Why did you exclude `1` row from cycle-timing calculations?* One deal had `days_to_close < 0` (closed timestamp earlier than MQL date); keeping it in `842` total conversions preserves deal count while excluding it from timing medians prevents distortion.
2. *Why do R1 and R4 both show `31.5 / 63.0 / 94.5`?* Pure arithmetic coincidence: `1,398` Social/Email leads x `9.014%` Search gap = `126.0`, and `126` fair deals closed in `31–90` days (`x 25/50/75%`). They must not be added.
3. *Why use a left join on `mql_id` instead of an inner join?* An inner join drops the `7,158` lost leads (`89.5%`), making channel conversion rates impossible to compute.
4. *How did you handle blank `origin` values?* Labelled the `60` blank `origin` rows `not_provided` rather than dropping them, and grouped them with `unknown` (`813` fair) under "source not recorded".
5. *Why use fixed `30`-day cohort conversion for `WBR_View`?* Fixed `30`-day cohorts prevent recent months (like May 2018) from looking artificially weak just because open leads haven't closed yet.

**Business**
6. *Why not immediately cut Social and Email ad spend?* Ad spend and CAC do not exist in this dataset; Social/Email might be cheap per lead, so qualification & 24h SDR follow-up (`R1`) come before budget cuts.
7. *Why is `unknown` converting at `20.7%` (`27.1%` for `not_provided`)?* Unattributed leads often include direct/referral or untagged partner links; fixing UTM capture (`R3`) stops miscrediting performance.
8. *What happens if you force `wolf` leads into a 14-day close rule?* Since `wolf` deals take `36.0` median days (vs `10.0` `eagle`, `13.0` `cat`), premature closure loses high-effort consultative sellers.
9. *Why did May 2018 drop to `10.0%` vs `13.4%` expected?* Right-censoring explains part (`8.4%` at Day 90), but the rest requires a data-owner audit (`R5`) for logging cutoff or lead quality shift.
10. *What single table would unlock ROI decisions next?* Joining campaign ad spend and rep hours by `origin` + `landing_page_id` so Cost per Seller Won replaces raw lead volume.

---

## 10. Three STAR Stories

1. **Uncovering the Pre-December 2017 Data Trap:** *Situation:* Headline funnel conversion (`10.5%`) and slow `2017` months made conversion look worse and `90+`-day tails huge (`17.8%`). *Task:* Establish a fair baseline before recommending channel changes. *Action:* Audited min/max `won_date` in Python (`03_statistical_tests.py`) and SQL, finding zero wins before `5 Dec 2017`. *Result:* Isolated `Jan–May 2018` (`13.0%`, `12.5`-day median) as the fair benchmark and built fixed `30`-day cohort tracking (`WBR_View`).
2. **Separating Lead Volume from Seller Conversion (`R1` vs `R3`):** *Situation:* Social and Email accounted for `23.3%` of fair leads (`1,398`), while `14.4%` of leads had missing source tags. *Task:* Show Sales and Marketing where effort was leaking. *Action:* Built `Action_Matrix`, `Lead_Dropoff`, and `6` PivotTables in Excel via COM (`05_extend_olist_excel.py`). *Result (estimate):* Sized `R1` (`+63.0` extra deals at `50%` gap) and `R3` (`90.5` hidden deals attributed), with clear warnings against double-counting.
3. **Protecting Native Excel PivotTables While Automating Audits:** *Situation:* Modifying `.xlsx` files with `openpyxl` destroys native PivotTable caches and charts. *Task:* Add `Start_Here`, `Impact_Calculator`, `WBR_View`, and `Checks` without breaking existing visuals. *Action:* Built COM automation (`05_extend_olist_excel.py`) and paired it with `python/verify_numbers.py`. *Result:* `16` sheets, `6` intact PivotTables, `6` charts, `22/22` Excel checks OK, and `32/32` Python checks PASS.

---

## 11. Numbers to Memorise (8 Numbers)

1. **`8,000`** MQLs and **`842`** closed deals (`10.5%` headline)
2. **`13.0%`** fair-period (`Jan–May 2018`) conversion (`781 / 5,998`)
3. **`14.74%`** Search conversion (`48.6%` of leads, `55.1%` of wins)
4. **`5.72%`** combined Social + Email conversion (`1,398` leads -> `80` wins)
5. **`14.4%`** of fair leads (`861`) source not recorded -> **`23.2%`** of wins (`181`)
6. **`70.6%`** of fair deals close within `30` days (`12.5`-day median)
7. **`+63.0`** estimated Base extra deals (`R1`, `50%` gap closure)
8. **`60–90` days** confirmation window (`30` days first signal)

---

## 12. Honest Weak Spots & BI Transfer Line

- **Honest weak spots:** No ad spend, CAC, or seller LTV (`95%` zero `declared_monthly_revenue`); only `2` funnel stages (`MQL` and `Won`); pre-Dec 2017 and May 2018 drops need data-owner confirmation.
- **Tableau / QuickSight transfer line:** "All clean funnel metrics (`fair_period_flag`, `source_recorded_flag`, `days_to_close` buckets) already live in `Master_Data` and `data/query_results/`, so rebuilding the `6` Excel charts in Tableau or QuickSight takes connecting the same fields with a fixed `30`-day cohort filter."
