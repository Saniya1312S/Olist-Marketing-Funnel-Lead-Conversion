# Olist Marketing Funnel & Lead Conversion Analysis

**Channel conversion efficiency, Time-to-Result planning, and data-coverage audit across 8,000 Brazilian marketplace seller leads.**

> Learning project built on a public Kaggle dataset. It is not work done for Olist.

![Dashboard](documents/images/dashboard_header.png)

**Tools:** MySQL 8 (SQLite in Colab Notebook 1) | Python (pandas, NumPy, Matplotlib; SciPy in `03_statistical_tests.py`) | Excel (6 native PivotTables, live formulas, 6 charts) | HTML/JavaScript dashboard | Jupyter/Colab

## Table of Contents
1. [Executive Summary](#1-executive-summary)
2. [Business Problem, Stakeholders & Problem Tree](#2-business-problem-stakeholders--problem-tree)
3. [Dataset & Data Quality Scorecard](#3-dataset--data-quality-scorecard)
4. [Approach in 5 Steps](#4-approach-in-5-steps)
5. [Key Findings (Insight, So What, Action)](#5-key-findings-insight-so-what-action)
6. [Recommendations, Estimated Impact & Timeline](#6-recommendations-estimated-impact--timeline)
7. [Dashboards (Excel, HTML & Power BI Status)](#7-dashboards-excel-html--power-bi-status)
8. [How to Read the Repo & Project Structure](#8-how-to-read-the-repo--project-structure)
9. [Limitations](#9-limitations)
10. [How to Reproduce](#10-how-to-reproduce)
11. [Documentation Links](#11-documentation-links)

---

## 1. Executive Summary

- **Problem:** Only `10.5%` of Olist's `8,000` leads (`842` deals) become sellers, while pre-December 2017 recording gaps distort naive conversion and sales-cycle averages.
- **Biggest finding:** In the fair `Jan-May 2018` period (`13.0%` conversion, `12.5`-day median close), Search produces `55.1%` of deals (`14.7%` conversion), whereas `social` (`6.3%`, `23.0`-day median) and `email` (`4.0%`) bring volume without sellers and `14.4%` unattributed leads (`unknown`/`not_provided`) convert at `21.0%`.
- **Top recommendation:** Audit `social` and `email` qualification/follow-up before adding budget (`R1`), make lead-source tracking mandatory (`R3`), and protect Search while checking paid-search CAC (`R2`).
- **Estimated impact:** I estimated that closing `25% / 50% / 75%` of the `social + email` gap toward Search (`14.7%`) in `Jan-May 2018` (`8.0% / 10.2% / 12.5%`) would yield `32 / 63 / 95` incremental seller deals (`+4.0% / +8.1% / +12.1%` over `781` fair deals; matching `32 / 60 / 88` at rounded `8/10/12%`) (**estimate based on stated assumptions**, cost data needed for ROI).
- **How long until we know:** Because `70.6%` of fair-period deals close within `30` days (`social` median `23`d, `P75` `64.5`d), first signal arrives at `~30` days and confirmation takes `60–90` days.

---

## 2. Business Problem, Stakeholders & Problem Tree

Olist acquires small online sellers from landing-page Marketing Qualified Leads (MQLs). With constrained marketing spend and sales bandwidth, teams need to separate channels that convert from channels that only generate raw lead count, and know when follow-up changes will show up in closed deals.

```mermaid
flowchart TD
    P["Problem: Only 10.5% of 8,000 leads convert (13.0% in Jan-May 2018); tracking & cycle biases hide true drivers"] --> C1["Cause 1: Social & email bring 23.3% of fair leads but convert weakly"]
    P --> C2["Cause 2: 14.4% of fair leads lack source attribution (21.0% conversion)"]
    P --> C3["Cause 3: Incomplete pre-Dec 2017 logging distorts trends & 90+d tail"]
    C1 --> E1["Evidence: Social 6.3% (23d median) & email 4.0% vs Search 14.7% (13d median)"]
    C2 --> E2["Evidence: 861 unknown/blank fair leads yield 181 deals (23.2% of wins)"]
    C3 --> E3["Evidence: Jun-Dec 2017 shows 3.0% (216d median) vs fair 13.0% (12.5d median)"]
    E1 --> A1["Action R1/R2: Audit social/email quality first; protect Search & check paid CAC"]
    E2 --> A2["Action R3: Enforce mandatory UTM/source capture on lead forms"]
    E3 --> A3["Action R4/R5: Use Jan-May 2018 & 30-day cohorts; Day-30 follow-up cadence"]
```

| Stakeholder | Decision Needed | Primary Artifact |
|---|---|---|
| **Marketing Manager** | Which channels to scale vs audit before increasing budget | `Action_Matrix` & `Impact_Calculator` in Excel, HTML Dashboard |
| **Sales Manager** | When to follow up and how to handle slow `wolf` deals | Days-to-close percentiles (`sql/05` A4, A9), `R4` cadence |
| **Sales / BI Operations** | How to eliminate `14.4%` unattributed leads and missing stage logs | `R3`, `R6`, `R7`, `03_process_as_is_to_be.md` |
| **Leadership** | Reliable funnel trend and pilot governance | `00_executive_narrative.md`, `WBR_View` (`09_metrics_and_wbr_view.md`) |

---

## 3. Dataset & Data Quality Scorecard

- **Source:** [Olist Marketing Funnel, Kaggle](https://www.kaggle.com/datasets/olistbr/marketing-funnel-olist) (`data/raw/`): `8,000` MQLs (`Jun 2017–May 2018`) and `842` closed deals (`Dec 2017–Nov 2018`), joined one-to-one on `mql_id` into `data/cleaned/lead_master.csv`. Full column definitions: [`data/data_dictionary.csv`](data/data_dictionary.csv) and [`docs/data_dictionary.md`](docs/data_dictionary.md).

| Quality Check | Result | Action Taken |
|---|---|---|
| Blank `origin` values | `60` leads (`0.8%`) | Kept all rows; labelled `not_provided` (separate from `unknown`) |
| Pre-Dec 2017 deal coverage | First deal `5 Dec 2017` | The data suggests deal recording is incomplete before December 2017 (first deal 5 Dec 2017); to be confirmed with the data owner. Reported `Jan-May 2018` as fair benchmark |
| Negative days-to-close | `1` deal won before first contact | Excluded from days-to-close (`841` valid) while kept in deal counts (`842`) |
| Missing deal attributes | `21%` missing behaviour profile; `~92%` questionnaire blanks; `95%` revenue = `0` | Excluded revenue from ROI; kept all rows without imputation |
| Cost & middle-stage logs | No ad spend, CAC, SDR call counts, or loss reasons | Explicitly flagged `"cost data needed"` in impact cards |

---

## 4. Approach in 5 Steps

1. **Audit & join without row deletion:** Built `lead_master.csv` (`8,000` rows) in Python and SQL (`01`–`03`), preserving `not_provided` and isolating `1` negative-day row.
2. **Isolate the fair benchmark (`Jan-May 2018`):** Separated the `5,998` leads (`781` deals, `13.0%`) from `Jun-Dec 2017` (`2,002` leads, `61` deals, `3.0%`).
3. **Run 21 SQL queries (MySQL 8):** Covered conversion, volume-vs-value gap (`A1`), rank stability (`A2`), action matrix (`A3`), cycle percentiles (`A4`), cohort close curves (`A5`), and behaviour profiles (`A9`). *(Notebook 1 runs equivalent SQLite queries in Colab; `sql/` scripts are tested on MySQL 8.)*
4. **Check statistical confidence & counterfactuals:** Tested channel gaps and May 2018 mix in [`python/03_statistical_tests.py`](python/03_statistical_tests.py) (full test tables moved to [`docs/statistical_appendix.md`](docs/statistical_appendix.md)).
5. **Build decision tools:** Extended `excel/Olist_Funnel_Dashboard.xlsx` with `Action_Matrix` (Time-to-Result), `Impact_Calculator`, and `WBR_View` alongside the HTML filter dashboard and BA documents.

---

## 5. Key Findings (Insight, So What, Action)

1. **Pre-December 2017 recording trap ("Dive Deep"):** Headline conversion is `10.5%` (`842 / 8,000`), but `Jan-May 2018` converts at `13.0%` (`781 / 5,998`) because the data suggests deal recording is incomplete before December 2017 (first deal 5 Dec 2017); to be confirmed with the data owner. **So what:** Naive all-month reporting understates funnel performance and inflates the `90+`-day tail (`17.8%` all months vs `13.2%` fair period, `48.5`d vs `35.7`d mean). **Action:** `R5` (benchmark on `Jan-May 2018` and fixed `30`-day cohorts). **Confidence:** High (`5,998` fair leads; `61` Jun–Dec 2017 deals show `216`d median vs `12.5`d fair).
2. **Search is the conversion engine:** `organic_search` (`14.7%` fair) and `paid_search` (`14.8%` fair) supply `48.5%` of all leads (`48.6%` fair) and `55.3%` of all deals (`55.1%` fair, `430 / 781`), closing in a `13.0`-day median (`P75 = 47–49`d). **So what:** Search delivers over half of new sellers cleanly, though paid search still needs cost data before scaling spend. **Action:** `R2`. **Confidence:** High (`2,918` fair leads; confidence ranges sit well above Social/Email).
3. **Social and Email bring volume, not sellers—and Social closes slowly:** `social` (`6.3%` fair, `1,051` leads) and `email` (`4.0%` fair, `347` leads) account for `23.3%` of fair leads (`1,398`) but only `10.2%` of wins (`80`), and `social` takes `23.0` median days (`P75 = 64.5`d)—nearly twice Search's `13.0` days. **So what:** Adding ad budget here buys low-yield, slow-closing leads until qualification and follow-up improve; changes will also take ~`60–65` days to confirm. **Action:** `R1`. **Confidence:** High (`1,398` fair leads; confidence ranges do not overlap Search).
4. **Unattributed leads convert strongly:** `unknown` (`13.6%` fair, `20.7%` fair conversion) and `not_provided` (`0.8%`, `27.1%`) together represent `14.5%` of all leads (`14.4%` fair, `861` leads) yet generate `22.9%` of all deals (`23.2%` fair, `181` wins). **So what:** Roughly 1 in 4 seller wins cannot be credited to a real marketing channel, blinding budget allocation. **Action:** `R3` (mandatory UTM/source tracking; never treat `unknown` as a buyable channel). **Confidence:** High (`813` fair `unknown` leads); Medium on `not_provided` alone (`48` fair leads).
5. **Most deals close within 30 days, while `wolf` deals lag:** In the fair period, `70.6%` of closed deals win within `30` days (`12.5`d median, `13.2%` over `90` days), while `wolf`-profile deals take `36.0` median days vs `13.0` (`cat`) and `10.0` (`eagle`). **So what:** Day 30 is the natural review milestone (`~71%` signal captured), and `wolf` leads need a dedicated consultative track. **Action:** `R4`. **Confidence:** High (`780` valid fair deals; `95` `wolf` deals vs `406` `cat`).
6. **May 2018 dip is not channel mix:** May 2018 (`1,303` leads) converted at `10.0%` versus `13.4%` expected from Jan–Apr channel rates, and remained lower at day 30 (`7.1%`), day 60 (`7.8%`), and day 90 (`8.4%`). **So what:** Something operational or logging-related changed in May; teams should verify with the data owner before extrapolating May downward. **Action:** `R5`. **Confidence:** High (`1,303` May leads checked against fixed 30/60/90-day curves).

![Volume vs value](documents/images/chart5_volume_vs_value.png)

**More findings (detail):**

| Topic | Evidence |
|---|---|
| **Channel rank stability** | Top-to-bottom channel order barely shifts between all-months and `Jan-May 2018` (`sql/05` A2; only `social` and `display` swap, `display` has `75` fair leads). |
| **Segment concentration** | Top 5 business segments (`home_decor` `105`, `health_beauty` `93`, `car_accessories` `77`, `household_utilities` `71`, `construction_tools` `69`) account for `49.3%` of all `842` won deals (`sql/05` A8). |

*All chi-square, Cramér's V, Wilson confidence intervals, Mann-Whitney U, and Kruskal-Wallis results are in [`docs/statistical_appendix.md`](docs/statistical_appendix.md).*

---

## 6. Recommendations, Estimated Impact & Timeline

All impact numbers below are **estimates based on stated assumptions** computed by [`python/04_build_olist_impact_data.py`](python/04_build_olist_impact_data.py). Full cards live in [`docs/08_recommendation_impact_plan.md`](docs/08_recommendation_impact_plan.md).

| ID | Recommendation (Owner) | Fair Baseline | Projected Impact (Low / Base / High, est.) | First Signal / Confirm | Cost Note |
|---|---|---|---|---|---|
| **R1** | Audit `social` & `email` quality/follow-up before adding budget (Marketing + Sales) | `80` deals / `1,398` leads (`5.7%`) vs Search `14.7%` | `+31.5` (`+4.0%`) / `+63.0` (`+8.1%`) / `+94.5` (`+12.1%`) deals (`8.0/10.2/12.5%`), **estimate** | `30`d / `60–90`d | Cost data needed before spend shifts |
| **R2** | Protect Search & check paid CAC before scaling (Marketing Mgr) | `430` deals / `2,918` leads (`14.7%`; `55.1%` of wins) | Preserves core `55%` deal supply | `14`d / `47–60`d | **Cost data needed** (paid search CAC) |
| **R3** | Make lead-source capture mandatory (Sales / BI Ops) | `861` unattributed fair leads (`181` deals, `14.4%`) | `45.2 / 90.5 / 135.8` deals properly attributed, **estimate** | `14`d / `30`d | Form/CRM config only |
| **R4** | Day-30 follow-up cadence & `wolf` / `90+`d track (Sales Mgr) | `126` fair deals in `31–90`d (`70.6%` <=30d) | `31.5 / 63.0 / 94.5` deals accelerated <=30d (`74.7%->82.8%`), **estimate** | `30`d / `60–90`d | Rep cost needed for win-rate lift |
| **R5–R7** | Fixed 30d cohort WBR + May audit; MQL segment/SDR capture (BI + Sales Ops) | May `10.0%` vs `13.4%`; `0%` intake segment/SDR logs | Removes bias; enables segment & rep conversion KPIs | `7–30`d / `30–60`d | CRM schema update |

---

## 7. Dashboards (Excel, HTML & Power BI Status)

- **Excel Dashboard (`excel/Olist_Funnel_Dashboard.xlsx`):** `12` sheets including the original `9` sheets (`Dashboard` with 8 KPI cards and 6 charts, `Insights`, `Analysis`, `PivotTables` with **6 native PivotTables**, `Checks`, `Master_Data`, `MQL_Data`, `Closed_Deals`, `Data_Notes`) plus 3 new decision sheets: **`Action_Matrix`** (Channel Action Matrix with Time-to-Result percentiles), **`Impact_Calculator`** (Low/Base/High scenario dropdown & channel what-if), and **`WBR_View`** (input/output scorecard), audited by an extended **22-test `Checks` sheet**.

![Excel dashboard](excel/dashboard_screenshot.png)

- **Interactive HTML Dashboard (`dashboard/olist_funnel_dashboard.html`):** Self-contained browser dashboard with period (`All months`, `Jan-May 2018`, `Jun-Dec 2017`) and channel filters updating 8 KPIs and 4 charts.

![Interactive dashboard](documents/images/dashboard_interactive_preview.png)

- **Power BI:** **not built yet**; an expanded data model, DAX measures, and 4-page specification (including Recommendations & Impact and WBR View) live in [`powerbi/POWERBI_BUILD_GUIDE.md`](powerbi/POWERBI_BUILD_GUIDE.md).

---

## 8. How to Read the Repo & Project Structure

```text
Olist-Marketing-Funnel-Lead-Conversion/
├── README.md
├── CHANGES.md
├── requirements.txt
├── data/
│   ├── raw/                             (original Kaggle CSVs)
│   ├── cleaned/                         (lead_master.csv, mql_clean.csv, closed_deals_clean.csv)
│   ├── query_results/                   (21 SQL outputs, stats, channel_action_time_to_result, impact & WBR CSVs)
│   └── data_dictionary.csv
├── sql/                                 (01 to 05, MySQL 8)
├── python/
│   ├── Olist_Funnel_Analysis_Colab.ipynb
│   ├── 02_eda_and_visuals.ipynb
│   ├── 03_statistical_tests.py
│   ├── 04_build_olist_impact_data.py
│   ├── 05_extend_olist_excel.py
│   └── verify_numbers.py
├── excel/
│   ├── Olist_Funnel_Dashboard.xlsx
│   └── dashboard_screenshot.png
├── dashboard/
│   └── olist_funnel_dashboard.html
├── powerbi/
│   └── POWERBI_BUILD_GUIDE.md           (guide & spec only; not built yet)
├── docs/                                (00, 01-07, 08-10, statistical_appendix, interview_kit, data_dictionary)
└── documents/
    ├── Olist_Funnel_Project_Report.docx
    ├── Olist_Funnel_Project_Report.pdf  (covers v1 findings 1-8; fair days-to-close & May check in README/Notebook 2)
    └── images/                          (chart1-8 + dashboard images)
```

---

## 9. Limitations

- **No cost or revenue data:** Ad spend, CAC, and seller LTV are missing (`declared_monthly_revenue` is `0` for `95%` of deals), so ROI cannot be calculated.
- **Two funnel stages only:** Only MQL (`first_contact_date`) and Won (`won_date`) exist; middle-funnel SDR call logs and lost-lead reasons are missing.
- **Right-censoring on days to close:** Only closed deals have `won_date`, so leads still open at dataset cutoff are excluded from cycle-time averages.
- **Observational data:** Channel and landing page effects are tangled; findings show associations, not proven causes.
- **Small-sample channels:** Channels under `100` fair leads (`display` `75`, `not_provided` `48`, `other_publicities` `41`) have wide uncertainty.

---

## 10. How to Reproduce

```bash
pip install -r requirements.txt
python python/03_statistical_tests.py
python python/04_build_olist_impact_data.py
python python/verify_numbers.py
```

- **Excel extension (Windows with Microsoft Excel):** `python python/05_extend_olist_excel.py`
- **SQL (MySQL 8):** Run `sql/01` through `sql/05` sequentially in MySQL Workbench (`LOCAL INFILE` enabled; set CSV path in `02`). Notebook 1 runs equivalent SQLite queries in Colab.
- **Interactive dashboard:** Open [`dashboard/olist_funnel_dashboard.html`](dashboard/olist_funnel_dashboard.html) in any browser.

---

## 11. Documentation Links

- [`00_executive_narrative.md`](docs/00_executive_narrative.md) — 1-page Amazon-style narrative
- [`01_business_context_and_domain.md`](docs/01_business_context_and_domain.md) — Context, glossary, KPIs, stakeholders
- [`02_BRD_lite_and_user_stories.md`](docs/02_BRD_lite_and_user_stories.md) — Requirements and user stories
- [`03_process_as_is_to_be.md`](docs/03_process_as_is_to_be.md) — As-Is vs To-Be process flows
- [`04_risk_register_and_stakeholder_matrix.md`](docs/04_risk_register_and_stakeholder_matrix.md) — Risk register & stakeholders
- [`05_dashboard_wireframe.md`](docs/05_dashboard_wireframe.md) — Excel & HTML reading guide
- [`06_interview_prep_and_resume.md`](docs/06_interview_prep_and_resume.md) & [`interview_kit.md`](docs/interview_kit.md) — STAR pitch, Q&As, resume bullets, Amazon LPs
- [`07_case_study_one_pager.md`](docs/07_case_study_one_pager.md) — One-page case study
- [`08_recommendation_impact_plan.md`](docs/08_recommendation_impact_plan.md) — Full recommendation cards & pilot plans
- [`09_metrics_and_wbr_view.md`](docs/09_metrics_and_wbr_view.md) — Metric dictionary & WBR scorecard
- [`10_assumptions_and_decision_log.md`](docs/10_assumptions_and_decision_log.md) — Analytical decisions & assumptions
- [`statistical_appendix.md`](docs/statistical_appendix.md) — Chi-square, Wilson CIs, Mann-Whitney U, Kruskal-Wallis tests
- [`documents/Olist_Funnel_Project_Report.pdf`](documents/Olist_Funnel_Project_Report.pdf) — Written v1 report (findings 1–8)
