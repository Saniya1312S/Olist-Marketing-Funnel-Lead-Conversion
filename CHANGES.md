# Changes Log — Business Analyst Upgrade (`Olist-Marketing-Funnel-Lead-Conversion`)

## 1. What Was Changed

### Phase 0 Accuracy Fixes
- **December 2017 recording wording:** Updated `README.md`, `dashboard/olist_funnel_dashboard.html`, `docs/04_risk_register_and_stakeholder_matrix.md`, `docs/06_interview_prep_and_resume.md`, and new `docs/` files to state: *"the data suggests deal recording is incomplete before December 2017 (first deal 5 Dec 2017); to be confirmed with the data owner"*.
- **SQL dialect clarity:** Clarified in `README.md` that `sql/` scripts run in MySQL 8 while Notebook 1 runs equivalent queries in SQLite in Colab.
- **Excel & Power BI honesty:** Preserved the 6 native PivotTables and 6 charts in `excel/Olist_Funnel_Dashboard.xlsx` (now 12 sheets total after adding `Action_Matrix`, `Impact_Calculator`, and `WBR_View`) and kept `"Power BI: not built yet"`.
- **v1 Report scope:** Kept explicit note that `documents/Olist_Funnel_Project_Report.*` covers v1 findings 1–8 while fair-period days-to-close and May 2018 analysis live in README, Notebook 2, and `docs/`.

### Business Analyst Upgrade (Sections 4, 5, 7B)
- **`README.md`:** Restructured with Table of Contents, 5-line Executive Summary, Mermaid Business Problem Tree, Top 6 findings in `Insight / So what / Action / Confidence` format, Impact & Timeline table, honest limitations, and verified links. Moved chi-square, Cramér's V, Wilson CIs, Mann-Whitney U, and Kruskal-Wallis tables to [`docs/statistical_appendix.md`](docs/statistical_appendix.md).
- **`python/04_build_olist_impact_data.py`:** Generated `data/query_results/channel_action_time_to_result.csv` (Signature Feature: Channel Action Matrix + Time-to-Result percentiles), `recommendations_impact_summary.csv` (25% / 50% / 75% gap-closure estimates on `Jan-May 2018`), and `wbr_metrics_baseline.csv`.
- **`python/05_extend_olist_excel.py` & `excel/Olist_Funnel_Dashboard.xlsx`:** Extended the existing workbook via Excel COM (preserving all 6 PivotTables and 6 charts) to add `Action_Matrix`, `Impact_Calculator` (Low/Base/High dropdown), `WBR_View`, and 4 new automated tests on `Checks` (now 22 tests total).
- **`python/verify_numbers.py`:** Added automated verification script recomputing 32 headline numbers from `data/cleaned/lead_master.csv` (`32/32 PASS`).
- **`docs/`:** Added `00_executive_narrative.md`, `08_recommendation_impact_plan.md`, `09_metrics_and_wbr_view.md`, `10_assumptions_and_decision_log.md`, `statistical_appendix.md`, and `interview_kit.md`; updated `01`–`07` for consistency.
- **`powerbi/POWERBI_BUILD_GUIDE.md`:** Expanded with full 4-table Data Model, DAX measures, and 4-page specs (including Recommendations & Impact and WBR View) while keeping `"not built yet"`.

---

## 2. Number Mismatches / Verification Notes
- All 32 headline metrics in `README.md` pass verification against `data/cleaned/lead_master.csv` (`32/32 PASS`).
- **Impact rounding note:** The earlier README rounded `social + email` targets to `8% / 10% / 12%` (`32 / 60 / 88` extra deals). Exact `25% / 50% / 75%` gap closure from `5.72%` toward Search (`14.74%`) produces `7.98% / 10.23% / 12.48%` (`31.5 / 63.0 / 94.5` deals, rounded `32 / 63 / 95`). Both are documented transparently in `08_recommendation_impact_plan.md` and `README.md`.

---

## 3. What Could Not Be Fixed Autonomously
- **Power BI `.pbix`:** No `.pbix` exists (`Power BI: not built yet`), and Power BI Desktop cannot be launched headlessly.
- **Word/PDF Report (`documents/Olist_Funnel_Project_Report.*`):** Left untouched from v1 (covers findings 1–8); all new narrative, impact, WBR, and interview materials sit in `docs/` and `README.md`.

---

## 4. What Saniya Must Do Manually
1. **Verify extended Excel workbook visually:** Open `excel/Olist_Funnel_Dashboard.xlsx` after `05_extend_olist_excel.py` runs, check that all 22 `Checks` show `OK` (`ALL CHECKS PASS`), and optionally capture updated screenshots (`excel/dashboard_screenshot.png`).
2. **Confirm pre-Dec 2017 & May 2018 data questions:** If presenting as a real case study, note openly that pre-Dec 2017 deal recording and the May 2018 dip require confirmation from the data owner, and paid-search scaling requires ad-spend / CAC data.
3. **(Optional) Build Power BI Desktop file:** Follow [`powerbi/POWERBI_BUILD_GUIDE.md`](powerbi/POWERBI_BUILD_GUIDE.md) if you want a live `.pbix` and screenshots in `documents/images/`, then update README Section 7.
