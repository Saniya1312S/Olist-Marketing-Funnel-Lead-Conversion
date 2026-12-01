# 09. Metrics Dictionary and Weekly Business Review (WBR) View

> Defines Olist funnel KPIs, separates **input metrics** (levers controlled by Marketing, Sales, and BI Ops) from **output metrics** (seller conversion results), and sets Red / Amber / Green thresholds grounded in `Jan-May 2018` (`data/query_results/wbr_metrics_baseline.csv`).

---

## 1. Metric Dictionary

| Metric Name | Type | Formula | Source | Owner | Refresh |
|---|---|---|---|---|---|
| **30-Day Cohort Conversion %** | Output | `Deals closed within 30 days of first contact / Total MQLs in cohort * 100` | `lead_master.csv` / SQL A5 | Marketing & Sales Managers | Weekly (WBR) |
| **Fair-Period Channel Conversion %** | Output | `Channel Closed Deals / Channel MQLs (Jan-May 2018+) * 100` | SQL Q04 / `Action_Matrix` | Marketing Manager | Weekly (WBR) |
| **Social + Email Conversion %** | Output | `Closed Deals (social + email) / MQLs (social + email) * 100` | `Action_Matrix` / `Impact_Calculator` | Marketing Manager | Weekly (WBR) |
| **Share Closed Within 30 Days %** | Output | `Deals with days_to_close <= 30 / Valid closed deals * 100` | SQL A4 (`70.6%` fair baseline) | Sales Manager | Weekly (WBR) |
| **Unknown / Blank Source Share %** | Input | `(unknown + not_provided MQLs) / Total MQLs * 100` | `Action_Matrix` (`14.4%` fair) | Sales / BI Operations | Weekly (WBR) |
| **Search Share of Leads %** | Input | `(organic_search + paid_search MQLs) / Total MQLs * 100` | `Action_Matrix` (`48.6%` fair) | Marketing Manager | Weekly (WBR) |
| **Day-30 Open-Lead Follow-Up SLA %** | Input | `Open MQLs contacted by Day 30 / Total MQLs reaching Day 30 * 100` | CRM activity log (To-Be) | Sales Manager | Weekly (WBR) |
| **MQL Seller-Type & Segment Capture %** | Input | `MQLs with non-null lead_type & business_segment at intake / Total MQLs * 100` | CRM intake form (To-Be) | Sales Operations | Weekly (WBR) |

---

## 2. Weekly Business Review (WBR) Layout

| Metric Type | Metric Name | Fair Baseline (`Jan-May 2018`) | Target Direction | Green | Amber | Red |
|---|---|---:|---|---|---|---|
| **Input** | Unknown / Blank Source Share % | `14.4%` *(all: `14.5%`)* | Down | `<= 2.0%` | `2.1% – 5.0%` | `> 5.0%` |
| **Input** | Search Share of Leads % | `48.6%` | Hold / Up | `>= 48.0%` | `40.0% – 47.9%` | `< 40.0%` |
| **Input** | Day-30 Open-Lead Follow-Up SLA % | `0.0%` *(not yet logged)* | Up | `>= 90.0%` | `75.0% – 89.9%` | `< 75.0%` |
| **Input** | MQL Segment & Type Capture % | `0.0%` *(logged at win only)* | Up | `>= 95.0%` | `85.0% – 94.9%` | `< 85.0%` |
| **Output** | 30-Day Cohort Conversion % | `9.2%` *(`551 / 5,998`)* | Up | `>= 9.5%` | `7.5% – 9.4%` | `< 7.5%` |
| **Output** | Social + Email Conversion % | `5.7%` *(`80 / 1,398`)* | Up | `>= 9.0%` | `6.5% – 8.9%` | `< 6.5%` |
| **Output** | Share Closed Within 30 Days % | `70.6%` *(`551 / 780`)* | Up | `>= 75.0%` | `65.0% – 74.9%` | `< 65.0%` |

### Threshold Logic
- **30-Day Cohort Conversion %:** Jan–Apr 2018 averaged `8.4%–11.0%` (`9.7%` combined), while May 2018 dipped to `7.1%` (`7.06%`). Thus `< 7.5%` triggers a Red data/funnel dive-deep immediately at day 30 without waiting 90 days.
- **Social + Email Conversion %:** Baseline is `5.72%`; reaching `>= 9.0%` achieves ~`36%+` gap closure toward Search (`14.74%`).
- **Unknown / Blank Share %:** Every month above `5.0%` hides high-intent conversions (`20.7%` fair conversion in `unknown`) and distorts channel ROI once spend data is connected.
