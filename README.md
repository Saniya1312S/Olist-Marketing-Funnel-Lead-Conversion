# From Clicks to Customers: Funnel Conversion and Lead Drop-off Analytics

**Decision this supports:** Where to spend sales and marketing effort to turn more leads into sellers.

> Learning project built on a public Kaggle dataset. It is not work done for Olist.

![Excel Marketing Funnel Dashboard top banner showing eight headline KPIs, conversion funnel, and monthly cohort trend](documents/images/dashboard_header.png)

**Figure 1. Excel Dashboard Header and Monthly Cohort Trend.** Displays `8,000` MQLs, `842` deals (`10.5%` all-month vs `13.0%` Jan–May 2018), `14.0` median days, a funnel bar chart, and monthly lead bars with ever-won (orange) and 30-day (green) lines. Supports `R5` (pre-Dec 2017 recording gap).

**Tools:** MySQL 8 syntax (logic tested locally in SQLite; not executed on a MySQL 8 server — Colab Notebook 1 & local SQLite runner) | Python (pandas, NumPy, Matplotlib; SciPy in `03_statistical_tests.py`) | Excel (`6` native PivotTables, live formulas, `6` charts) | HTML/JavaScript dashboard | Jupyter/Colab

## Table of Contents
1. [Executive Summary](#1-executive-summary)
2. [How This Works in the Real World](#2-how-this-works-in-the-real-world)
3. [Business Problem, Stakeholders & Problem Tree](#3-business-problem-stakeholders--problem-tree)
4. [Dataset & Data Quality Scorecard](#4-dataset--data-quality-scorecard)
5. [Approach in 5 Steps & SQL Pipeline](#5-approach-in-5-steps--sql-pipeline)
6. [Key Findings (Insight, So What, Action)](#6-key-findings-insight-so-what-action)
7. [Recommendations, Estimated Impact & Timeline](#7-recommendations-estimated-impact--timeline)
8. [Dashboards (Excel, HTML & Power BI Status)](#8-dashboards-excel-html--power-bi-status)
9. [How to Read the Repo & Project Structure](#9-how-to-read-the-repo--project-structure)
10. [Limitations](#10-limitations)
11. [How to Reproduce](#11-how-to-reproduce)
12. [Documentation Links](#12-documentation-links)

---

## 1. Executive Summary

- **Problem:** Only `10.5%` of Olist's `8,000` leads (`842` deals) become sellers (`7,158` lost leads / drop-offs), while pre-December 2017 recording gaps distort naive conversion and sales-cycle averages.
- **Biggest finding:** In the fair `Jan-May 2018` period (`13.0%` conversion, `12.5`-day median close), Search produces `55.1%` of deals (`14.7%` conversion), whereas `social` (`6.3%`, `23.0`-day median) and `email` (`4.0%`) generate `24.5%` of all lost leads (`1,753` of `7,158`), and `14.4%` unattributed fair leads (`unknown`/`not_provided`) convert at `21.0%`.
- **Top recommendation:** Audit `social` and `email` qualification/follow-up before adding budget (`R1`), make lead-source tracking mandatory (`R3`), and protect Search while checking paid-search CAC (`R2`).
- **Estimated impact:** I estimated that closing `25% / 50% / 75%` of the `social + email` gap toward Search (`14.7%`) in `Jan-May 2018` (`8.0% / 10.2% / 12.5%`) would yield `32 / 63 / 95` extra seller deals (`+4.0% / +8.1% / +12.1%` over `781` fair deals; **projected, estimate based on stated assumptions**, cost data needed for ROI; recommendations overlap and must not be added together).
- **How long until we know:** Because `70.6%` of fair-period deals close within `30` days (`social` median `23`d, `P75` `64.5`d), first signal arrives at `~30` days and confirmation takes `60–90` days.

---

## 2. How This Works in the Real World

In marketplace seller acquisition, every prospect moves through three stages: **lead (landing-page form) -> SDR contact -> closed deal**. Marketing owns channel spend, landing-page messaging, and UTM source tracking; Sales Development Reps (SDRs) and Sales Reps own speed-to-lead, qualification, and follow-up cadence. Every Monday WBR, the Marketing Manager checks weekly conversion and `Exceptions` by channel (`>5` pts below benchmark), while the Sales Manager reviews open leads crossing Day 30 and prioritizes slow `wolf`-profile accounts so deals do not stall silently.

---

## 3. Business Problem, Stakeholders & Problem Tree

Olist acquires small online sellers from landing-page Marketing Qualified Leads (MQLs). With constrained marketing spend and sales bandwidth, teams need to separate channels that convert from channels that only generate raw lead count, and know when follow-up changes will show up in closed deals.

```mermaid
flowchart TD
    P["Problem: Only 10.5% of 8,000 leads convert (13.0% in Jan-May 2018); tracking & cycle biases hide true drivers"] --> C1["Cause 1: Social & email bring 23.3% of fair leads but 24.5% of all lost leads"]
    P --> C2["Cause 2: 14.4% of fair leads lack source attribution (21.0% conversion)"]
    P --> C3["Cause 3: Incomplete pre-Dec 2017 logging distorts trends & 90+d tail"]
    C1 --> E1["Evidence: Social 6.3% (23d median) & email 4.0% vs Search 14.7% (13d median)"]
    C2 --> E2["Evidence: 861 unknown/blank fair leads yield 181 deals (23.2% of wins)"]
    C3 --> E3["Evidence: Jun-Dec 2017 shows 3.0% (216d median) vs fair 13.0% (12.5d median)"]
    E1 --> A1["Action R1/R2: Audit social/email quality first; protect Search & check paid CAC"]
    E2 --> A2["Action R3: Enforce mandatory UTM/source capture on lead forms"]
    E3 --> A3["Action R4/R5: Use Jan-May 2018 & 30-day cohorts; Day-30 follow-up cadence"]
```

*How to read this diagram: Follow top-to-bottom from the funnel problem box to its three causes, the dataset evidence below each cause, and the corresponding actions (`R1`–`R5`).*

| Stakeholder | Decision Needed | Primary Artifact |
|---|---|---|
| **Marketing Manager** | Which channels to scale vs audit before increasing budget | `Action_Matrix`, `Lead_Dropoff`, `Exceptions` in Excel & HTML |
| **Sales Manager** | When to follow up and how to handle slow `wolf` deals | Days-to-close percentiles (`sql/05` A4, A9), `Pilot_Scorecard` (`R4`) |
| **Sales / BI Operations** | How to eliminate `14.4%` unattributed leads and missing stage logs | `R3`, `R6`, `R7`, `sql/08`–`15` |
| **Leadership** | Reliable funnel trend and pilot governance | `00_executive_narrative.md`, `WBR_View` (`09_metrics_and_wbr_view.md`) |

---

## 4. Dataset & Data Quality Scorecard

- **Source:** [Olist Marketing Funnel, Kaggle](https://www.kaggle.com/datasets/olistbr/marketing-funnel-olist) (`data/raw/`): `8,000` MQLs (`Jun 2017–May 2018`) and `842` closed deals (`Dec 2017–Nov 2018`), joined one-to-one on `mql_id` into `data/cleaned/lead_master.csv`. Full column definitions: [`data/data_dictionary.csv`](data/data_dictionary.csv) and [`docs/data_dictionary.md`](docs/data_dictionary.md).

| Quality Check | Result | Action Taken |
|---|---|---|
| Blank `origin` values | `60` leads (`0.8%`) | Kept all rows; labelled `not_provided` (separate from `unknown`) |
| Pre-Dec 2017 deal coverage | First deal `5 Dec 2017` | The data suggests deal recording is incomplete before December 2017 (first deal 5 Dec 2017); to be confirmed with the data owner. Reported `Jan-May 2018` as fair benchmark |
| Negative days-to-close | `1` deal won before first contact | Excluded from days-to-close (`841` valid) while kept in deal counts (`842`) |
| Missing deal attributes | `21%` missing behaviour profile; `~92%` questionnaire blanks; `95%` revenue = `0` | Excluded revenue from ROI; kept all rows without imputation |
| Cost & middle-stage logs | No ad spend, CAC, SDR call counts, or loss reasons | Explicitly flagged `"cost data needed"` in impact cards |

---

## 5. Approach in 5 Steps & SQL Pipeline

1. **Audit & join without row deletion:** Built `lead_master.csv` (`8,000` rows) in Python and SQL (`01`–`03`), preserving `not_provided` and isolating `1` negative-day row.
2. **Isolate the fair benchmark (`Jan-May 2018`):** Separated the `5,998` leads (`781` deals, `13.0%`) from `Jun-Dec 2017` (`2,002` leads, `61` deals, `3.0%`).
3. **Structured SQL pipeline & 21 analytical queries (MySQL 8 syntax; logic tested locally in SQLite; not executed on a MySQL 8 server):** [`sql/README.md`](sql/README.md) documents `06_setup.sql` through `99_run_all.sql` (`raw -> staging -> mart -> WBR/exceptions/pilot/data_health`) alongside `04` (12 queries) and `05` (9 showcase queries). *(Notebook 1 runs equivalent SQLite queries in Colab; `python/06_run_sql_pipeline_sqlite.py` runs the ETL/WBR/drop-off checks locally in SQLite and saves `load_reconciliation.csv`.)*
4. **Check statistical confidence & counterfactuals:** Tested channel gaps and May 2018 mix in [`python/03_statistical_tests.py`](python/03_statistical_tests.py) (full test tables moved to [`docs/statistical_appendix.md`](docs/statistical_appendix.md)).
5. **Build decision tools:** Extended `excel/Olist_Funnel_Dashboard.xlsx` with `Action_Matrix`, `Impact_Calculator`, `WBR_View`, `Exceptions`, `Pilot_Scorecard`, and `Lead_Dropoff`, alongside the HTML dashboard and BA documents.

---

## 6. Key Findings (Insight, So What, Action)

1. **Pre-December 2017 recording trap ("Dive Deep"):** Headline conversion is `10.5%` (`842 / 8,000`), but `Jan-May 2018` converts at `13.0%` (`781 / 5,998`) because the data suggests deal recording is incomplete before December 2017 (first deal 5 Dec 2017); to be confirmed with the data owner. **So what:** Naive all-month reporting understates funnel performance and inflates the `90+`-day tail (`17.8%` all months vs `13.2%` fair period, `48.5`d vs `35.7`d mean). **Action:** `R5` (benchmark on `Jan-May 2018` and fixed `30`-day cohorts). **Confidence:** High (`5,998` fair leads; `61` Jun–Dec 2017 deals show `216`d median vs `12.5`d fair).
2. **Search is the conversion engine:** `organic_search` (`14.7%` fair) and `paid_search` (`14.8%` fair) supply `48.5%` of all leads (`48.6%` fair) and `55.3%` of all deals (`55.1%` fair, `430 / 781`), closing in a `13.0`-day median (`P75 = 47–49`d). **So what:** Search delivers over half of new sellers cleanly, though paid search still needs cost data before scaling spend. **Action:** `R2`. **Confidence:** High (`2,918` fair leads; confidence ranges sit well above Social/Email).
3. **Social and Email bring volume, not sellers—and Social closes slowly:** `social` (`6.3%` fair, `1,051` leads) and `email` (`4.0%` fair, `347` leads) account for `23.3%` of fair leads (`1,398`) but only `10.2%` of wins (`80`) and `24.5%` of all lost leads (`1,753` of `7,158`), while `social` takes `23.0` median days (`P75 = 64.5`d)—nearly twice Search's `13.0` days. **So what:** Adding ad budget here buys low-yield, slow-closing leads until qualification and follow-up improve; changes will also take ~`60–65` days to confirm. **Action:** `R1`. **Confidence:** High (`1,398` fair leads; confidence ranges do not overlap Search).
4. **Unattributed leads convert strongly:** `unknown` (`13.6%` fair, `20.7%` fair conversion) and `not_provided` (`0.8%`, `27.1%`) together represent `14.5%` of all leads (`14.4%` fair, `861` leads) yet generate `22.9%` of all deals (`23.2%` fair, `181` wins). **So what:** Roughly 1 in 4 seller wins cannot be credited to a real marketing channel, blinding budget allocation. **Action:** `R3` (mandatory UTM/source tracking; never treat `unknown` as a buyable channel). **Confidence:** High (`813` fair `unknown` leads); Medium on `not_provided` alone (`48` fair leads).
5. **Most deals close within 30 days, while `wolf` deals lag:** In the fair period, `70.6%` of closed deals win within `30` days (`12.5`d median, `13.2%` over `90` days), while `wolf`-profile deals take `36.0` median days vs `13.0` (`cat`) and `10.0` (`eagle`). **So what:** Day 30 is the natural review milestone (`~71%` signal captured), and `wolf` leads need a dedicated consultative track. **Action:** `R4`. **Confidence:** High (`780` valid fair deals; `95` `wolf` deals vs `406` `cat`).
6. **May 2018 dip is not channel mix:** May 2018 (`1,303` leads) converted at `10.0%` versus `13.4%` expected from Jan–Apr channel rates, and remained lower at day 30 (`7.1%`), day 60 (`7.8%`), and day 90 (`8.4%`). **So what:** Something operational or logging-related changed in May; teams should verify with the data owner before extrapolating May downward. **Action:** `R5`. **Confidence:** High (`1,303` May leads checked against fixed 30/60/90-day curves).

![Grouped bar chart comparing each channel group's share of total leads against its share of total sign-ups](documents/images/chart5_volume_vs_value.png)

**Figure 2. Lead Volume Share vs Seller Sign-Up Share by Channel Group.** Blue bars show `% of all leads` and orange bars show `% of all sign-ups` (all `8,000` leads). Search brings `48.5%` of leads and `55.3%` of deals, while Social + Email bring `23.0%` of leads for `10.7%` of deals. Supports `R1`, `R2`, and `R3`.

**More findings (detail):**

| Topic | Evidence |
|---|---|
| **Lead drop-off & aging** | `7,158` lost leads total (`data/query_results/lead_dropoff_by_channel.csv`); at intake end (`2018-05-31`), `4,044` of `5,217` fair lost leads were `> 30`d old (`1,904` `> 90`d), noting late-May leads had less time to convert (`lost_leads_aging.csv`). |
| **Channel rank stability** | Top-to-bottom channel order barely shifts between all-months and `Jan-May 2018` (`sql/05` A2; only `social` and `display` swap, `display` has `75` fair leads). |
| **Segment concentration** | Top 5 business segments (`home_decor` `105`, `health_beauty` `93`, `car_accessories` `77`, `household_utilities` `71`, `construction_tools` `69`) account for `49.3%` of all `842` won deals (`sql/05` A8). |

*All chi-square, Cramér's V, Wilson confidence intervals, Mann-Whitney U, and Kruskal-Wallis results are in [`docs/statistical_appendix.md`](docs/statistical_appendix.md).*

---

## 7. Recommendations, Estimated Impact & Timeline

All impact numbers below are **projected, estimates based on stated assumptions** computed by [`python/04_build_olist_impact_data.py`](python/04_build_olist_impact_data.py). **Note:** Recommendations **overlap and must not be added together**. `R1` and `R4` both show `31.5 / 63.0 / 94.5` by coincidence (`1,398 x 9.014% gap = 126.0`, matching `126` fair deals in `31–90`d); `R4` measures **speed (deals closed sooner, not extra deals)**. Full cards live in [`docs/08_recommendation_impact_plan.md`](docs/08_recommendation_impact_plan.md).

| ID | Recommendation (Owner) | Fair Baseline | Projected Impact (Low / Base / High, est.) | First Signal / Confirm | Cost Note |
|---|---|---|---|---|---|
| **R1** | Audit `social` & `email` lead quality and follow-up (Marketing + Sales) | `80` deals / `1,398` leads (`5.72%`) vs Search `14.74%` (`9.01 pp` gap) | `+31.5` (`+4.0%`) / `+63.0` (`+8.1%`) / `+94.5` (`+12.1%`) extra deals (`7.98/10.23/12.48%`), **estimate** | `30`d / `60–90`d | **Cost data needed before any budget change** |
| **R2** | Protect Search & check paid CAC before scaling (Marketing Mgr) | `430` deals / `2,918` leads (`14.7%`; `55.1%` of wins) | Preserves core `55%` deal supply | `14`d / `47–60`d | **Cost data needed** (paid search CAC) |
| **R3** | Make lead-source capture mandatory (Sales / BI Ops) | `861` unattributed fair leads (`181` deals, `14.4%`) | `45.2 / 90.5 / 135.8` deals properly attributed, **estimate** | `14`d / `30`d | Form/CRM config only |
| **R4** | Day-30 follow-up cadence & `wolf` / `90+`d track (Sales Mgr) | `126` fair deals in `31–90`d (`70.6%` <=30d) | **Speed only (not extra deals):** `31.5 / 63.0 / 94.5` deals closed `<=30d` sooner (`74.7%->82.8%`), **estimate** | `30`d / `60–90`d | Rep cost needed for win-rate lift |
| **R5–R7** | Fixed 30d cohort WBR + May audit; MQL segment/SDR capture (BI + Sales Ops) | May `10.0%` vs `13.4%`; `0%` intake segment/SDR logs | Removes bias; enables segment & rep conversion KPIs | `7–30`d / `30–60`d | CRM schema update |

---

## 8. Dashboard Guide (Excel, HTML & Power BI)

- **Status:** **Excel:** built (`excel/Olist_Funnel_Dashboard.xlsx`, `15` sheets, `6` native PivotTables, `6` charts, `22/22` `OK` / `ALL CHECKS PASS`; `excel/dashboard_screenshot.png` captures the original `Dashboard` sheet before the `6` added decision sheets). **HTML:** built (`dashboard/olist_funnel_dashboard.html`). **Power BI:** **not built yet** (planned 4-page build guide in `powerbi/POWERBI_BUILD_GUIDE.md`).
- **How to use it:** In the HTML dashboard, switch `PERIOD` from `All months` to `Jan-May 2018 (fair period)` first, then toggle `CHANNEL` pills to compare conversion and close speed. In Excel `Impact_Calculator`, change the blue scenario selector (`B5`: `Low / Base / High`) or gap-closure `%` cells (`B6:B8`) to recalculate `R1`, `R3`, and `R4` deal estimates.

### Excel Workbook Guide (`excel/Olist_Funnel_Dashboard.xlsx`)
Blue text on light-blue fill marks editable assumptions; `Impact_Calculator` uses a `Low / Base / High` scenario selector dropdown (`B5`).

| Sheet | Purpose | What to Look At |
|---|---|---|
| `Dashboard` | Executive KPI and visual overview | `8` KPI cards, `6` charts, channel & landing-page summary tables |
| `Insights` | Business findings summary | Key funnel, channel, speed, and attribution takeaways |
| `Analysis` | Core funnel & channel tables | Dynamic formulas summarizing lead origins, lead types, and segments |
| `Action_Matrix` | Channel Action Matrix & Time-to-Result | Fair-period (`Jan-May 2018`) conversion vs `P25`/`P50`/`P75` close days |
| `Impact_Calculator` | What-if scenario model | `R1` (`social+email` vs Search), `R3` attribution, `R4` Day-30 speed-only estimates |
| `WBR_View` | Weekly business review view | Fair-period weekly cohort conversion and trailing trend |
| `Exceptions` | Exception alert table | Channels sitting `>5` pts below `13.0%` benchmark |
| `Pilot_Scorecard` | Day-30 SDR split-test tracker | Pilot metrics, signal (`30`d), confirm (`60–90`d), and stop-loss rules |
| `Lead_Dropoff` | Non-converted lead analysis | `7,158` lost leads by channel and age (`>30`d / `>60`d / `>90`d) |
| `PivotTables` | Interactive slice-and-dice | `6` native Excel PivotTables |
| `Checks` | Automated reconciliation audit | `22` formula checks (`ALL CHECKS PASS`) |
| `Master_Data`, `MQL_Data`, `Closed_Deals` | Underlying row-level data | `8,000` joined leads + raw MQL and closed-deal tables |
| `Data_Notes` | Data caveats & definitions | Pre-Dec 2017 gap, `1` negative-day exclusion, and `R1`/`R4` non-overlap rule |

![Full-page Excel dashboard showing eight KPI cards, six funnel and channel charts, and summary tables](excel/dashboard_screenshot.png)

**Figure 3. Excel Dashboard Sheet Overview.** Shows the `Dashboard` sheet's `8` KPI cards, `6` charts (funnel, monthly cohort, origin conversion, lead type, days-to-close buckets, top segments), origin/landing-page tables, and `ALL CHECKS PASS` footer. Supports `R1`–`R5`. *Note: captures the original `Dashboard` tab; the `6` added decision sheets (`Action_Matrix`–`Lead_Dropoff`) do not have separate screenshots yet.*

### Interactive HTML Dashboard (`dashboard/olist_funnel_dashboard.html`) & Planned Power BI (`powerbi/POWERBI_BUILD_GUIDE.md`)

| Tool / Page | Business Question | Main KPIs / Visuals | Slicers / Inputs | Supports |
|---|---|---|---|---|
| **HTML: Single Interactive View** *(built)* | How do conversion and close speed change by period and channel? | `8` KPI cards (`5,998` fair leads, `781` deals, `13.0%`, `12.5`d median), `4` charts (channel bar, monthly trend, speed buckets, lead vs sign-up share) | `PERIOD` (`All`, `Jan-May 2018`, `Jun-Dec 2017`) & `CHANNEL` toggles | `R1`–`R5` |
| **Power BI Page 1: Executive Overview** *(planned, not built)* | What is fair-period vs all-month funnel performance? | KPI cards, monthly cohort line, channel bar | Period & Origin slicers | `R5`, `R2` |
| **Power BI Page 2: Channel & Speed** *(planned, not built)* | Which channels convert slowly or drop leads? | Volume vs conversion scatter, days-to-close percentiles | Channel & Lead Type | `R1`, `R4` |
| **Power BI Page 3: Recommendations & Impact** *(planned, not built)* | What are `R1`/`R3`/`R4` projected impacts? | Gap-closure impact table + timeline | Scenario parameter | `R1`, `R3`, `R4` |
| **Power BI Page 4: WBR View** *(planned, not built)* | Are 30-day cohort metrics and UTM capture healthy? | Weekly WBR trend + `unknown` share monitor | Contact week | `R3`, `R5` |

![Interactive HTML dashboard filtered to Jan-May 2018 showing 5,998 leads, 13.0% conversion, and four interactive charts](documents/images/dashboard_interactive_preview.png)

**Figure 4. Interactive HTML Dashboard (Fair-Period View).** Filtered to `Jan-May 2018`, showing `5,998` leads, `781` sign-ups (`13.0%`), `12.5`d median, `70.6%` closed in `<=30`d, channel bars (`avg 13.0%` dashed line), and May's dip to `10.0%`. Supports `R1`, `R3`, `R4`, and `R5`.

---

## 9. How to Read the Repo & Project Structure

```text
Olist-Marketing-Funnel-Lead-Conversion/
├── README.md
├── CHANGES.md
├── requirements.txt
├── data/
│   ├── raw/                             (original Kaggle CSVs)
│   ├── cleaned/                         (lead_master.csv, mql_clean.csv, closed_deals_clean.csv)
│   ├── query_results/                   (21 SQL outputs, stats, pipeline/drop-off/WBR/impact CSVs)
│   └── data_dictionary.csv
├── sql/                                 (01 to 05 + 06-15, 99_run_all, sql/README.md, MySQL 8)
├── python/                              (2 notebooks + 03_statistical_tests + 04-06 + verify_numbers)
├── excel/                               (Olist_Funnel_Dashboard.xlsx + dashboard_screenshot.png)
├── dashboard/                           (interactive HTML dashboard)
├── powerbi/                             (POWERBI_BUILD_GUIDE.md; not built yet)
├── docs/                                (00, 01-11, dive_deep_log, pilot_data_plan, statistical_appendix, interview_kit)
└── documents/
    ├── Olist_Funnel_Project_Report.docx
    ├── Olist_Funnel_Project_Report.pdf  (covers v1 findings 1-8; fair days-to-close & May check in README/Notebook 2)
    └── images/                          (chart1-8 + dashboard images)
```

---

## 10. Limitations

- **No cost or revenue data:** Ad spend, CAC, and seller LTV are missing (`declared_monthly_revenue` is `0` for `95%` of deals), so ROI cannot be calculated.
- **Two funnel stages only:** Only MQL (`first_contact_date`) and Won (`won_date`) exist; middle-funnel SDR call logs and lost-lead reasons are missing.
- **Right-censoring on days to close:** Only closed deals have `won_date`, so leads still open at dataset cutoff are excluded from cycle-time averages (late-May leads had less time to convert).
- **Observational data:** Channel and landing page effects are tangled; findings show associations, not proven causes.
- **Small-sample channels:** Channels under `100` fair leads (`display` `75`, `not_provided` `48`, `other_publicities` `41`) have wide uncertainty.

---

## 11. How to Reproduce

```bash
pip install -r requirements.txt
python python/03_statistical_tests.py
python python/04_build_olist_impact_data.py
python python/06_run_sql_pipeline_sqlite.py
python python/verify_numbers.py
```

- **Excel extension (Windows with Microsoft Excel):** `python python/05_extend_olist_excel.py`
- **SQL (MySQL 8):** Run `sql/01` through `sql/05` (or `sql/99_run_all.sql`) in MySQL Workbench (`LOCAL INFILE` enabled). Notebook 1 runs equivalent SQLite queries in Colab.
- **Interactive dashboard:** Open [`dashboard/olist_funnel_dashboard.html`](dashboard/olist_funnel_dashboard.html) in any browser.

---

## 12. Documentation Links

- [`00_executive_narrative.md`](docs/00_executive_narrative.md) — 1-page executive narrative
- [`01_business_context_and_domain.md`](docs/01_business_context_and_domain.md) — Context, glossary, KPIs, stakeholders
- [`02_BRD_lite_and_user_stories.md`](docs/02_BRD_lite_and_user_stories.md) — Requirements and user stories
- [`03_process_as_is_to_be.md`](docs/03_process_as_is_to_be.md) — As-Is vs To-Be process flows
- [`04_risk_register_and_stakeholder_matrix.md`](docs/04_risk_register_and_stakeholder_matrix.md) — Risk register & stakeholders
- [`05_dashboard_wireframe.md`](docs/05_dashboard_wireframe.md) — Excel & HTML reading guide
- [`06_interview_prep_and_resume.md`](docs/06_interview_prep_and_resume.md) & [`interview_kit.md`](docs/interview_kit.md) — 2-min script, STAR stories, SQL Q&As, resume bullets
- [`07_case_study_one_pager.md`](docs/07_case_study_one_pager.md) — One-page case study
- [`08_recommendation_impact_plan.md`](docs/08_recommendation_impact_plan.md) — Full recommendation cards & pilot plans
- [`09_metrics_and_wbr_view.md`](docs/09_metrics_and_wbr_view.md) — Metric dictionary & WBR scorecard
- [`10_assumptions_and_decision_log.md`](docs/10_assumptions_and_decision_log.md) — Analytical decisions & assumptions
- [`11_metric_catalogue_and_roadmap.md`](docs/11_metric_catalogue_and_roadmap.md) — Metric catalogue, Now/Later roadmap & 30/60/90 plan
- [`dive_deep_log.md`](docs/dive_deep_log.md) & [`pilot_data_plan.md`](docs/pilot_data_plan.md) — Dec 2017 dive deep & Day-30 pilot plan
- [`statistical_appendix.md`](docs/statistical_appendix.md) — Chi-square, Wilson CIs, Mann-Whitney U, Kruskal-Wallis tests
- [`documents/Olist_Funnel_Project_Report.pdf`](documents/Olist_Funnel_Project_Report.pdf) — Written v1 report (findings 1–8)
