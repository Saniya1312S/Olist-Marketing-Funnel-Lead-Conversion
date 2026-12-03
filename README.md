# From Clicks to Customers: Funnel Conversion and Lead Drop-off Analytics

**Decision this supports:** Where to focus sales and marketing follow-up to turn more leads into sellers.

> Learning project on a public Kaggle dataset, not work done for Olist.

**Start here:** 2-minute read: sections 1 to 3. 10-minute read: add sections 4 to 8. Deep dive: [`docs/`](docs/).

## 1. 60-Second Project Pitch

> Only one in ten marketplace leads signs up as a seller, and naive totals hide a major reporting trap. I audited 8,000 public Kaggle seller leads and their closed deals using Excel, Python, and structured queries. Two findings drive the plan. First, deal recording starts in December 2017, so earlier months look broken while the fair five-month window converts at 13.0%. Second, search generates over half of all wins, whereas social and email bring high lead volume at low conversion and take nearly twice as long to close. I recommend fixing social and email lead qualification and follow-up speed, capturing missing lead sources on intake forms, and enforcing a thirty-day follow-up routine. Closing half the social and email gap yields an estimated 63.0 extra deals, testable in a thirty-day split test with full confirmation in ninety days.

## 2. At a Glance

| Item | Summary |
|---|---|
| **Data size** | 8,000 Marketing Qualified Leads (MQLs, Jun 2017–May 2018) and 842 closed deals |
| **Tools** | Excel (main: 6 native PivotTables, 6 charts), Python & MySQL 8 syntax SQL (tested in SQLite), optional HTML demo |
| **Key finding** | Jan–May 2018 converts at 13.0%; Search converts at 14.74% vs social + email at 5.72% |
| **Top recommendation** | R1: Audit social & email lead quality and follow-up (cost data needed before budget changes) |
| **Estimated result** | +31.5 / +63.0 / +94.5 extra deals at 25% / 50% / 75% gap closure (estimate; R1 & R4 must not be added) |
| **Time until we see it** | First signal at 30 days (70.6% close <=30d); confirmed at 60–90 days |

![Full-page Excel dashboard showing eight KPI cards, six funnel and channel charts, and summary tables](excel/dashboard_screenshot.png)

**Figure 1. Excel Dashboard Sheet Overview.** Shows the `Dashboard` tab's 8 KPI cards, 6 charts, origin/landing-page tables, and ALL CHECKS PASS footer. *Note: captures the original `Dashboard` tab before `Start_Here` and the 6 added decision sheets.*

## 3. Business Problem and Stakeholders

Olist signs up online sellers from landing-page leads. With limited marketing spend and sales rep capacity, teams need to separate channels that convert into sellers from channels that only bring raw lead counts.

| Stakeholder | Decision Needed | Primary Deliverable |
|---|---|---|
| Marketing Manager | Which channels need qualification fixes before spend moves | `Action_Matrix`, `Lead_Dropoff`, `Exceptions` in Excel |
| Sales Manager | When to follow up and how to handle slow `wolf` deals | Days-to-close percentiles (`sql/05`), `Pilot_Scorecard` |
| Sales / Business Intelligence Operations | How to stop 14.4% unattributed leads & capture intake logs | [`08_recommendation_impact_plan.md`](docs/08_recommendation_impact_plan.md), `sql/08`–`15` |
| Leadership | Reliable funnel trend and pilot governance | [`00_executive_narrative.md`](docs/00_executive_narrative.md), `WBR_View` |

## 4. Problem-to-Result Tree

```mermaid
flowchart LR
    P["Problem: Only 10.5% of 8,000 leads convert (13.0% Jan-May 2018)"] --> C1["Cause 1: Social & email bring 23.3% of fair leads, 24.5% of all lost leads"]
    P --> C2["Cause 2: 14.4% of fair leads have source not recorded (21.0% conv)"]
    P --> C3["Cause 3: Incomplete pre-Dec 2017 logging distorts trends & 90+d tail"]
    C1 --> E1["Evidence: Social 6.3% (23d median) & email 4.0% vs Search 14.7% (13d)"]
    C2 --> E2["Evidence: 861 source-not-recorded fair leads yield 181 deals"]
    C3 --> E3["Evidence: First deal 5 Dec 2017; Jun-Dec 2017 shows 3.0% (216d median)"]
    E1 --> A1["Action R1: Fix social & email quality and SDR follow-up"]
    E2 --> A2["Action R3: Make source tracking mandatory on forms"]
    E3 --> A3["Action R4/R5: Use Jan-May 2018 & 30d cohorts; Day-30 cadence"]
    A1 --> R1["Expected Result (est.): +63.0 extra deals (50% gap), 30d / 60-90d"]
    A2 --> R2["Expected Result (est.): 90.5 hidden deals attributed (50%), 14d / 30d"]
    A3 --> R3["Expected Result (est.): 63.0 deals closed <=30d sooner (speed only)"]
```

*How to read this diagram: Follow left-to-right from the funnel conversion problem through its causes, dataset evidence, actions, and estimated Base results. Estimates are projections from this dataset and stated assumptions, not real results.*

## 5. Why These Tools

| Tool | What I Used It For | Why This Tool (with Data Size) | What It Cannot Do Here |
|---|---|---|---|
| **Excel (main)** | `Olist_Funnel_Dashboard.xlsx` (6 PivotTables, 6 charts, what-if) | 8,000 rows fit easily inside Excel's 1,048,576-row limit for managers | Does not automate daily CRM ingestion |
| **Python** | Joins, fair-period audit, Wilson ranges, `verify_numbers.py` | Reproducible checks directly from `data/raw/*.csv` | Interactive business slice-and-dice |
| **SQL** | 21 analysis queries + `06`–`15` Weekly Business Review & drop-off pipeline | Mirrors warehouse joins (MySQL 8 syntax tested in SQLite) | Not run on a live MySQL 8 server |

*Why Excel as the main tool:* With 8,000 rows and business stakeholders who work in spreadsheets, Excel with native PivotTables and live formulas was sufficient (`dashboard/olist_funnel_dashboard.html` remains as an optional interactive demo).

## 6. Key Findings

**Finding 1: Pre-December 2017 recording gap distorts trends.**
- What we found: Headline conversion is 10.5% (842 / 8,000), but Jan–May 2018 converts at **13.0%** (781 / 5,998) because no won deal appears before 5 December 2017.
- Why it matters: Mixing 2017 understates conversion and inflates 90+ day deals (17.8% vs 13.2%).
- What to do: R5: Benchmark on Jan–May 2018 and fixed 30-day cohorts.
- How sure: High (61 Jun–Dec 2017 deals show 216-day median vs 12.5 days fair).

**Finding 2: Search is the main seller engine.**
- What we found: Organic search (14.7% fair) and paid search (14.8% fair) bring 48.6% of fair leads (2,918) and **55.1%** of fair wins (430), closing in 13.0 median days.
- Why it matters: Search delivers over half of new sellers.
- What to do: R2: Protect search and verify paid-search cost before scaling spend.
- How sure: High (2,918 fair leads).

**Finding 3: Social and email bring volume, not sellers.**
- What we found: Social (6.3% fair, 1,051 leads, 23.0-day median) and email (4.0% fair, 347 leads) bring **23.3%** of fair leads for 10.2% of wins (80) and 24.5% of all lost leads (1,753 of 7,158).
- Why it matters: Adding budget here buys slow, low-yield leads until follow-up improves.
- What to do: R1: Fix social and email lead quality and follow-up.
- How sure: High (1,398 fair leads; small channels like `display` 75 leads have wide Wilson ranges).

**Finding 4: Source not recorded hides 1 in 4 seller wins.**
- What we found: Fair-period `unknown` (813 leads, 20.7%) and `not_provided` (48 leads, 27.1%) equal 14.4% of leads (861) and **23.2%** of wins (181).
- Why it matters: Channels cannot be credited fairly while 1 in 4 wins lack source tags.
- What to do: R3: Make lead-source capture mandatory on forms.
- How sure: High on `unknown` (813 leads); Medium on `not_provided` (48 leads).

**Finding 5: Most deals close in 30 days, while `wolf` deals lag.**
- What we found: In Jan–May 2018, **70.6%** of deals close within 30 days (12.5-day median), while `wolf`-profile deals take 36.0 median days vs 13.0 (`cat`) and 10.0 (`eagle`).
- Why it matters: One standard cadence drops slower consultative buyers before they sign.
- What to do: R4: Enforce Day-30 follow-up and a separate `wolf` track.
- How sure: High (780 fair deals).

## 7. Recommendations and What Happens If We Follow Them

*First sign* means early cohort movement at Day 14–30; *confirmed* means full cycle capture across slow channels (social 75th percentile = 64.5 days). **Recommendations overlap and must not be added together.** R1 and R4 both show 31.5 / 63.0 / 94.5 by coincidence (1,398 x 9.014% = 126.0, matching 126 fair deals in 31–90 days); R4 measures speed only. Full cards live in [`docs/08_recommendation_impact_plan.md`](docs/08_recommendation_impact_plan.md).

**R1: Fix social and email lead quality and follow-up.**
- What to do: Marketing and Sales Managers tighten landing-page qualification and 24-hour Sales Development Rep (SDR) response (cost data needed before any budget move).
- Why: 80 deals / 1,398 fair leads (5.72%) vs Search 14.74% (9.01-point gap).
- If we follow it, we expect (estimate): +31.5 (+4.0%) / +63.0 (+8.1%) / +94.5 (+12.1%) extra deals (1,398 x 9.014% x 25/50/75%).
- First sign after: 30 days (70.6% close <=30d). We can be sure after: 60–90 days.
- How we will check: 50/50 split test on incoming social/email leads watching 30-day cohort conversion.

**R3: Make lead-source capture mandatory.**
- What to do: Sales / Business Intelligence Operations enforce Urchin Tracking Module (UTM) source validation on lead forms.
- Why: 861 source-not-recorded fair leads generating 181 deals (23.2% of wins).
- If we follow it, we expect (estimate): 45.2 / 90.5 / 135.8 hidden deals properly attributed (181 x 25/50/75%).
- First sign after: 14 days. We can be sure after: 30 days.
- How we will check: Weekly share of `unknown` + `not_provided` leads (<5% target).

**R4: Add a 30-day follow-up routine and `wolf` track (speed only).**
- What to do: Sales Manager enforces Day-30 reviews and consultative `wolf` handling.
- Why: 126 fair deals closed in 31–90 days (70.6% <=30d).
- If we follow it, we expect (estimate): 31.5 / 63.0 / 94.5 deals closed <=30d sooner (126 x 25/50/75%; NOT extra deals).
- First sign after: 30 days. We can be sure after: 60–90 days.
- How we will check: Share of won deals closing within 30 days (>=78.7% Base target).

*Enablers and later steps:* R2 protect Search and check paid-search cost; R5 fixed 30-day cohort Weekly Business Review and May 2018 audit; R6 & R7 log segment and rep IDs at intake.

```mermaid
timeline
    title Olist Fair-Period Validation Timeline
    Day 0 : Launch form validation (R3) & 50/50 split test (R1/R4)
    Day 14 : First sign for source-not-recorded drop (R3)
    Day 30 : Confirmed for R3; First sign for R1 & R4 (70.6% close window)
    Day 60-90 : Confirmed for R1 & R4 (covers social & slow deals)
```

## 8. Statistics, Dashboards, and Next Steps

- **Statistics used:** This repo keeps one statistical method: **a likely range (the 95% Wilson range)** for small channels (`display` 75 leads, `not_provided` 48 leads, `other_publicities` 41 leads; worked example in [`docs/statistical_appendix.md`](docs/statistical_appendix.md)).
- **Built dashboard:** Excel (`excel/Olist_Funnel_Dashboard.xlsx`: 16 sheets including `Start_Here`, 6 native PivotTables, 6 charts, 22/22 Checks OK). Open `Start_Here` first, then adjust `Impact_Calculator` (`B5` scenario dropdown) and blue assumptions.
- **Limitations & next steps:** No ad spend, Customer Acquisition Cost (CAC), or seller lifetime value (95% zero revenue); only MQL and Won stages exist; gap closure (25/50/75%) is an editable assumption; May 2018 dip (10.0% vs 13.4%) requires data-owner check. Next: (1) confirm pre-Dec 2017 and May 2018 deal logging with the data owner; (2) join ad-spend/CAC tables before changing paid-search spend; (3) run the 30-day/90-day SDR split test (`Pilot_Scorecard`).

![Excel Marketing Funnel Dashboard top banner showing eight headline KPIs, conversion funnel, and monthly cohort trend](documents/images/dashboard_header.png)

**Figure 2. Excel Dashboard Header and Monthly Cohort Trend.** Displays 8,000 MQLs, 842 deals (10.5% all-month vs 13.0% Jan–May 2018), 14.0 median days, funnel bars, and monthly cohorts. Supports R5.

![Grouped bar chart comparing each channel group's share of total leads against its share of total sign-ups](documents/images/chart5_volume_vs_value.png)

**Figure 3. Lead Volume Share vs Seller Sign-Up Share by Channel Group.** Blue bars show % of leads and orange bars show % of sign-ups: Search brings 48.5% of leads and 55.3% of wins; Social + Email bring 23.0% for 10.7%. Supports R1, R2, R3.

<details>
<summary>More details: Data and cleaning, more findings, Excel workbook guide, repo map, how to reproduce, and glossary</summary>

### Data and Cleaning
- **Source & size:** Olist Marketing Funnel (Kaggle): 8,000 Marketing Qualified Leads (Jun 2017–May 2018) and 842 closed deals (Dec 2017–Nov 2018), left-joined on `mql_id` with zero rows deleted. Pre-Dec 2017 deal recording appears incomplete (first deal 5 Dec 2017; to be confirmed with the data owner), so Jan–May 2018 (5,998 leads, 781 deals) is the fair benchmark.
- **Data-quality rules:** Labelled 60 blank `origin` rows `not_provided`; excluded 1 negative `days_to_close` row from cycle timing; `declared_monthly_revenue` is 0 for 95% of deals. **Source not recorded** = leads whose origin is `unknown` or blank (`not_provided`); in Jan–May 2018 they are 14.4% of leads (861) and convert at 21.0%, so a quarter of wins cannot be credited to a channel.

### More Findings
- May 2018 dipped to 10.0% vs 13.4% expected from channel mix (8.4% at Day 90; confirm with data owner); 4,044 fair lost leads were >30 days old at cutoff (`Lead_Dropoff`).

### Excel Workbook Guide (`excel/Olist_Funnel_Dashboard.xlsx`)
| Group | Sheets |
|---|---|
| **Read first** | `Start_Here`, `Dashboard` (8 KPI cards, 6 charts), `Insights` |
| **Analysis** | `Analysis`, `Action_Matrix`, `Lead_Dropoff`, `PivotTables` (6 native PivotTables) |
| **Decision tools** | `Impact_Calculator` (Low/Base/High dropdown), `WBR_View`, `Exceptions`, `Pilot_Scorecard` |
| **Data and checks** | `Master_Data`, `MQL_Data`, `Closed_Deals`, `Data_Notes`, `Checks` (22/22 OK) |

### Repo Map and How to Reproduce
- **Structure:** `data/` (`raw/`, `cleaned/`, `query_results/`) | `sql/` (`01`–`05`, `06`–`15`, `99_run_all.sql`, `README.md`) | `python/` (`03`–`06`, `verify_numbers.py`, notebooks) | `excel/` (`Olist_Funnel_Dashboard.xlsx`) | `dashboard/` (`olist_funnel_dashboard.html` — optional interactive demo, not part of the Excel deliverable) | `docs/` (`00`–`11`, `dive_deep_log.md`, `pilot_data_plan.md`, `statistical_appendix.md`, `interview_kit.md`) | `documents/` (v1 DOCX/PDF reports, `images/`).
- **Reproduce:** `pip install -r requirements.txt` -> `python python/06_run_sql_pipeline_sqlite.py` -> `python python/verify_numbers.py` (32/32 PASS).

### Glossary
- **MQL:** Marketing Qualified Lead.
- **Source not recorded:** `unknown` or `not_provided` origin.
- **Fair period:** Jan–May 2018 comparable window.
- **SDR:** Sales Development Rep.
- **CAC:** Customer Acquisition Cost.
- **UTM:** Urchin Tracking Module link tag.
- **Right-censoring:** Open leads closing after cutoff.
- **P75:** 75th percentile.
- **SQL / HTML:** Structured Query Language / HyperText Markup Language.

</details>
