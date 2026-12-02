# Power BI Build Guide (Not Built Yet)

> **Status: guide and spec only.** No `.pbix` file is in this repo (`Power BI: not built yet`). Build it in Desktop using this spec, export page screenshots to `documents/images/`, and only then claim a built Power BI dashboard in the README or resume.

---

## 1. Data Model & Tables

| Table | Source CSV | Grain | Relationship |
|---|---|---|---|
| `Leads` | `data/cleaned/lead_master.csv` | 1 row per MQL (`8,000` rows) | Primary fact table |
| `Channel_Time_To_Result` | `data/query_results/channel_action_time_to_result.csv` | 1 row per channel (`11` rows) | Many-to-one on `origin` (`Channel_Time_To_Result[origin]` -> `Leads[origin]`) |
| `Recommendations_Impact` | `data/query_results/recommendations_impact_summary.csv` | 1 row per Rec ID × Scenario (`9` rows) | Disconnected scenario table |
| `WBR_Metrics` | `data/query_results/wbr_metrics_baseline.csv` | 1 row per WBR KPI (`7` rows) | Disconnected scorecard table |

### Power Query & Modeling Setup on `Leads`
- Set `first_contact_date` and `won_day` to Date; `converted_flag`, `days_to_close`, and `closed_within_30d` to Whole Number.
- Calculated columns (or Power Query columns already in `lead_master.csv`):
```DAX
Period = IF(Leads[first_contact_date] < DATE(2018,1,1), "Jun-Dec 2017", "Jan-May 2018")
Channel Group = SWITCH(TRUE(),
    Leads[origin] IN {"organic_search","paid_search"}, "Search",
    Leads[origin] IN {"social","email"}, "Social + email",
    Leads[origin] IN {"unknown","not_provided"}, "Unknown / blank",
    "Other known")
Days Band = SWITCH(TRUE(), ISBLANK(Leads[days_to_close]), BLANK(),
    Leads[days_to_close] <= 7, "1) 0-7", Leads[days_to_close] <= 30, "2) 8-30",
    Leads[days_to_close] <= 90, "3) 31-90", "4) 90+")
```

---

## 2. DAX Measures (with Plain-English Meanings)

```DAX
Leads = COUNTROWS(Leads)
-- Total Marketing Qualified Leads (8,000 all months; 5,998 fair period).

Closed Deals = SUM(Leads[converted_flag])
-- Total won seller sign-ups (842 all months; 781 fair period).

Conversion Rate = DIVIDE([Closed Deals], [Leads])
-- Share of MQLs that sign up (10.5% all months; 13.0% fair period).

Conversion Jan-May 2018 = CALCULATE([Conversion Rate], Leads[cohort_period] = "Jan-May 2018")
-- Fair benchmark conversion excluding incomplete 2017 deal recording.

30-Day Cohort Conversion % =
DIVIDE(CALCULATE(SUM(Leads[closed_within_30d]), Leads[cohort_period] = "Jan-May 2018"),
       CALCULATE(COUNTROWS(Leads), Leads[cohort_period] = "Jan-May 2018"))
-- Fixed-window 30-day conversion so newer months are compared fairly (9.2% fair baseline).

Median Days to Close = MEDIAN(Leads[days_to_close])
-- Typical sales cycle (14.0d all months; 12.5d fair period).

Average Days to Close = AVERAGE(Leads[days_to_close])
-- Mean sales cycle (48.5d all months; 35.7d fair period).

Closed Within 30 Days % =
DIVIDE(CALCULATE(COUNTROWS(Leads), Leads[days_to_close] <= 30),
       CALCULATE(COUNTROWS(Leads), NOT ISBLANK(Leads[days_to_close])))
-- Share of closed deals completed in <=30 days (65.9% all; 70.6% fair).

Over 90 Days % =
DIVIDE(CALCULATE(COUNTROWS(Leads), Leads[days_to_close] > 90),
       CALCULATE(COUNTROWS(Leads), NOT ISBLANK(Leads[days_to_close])))
-- Slow-tail deal share (17.8% all; 13.2% fair).

Share of Leads = DIVIDE([Leads], CALCULATE([Leads], ALL(Leads[origin])))
Share of Deals = DIVIDE([Closed Deals], CALCULATE([Closed Deals], ALL(Leads[origin])))
Volume-Value Gap (pts) = ([Share of Deals] - [Share of Leads]) * 100
-- Positive = high-efficiency channel; negative = volume without value.

Est Extra Deals (Selected Scenario) =
SUM(Recommendations_Impact[extra_or_impacted_deals_est])
-- Estimated additional or accelerated deals for the selected Low/Base/High slicer.
```

---

## 3. Page Specifications

| Page | Purpose | Visuals | Slicers | Question Answered | Rec Supported |
|---|---|---|---|---|---|
| **1. Executive Overview** | Funnel health & recording warning | 6 KPI cards (`8,000 / 842 / 10.5% / 13.0% / 12.5d / 70.6%`), Funnel chart, Monthly cohort combo (`Leads` + `30-Day Cohort Conv %`), Warning box on pre-Dec 2017 recording | `cohort_period`, `origin`, `first_contact_month` | How healthy is the funnel in the fair window vs all months? | R5 |
| **2. Channel & Time-to-Result** | Budget & speed triage | Clustered bar (`Share of Leads` vs `Share of Deals`), `Channel_Time_To_Result` table (`conv_fair_pct`, `gap_to_search_pts`, `median_days_fair`, `p75_days_fair`, `recommended_action`), Days-band column chart | `cohort_period`, `Channel Group` | Which channels should scale, review, or fix tracking, and how fast do they close? | R1, R2, R3, R4 |
| **3. Recommendations & Impact** | What-if upside & pilot plan | Bar chart (`extra_or_impacted_deals_est` by `rec_id` and `scenario`), Card (`Est Extra Deals`), Matrix with `first_signal_days`, `confirm_days`, `cost_note` | `Recommendations_Impact[scenario]` (`Low / Base / High`) | How many extra deals could R1–R4 deliver, and when do we know? | R1, R3, R4 |
| **4. WBR View (Weekly Business Review)** | Input vs output governance | Input Metrics table (`Unknown Share %`, `Search Share %`, `Day-30 SLA %`, `MQL Capture %`), Output Metrics table (`30-Day Cohort Conv %`, `Social+Email Conv %`, `<=30d Share %`) with Green/Amber/Red thresholds from `WBR_Metrics` | `first_contact_month`, `Channel Group` | Are operational inputs on track before output conversion dips? | R1, R3, R5, R6, R7 |

---

## 4. Build & Publish Checklist (Desktop)
- [ ] Load `lead_master.csv`, `channel_action_time_to_result.csv`, `recommendations_impact_summary.csv`, and `wbr_metrics_baseline.csv`.
- [ ] Build measures above and verify unfiltered cards read `8,000 / 842 / 10.5% / median 14 / average 48.5` (and `5,998 / 781 / 13.0% / median 12.5` on `Jan-May 2018`).
- [ ] Build Pages 1–4 and sync `cohort_period`, `origin`, `first_contact_month` slicers across Pages 1–2.
- [ ] Save `powerbi/Olist_Funnel_Dashboard.pbix` and export screenshots to `documents/images/`.
- [ ] Only after completing above steps, update README Dashboard section from `"Power BI: not built yet"`.
