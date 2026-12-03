# 11. Metric & Dimension Catalogue, Data Roadmap, and 30/60/90-Day Plan

## 1. Metric & Dimension Catalogue

| Item | Kind | Formula / Grain | Source | Owner |
|---|---|---|---|---|
| `Conversion Rate %` | Metric (Output) | `SUM(converted_flag) / COUNT(*)` (per MQL) | `data/raw/*.csv` | Marketing & Sales |
| `30-Day Cohort Conv %` | Metric (Output) | `SUM(closed_within_30d) / COUNT(*)` (per intake cohort) | `lead_master.csv` | BI / Marketing |
| `Median Days to Close` | Metric (Output) | `MEDIAN(won_day - first_contact_date)` (`>= 0` only) | `lead_master.csv` | Sales Manager |
| `Unknown Source Share %` | Metric (Input) | `COUNT(origin IN ('unknown','not_provided')) / COUNT(*)` | `lead_master.csv` | Sales / BI Ops |
| `origin` / `channel_group` | Dimension | `Search`, `Social + email`, `Unknown / blank`, `Other known` | `dim_channel` | Marketing |
| `cohort_period` | Dimension | `Jun-Dec 2017` vs `Jan-May 2018` (fair benchmark) | `dim_cohort_period` | BI Team |

---

## 2. Data Roadmap (Now vs Later)

| Now (Supported by Current Data) | Later (Required Instrumentation Asks) |
|---|---|
| Fair-period (`Jan-May 2018`) & 30-day cohort conversion | **Ad spend & CPC/CAC per channel** (unlocks ROI on `paid_search`) |
| Channel Action Matrix & Time-to-Result percentiles | **Middle-funnel SDR/SR timestamps** (shows exact drop-off stage) |
| Lost-lead count & aging (`>30 / >60 / >90`d) | **Lost-lead reason & SDR assignment (`sdr_id`) at MQL** (`R7`) |
| Behaviour-profile cycle comparison (`wolf` vs `cat`) | **Seller type & segment logged at intake** (`R6`) |

---

## 3. 30 / 60 / 90-Day Rollout Plan

| Phase | Milestones | Owner | Dependencies | Key Risk |
|---|---|---|---|---|
| **Days 1–30** | Deploy mandatory UTM/source capture (`R3`); confirm Dec 2017 & May 2018 logging with data owner (`R5`); launch `WBR_View` & `Exceptions`. | Sales/BI Ops + BI Team | Web form & CRM deploy | Form abandonment if dropdown is visible (use hidden fields) |
| **Days 31–60** | Launch `social` + `email` qualification audit (`R1`) and Day-30 follow-up pilot (`R4`); link Google/Meta ad spend for CAC (`R2`). | Marketing + Sales Mgrs | Finance/ad-platform export | Teams optimising raw MQL count over 30d deals |
| **Days 61–90** | Read out `60–90`d confirmation on `R1` & `R4` pilots; enforce `R6`/`R7` intake fields; scale winning qualification rules. | Sales Ops + Leadership | 60d mature cohort data | Right-censoring on latest cohort |
