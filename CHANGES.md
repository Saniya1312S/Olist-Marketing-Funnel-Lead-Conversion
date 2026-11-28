# Documentation and Accuracy Changes

This document records the documentation fixes and data verifications made in the `readme-fixes` branch.

## 1. What was changed

### README.md
- **December 2017 Wording:** Reworded the December 2017 statements in Section 2 (Dataset) and Section 4 (Key Findings) from stating as fact that recording began in Dec 2017 to:
  > *"the data suggests deal recording is incomplete before December 2017 (first deal 5 Dec 2017); to be confirmed with the data owner"*.
- **Excel Dashboard Exact Counts:** Verified `excel/Olist_Funnel_Dashboard.xlsx` with `openpyxl` and updated the description in Section 5 to reflect the exact counts: **6 PivotTables, 6 charts, 8 KPI cards as formulas (496 formula cells across the workbook)**, an Insights sheet (11 findings) and a Checks sheet (18 tests, all pass).
- **SQL Environment Clarification:** In Section 6, clarified that `sql/` scripts are written for MySQL 8, while Notebook 1 (`python/Olist_Funnel_Analysis_Colab.ipynb`) runs equivalent queries in SQLite inside Colab.
- **Power BI Status:** Retained `"Power BI: not built yet"` and the link to `powerbi/POWERBI_BUILD_GUIDE.md` exactly as specified.

### Documentation & Dashboard Files
- **docs/02_BRD_lite_and_user_stories.md:** Updated constraints line to note that data suggests deal recording is incomplete before December 2017 (first deal 5 Dec 2017); to be confirmed with data owner.
- **docs/04_risk_register_and_stakeholder_matrix.md:** Updated risk R1 description to reflect that the data suggests deal recording is incomplete before December 2017 (first deal 5 Dec 2017); to be confirmed with data owner.
- **docs/06_interview_prep_and_resume.md:** Updated 30-second summary, findings summary, and Q1 model answer regarding the December 2017 data observation.
- **dashboard/olist_funnel_dashboard.html:** Updated the user-facing period warning banner text to state that the data suggests deal recording is incomplete before December 2017 (first deal 5 Dec 2017); to be confirmed with data owner.

### File Existence Checks
All paths referenced in the README were checked and confirmed to exist:
- `excel/Olist_Funnel_Dashboard.xlsx` (present)
- `dashboard/olist_funnel_dashboard.html` (present)
- `docs/01_business_context_and_domain.md` through `docs/07_case_study_one_pager.md` (all 7 present)
- `documents/` (`Olist_Funnel_Project_Report.pdf` and `Olist_Funnel_Project_Report.docx` both present)
- `documents/images/*.png` (all present, including `dashboard_header.png`, `chart5_volume_vs_value.png`, `dashboard_interactive_preview.png`, etc.)

---

## 2. Verification Against data/raw

All portfolio numbers were cross-checked against `data/raw/olist_marketing_qualified_leads_dataset.csv` and `data/raw/olist_closed_deals_dataset.csv`:
- **Total Leads:** 8,000 rows (exact match)
- **Total Deals Won:** 842 rows (exact match)
- **Overall Conversion Rate:** 10.525% (10.5% in documentation - exact match)
- **Jan-May 2018 Leads & Deals:** 5,998 leads, 781 deals -> 13.021% (13.0% in documentation - exact match)
- **Median Days to Close:** 14.0 days across all closed deals; 12.5 days for Jan-May 2018 (exact match; 1 deal with won_date before contact excluded from non-negative view)
- **First Deal Won Date:** 5 Dec 2017 (`2017-12-05 02:00:00`) (exact match)
- **SQL Queries Count:** 21 queries (12 in `sql/04_analysis_queries.sql` + 9 in `sql/05_sql_showcase_advanced.sql`) (exact match)

**Result:** Zero data mismatches found between documentation and raw data.

---

## 3. What could not be fixed autonomously

- The historical origin and recording process at Olist before 5 Dec 2017 cannot be resolved from the dataset alone without stakeholder confirmation.

---

## 4. What Tara must do manually

1. **Confirm Pre-Dec 2017 Data Logging:** When presenting or discussing the project with data owners or evaluators, maintain the nuance that early deal under-reporting is a strong data inference (first deal recorded 5 Dec 2017) to be verified with the data engineering / sales operations team.
2. **Power BI Build (Optional):** If you choose to build out the Power BI dashboard in the future, follow the DAX measures and page layout documented in `powerbi/POWERBI_BUILD_GUIDE.md` and export page screenshots to `documents/images/`.
