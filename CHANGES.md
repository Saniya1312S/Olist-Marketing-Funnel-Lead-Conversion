# Changes Log — Business Analyst Upgrade (`Olist-Marketing-Funnel-Lead-Conversion`)

## 1. GitHub About & Topics (Paste in Repo Settings)
- **About:** `Excel-led marketing funnel and lead drop-off analytics on 8,000 Olist seller leads (6 native PivotTables, Python, MySQL 8 syntax tested in SQLite, and an optional HTML demo).`
- **Topics:** `business-analytics`, `marketing-funnel`, `sql-pipeline`, `excel-dashboard`, `lead-conversion`

---

## 2. Corrections & Verification Table

| Item | File | Old Text / Value | New Text / Value | Why |
|---|---|---|---|---|
| **Retention wording check** | All `.md`, `.html`, `.py`, `.sql`, `.ipynb`, `.xlsx` | Checked all files | **Checked, no change (`0` occurrences of seller-retention misuse found)** | Data has leads & deals only, no seller retention |
| **R1 vs R4 identical numbers (`31.5 / 63.0 / 94.5`)** | `README.md`, `08_recommendation_impact_plan.md`, `Excel` `Impact_Calculator` | Showed `31.5 / 63.0 / 94.5` for both | **Checked, kept & explained coincidence**; R4 labelled **"speed only: deals closed sooner, not extra deals"** | `1,398 x 9.014% gap = 126.0`, matching `126` fair deals in `31–90`d; never add R4 to R1 |
| **Non-additive recommendations** | `README.md`, `08_recommendation_impact_plan.md` | No combined total | Added explicit `"estimates overlap and must not be added"` | Prevents double-counting across R1, R3, R4 |
| **Public wording & title** | `README.md`, `00`, `06`, `interview_kit.md`, HTML, Notebooks, Excel | Contained company-specific framing & LP labels | Renamed to `"From Clicks to Customers: Funnel Conversion and Lead Drop-off Analytics"` + `"Decision this supports: ..."` and removed company-specific labels | Public portfolio alignment |
| **Dec 2017 recording wording** | `README.md`, `olist_funnel_dashboard.html`, `docs/` | `"deal recording starts Dec 2017"` | `"the data suggests deal recording is incomplete before December 2017 (first deal 5 Dec 2017); to be confirmed with the data owner"` | Phase 0 accuracy standard |
| **Independent verification** | `python/verify_numbers.py` | Read `lead_master.csv` | Recomputes all `32` checks directly from `data/raw/*.csv`, naming source file on every `PASS`/`FAIL` | Independent source verification |
| **R1 formula (`social+email` vs Search)** | `README.md`, `08_recommendation_impact_plan.md`, `interview_kit.md` | Rounded `32 / 63 / 95` in `interview_kit.md` | **Checked & aligned:** `1,398` (`social+email` `5.72%`) vs Search `2,918` (`14.74%`), `9.01 pp` gap -> `31.5 / 63.0 / 94.5` across all docs; wrote `"cost data needed before any budget change"` | Exact `Jan-May 2018` pooled Search gap formula |
| **R3 attribution (`45.2 / 90.5 / 135.8`)** | `README.md`, `08`, `recommendations_impact_summary.csv` | `45.2 / 90.5 / 135.8` (`25%/50%/75%` of `181` fair deals) | **Checked, no change** (`0` hits of `10.0 to 30.0`) | Matches `861` `unknown+not_provided` fair leads (`181` deals) |
| **Channel rates vs `data/raw`** | `README.md`, `docs/interview_kit.md` | `social` `6.3%` fair (`66/1,051`) vs `5.6%` all (`75/1,350`) | **Checked, no change** (all rates match `data/raw/*.csv`; `7.14%` is not in `data/raw`) | Window labels confirmed (`Jan-May 2018` vs all-period) |
| **SQL execution & wording** | `README.md`, `sql/README.md`, `06_run_sql_pipeline_sqlite.py`, `01` | `"MySQL 8"`; `"reduced"` in `01` | Stated `"MySQL 8 syntax; logic tested locally in SQLite; not executed on a MySQL 8 server."`; `"reduced"` -> `"targeted to drop"` | Accurate execution scope & wording |
| **Audit polish & image/dashboard guides** | `docs/interview_kit.md`, `README.md`, `sql/README.md` | Rounded `32/63/95` on L31 & L61 of `interview_kit.md`; bare image tags | Aligned `interview_kit.md` to `31.5 / 63.0 / 94.5`; added alt text, `4` captions, Dashboard/Excel/HTML/planned-Power BI guides, and Mermaid reading notes | Audit alignment & visual documentation |

---

## 3. What Was Added / Changed
- **SQL ETL & Monitoring Pipeline (`sql/`):** Added [`sql/README.md`](sql/README.md) with Mermaid ETL flow + `06_setup.sql` through `15_data_health.sql` + `99_run_all.sql` (MySQL 8 syntax), plus [`python/06_run_sql_pipeline_sqlite.py`](python/06_run_sql_pipeline_sqlite.py) running equivalent checks locally in SQLite directly from `data/raw/*.csv` and saving `load_reconciliation.csv` (`4/4 PASS`), `pipeline_wbr_weekly.csv`, `pipeline_exceptions.csv`, `pipeline_data_health.csv`, `lead_dropoff_by_channel.csv`, and `lost_leads_aging.csv`.
- **Excel (`excel/Olist_Funnel_Dashboard.xlsx` via Excel COM):** Preserved all `9` original sheets, `6` native PivotTables, and `6` charts while updating the Dashboard title and adding `Action_Matrix`, `Impact_Calculator`, `WBR_View`, `Exceptions`, `Pilot_Scorecard`, and `Lead_Dropoff`, plus `4` new `Checks` (`22/22 OK`, `ALL CHECKS PASS`).
- **BA Docs (`docs/`):** Added `dive_deep_log.md`, `pilot_data_plan.md`, `11_metric_catalogue_and_roadmap.md`; updated `interview_kit.md` with 2-minute script, 3 STAR stories, 5 SQL Q&As, honest limitation, real-world analogy, and Tableau/QuickSight transferability note.

---

## 4. Five Hand-Checkable Numbers

| Number | Source File | One-Line Reproduction | Value |
|---|---|---|---:|
| Total MQLs | `data/raw/olist_marketing_qualified_leads_dataset.csv` | `python -c "import pandas as pd; print(len(pd.read_csv('data/raw/olist_marketing_qualified_leads_dataset.csv')))"` | `8,000` |
| Closed deals | `data/raw/olist_closed_deals_dataset.csv` | `python -c "import pandas as pd; print(len(pd.read_csv('data/raw/olist_closed_deals_dataset.csv')))"` | `842` |
| Fair-period MQLs (`Jan-May 2018`) | `data/raw/olist_marketing_qualified_leads_dataset.csv` | `python -c "import pandas as pd; d=pd.read_csv('data/raw/olist_marketing_qualified_leads_dataset.csv'); print((d.first_contact_date>='2018-01-01').sum())"` | `5,998` |
| First recorded deal date | `data/raw/olist_closed_deals_dataset.csv` | `python -c "import pandas as pd; print(pd.read_csv('data/raw/olist_closed_deals_dataset.csv')['won_date'].min())"` | `2017-12-05` |
| Fair `social` MQLs | `data/raw/olist_marketing_qualified_leads_dataset.csv` | `python -c "import pandas as pd; d=pd.read_csv('data/raw/olist_marketing_qualified_leads_dataset.csv'); print(((d.first_contact_date>='2018-01-01')&(d.origin=='social')).sum())"` | `1,051` |

---

## 5. What Could Not Be Fixed Autonomously
- **Power BI removal:** Removed `powerbi/` (`git rm -r powerbi`) in the Clarity pass so the repo is purely Excel-led (`6` PivotTables, `6` charts, `Start_Here` + group tab colours).
- **Word/PDF Report (`documents/Olist_Funnel_Project_Report.*`):** Untouched from v1 (covers findings 1–8 and removed statistical tests); needs manual re-export to match the new title and Excel-led framing.

---

## 6. What Saniya Must Do Manually
1. **Verify extended Excel workbook visually:** Open `excel/Olist_Funnel_Dashboard.xlsx`, confirm `22/22` `Checks` show `OK` (`ALL CHECKS PASS`), and optionally refresh `excel/dashboard_screenshot.png` to include `Start_Here` and the `6` added decision sheets.
2. **Confirm pre-Dec 2017 & May 2018 data questions** with data owner, and link ad-spend / CAC data before scaling `paid_search`.
3. **Re-export `documents/Olist_Funnel_Project_Report.*`** with the updated title and without removed statistical tests.

---

## 7. Clarity & Interview-Readiness Upgrade
- Rewrote `README.md` (`134` lines) with a `149`-word 60-Second Project Pitch, 5-level Problem-to-Result Tree, `Why These Tools`, plain-English Findings, 3 Recommendation cards + Timeline, Glossary, and 4-group Excel sheet map.
- Made the repo purely Excel-led: removed `powerbi/` (`git rm -r powerbi`), removed Power BI mentions across docs/HTML/README, kept `dashboard/olist_funnel_dashboard.html` as an optional demo in the repo map, and defined `"Source not recorded"`.
- Removed unneeded statistical tests from Python (`03_statistical_tests.py`), Notebook 2, and docs; kept **a likely range (the 95% Wilson range)** with a 1-page Method Card in `docs/statistical_appendix.md`.
- Added `Start_Here` sheet (with `Dashboard` first) and 4-group tab colours to `excel/Olist_Funnel_Dashboard.xlsx` via Excel COM (`16` sheets, `6` native PivotTables, `6` charts, `0` formula errors, `22/22 OK`).

## 8. Final Polish
- Removed leftover `powerbi/POWERBI_BUILD_GUIDE.md` from `main` (`git rm -r powerbi`).
- Rewrote `README.md` (`150` visible lines) with `<details>` collapsible reference blocks, moved `excel/dashboard_screenshot.png` as the hero image right after `At a Glance`, bolded one main number per finding, and removed backticks from plain numbers/abbreviations.
- Upgraded `docs/statistical_appendix.md` naming (`a likely range (the 95% Wilson range)`) and `docs/interview_kit.md` to the full 12-section kit.

## Manual: re-export
- `excel/dashboard_screenshot.png`: Captures the original `Dashboard` sheet before `Start_Here` and the `6` added decision sheets (`Action_Matrix`–`Lead_Dropoff`). Refresh if you want all tabs reflected.
- `documents/Olist_Funnel_Project_Report.*` (DOCX/PDF): Re-export with the updated title `"From Clicks to Customers: Funnel Conversion and Lead Drop-off Analytics"` and without removed statistical tests.
