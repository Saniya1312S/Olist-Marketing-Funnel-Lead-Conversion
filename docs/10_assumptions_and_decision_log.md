# 10. Assumptions and Decision Log — Olist Marketing Funnel

Every analytical choice, data-cleaning rule, and modelling assumption is logged below.

---

## 1. Data & Analytical Decisions

| ID | Decision | Alternative Considered | Reason for Choice | Status |
|---|---|---|---|---|
| **D1** | Kept `60` blank `origin` rows and labelled them `not_provided` rather than deleting or merging with `unknown`. | Drop blanks or merge into `unknown` | Preserves all `8,000` MQLs and separates form/ETL nulls (`not_provided`, `27.1%` fair conversion) from tagged `unknown` (`20.7%`). | Confirmed in `lead_master.csv` & SQL `03` |
| **D2** | Excluded `1` deal won before `first_contact_date` (`days_to_close < 0`) from days-to-close calculations (`841` valid) while keeping it in conversion counts (`842`). | Drop the row completely or clamp to `0` | Keeps conversion totals exact (`842 / 8,000`) without distorting sales-cycle stats. | Confirmed in SQL `04` Q07 & `03_statistical_tests.py` |
| **D3** | Kept `105` slow outlier deals above the IQR fence (`> 130` days; `12.5%` of closed deals) rather than trimming them. | Winsorize or drop slow outliers | They are real won deals; trimming would artificially shorten the sales cycle. | Confirmed in `02_eda_and_visuals.ipynb` |
| **D4** | Reported `Jan-May 2018` (`5,998` leads, `781` deals, `13.0%`) as the primary fair benchmark alongside all-months (`10.5%`). | Use all-months average only | The data suggests deal recording is incomplete before December 2017 (first deal `5 Dec 2017`); to be confirmed with the data owner. Mixing periods understates conversion and inflates cycle length (`216`d median in 2017). | Confirmed across SQL, Excel, HTML |
| **D5** | Kept `declared_monthly_revenue` (`0` for `95%` of deals) and `92%`-blank questionnaire fields out of KPI/ROI claims. | Impute revenue or estimate seller LTV | Imputing `95%` zeros would fabricate business value. | Logged in Data Dictionary & README |
| **D6** | Used median (`14.0`d all / `12.5`d fair) and `<=30d` / `>90d` shares instead of mean alone (`48.5`d / `35.7`d). | Mean days to close only | Distribution is strongly right-skewed (`2.29`), so median represents the typical seller. | Confirmed in `statistical_appendix.md` |
| **D7** | Framed `unknown` (`20.7%` fair) as a **tracking fix (`R3`)**, never as a channel to buy more of. | Recommend increasing `unknown` budget | "Unknown" is missing attribution, not an acquirable ad platform. | Enforced in `Action_Matrix` & `08` |
| **D8** | Used fixed-window `30`-day cohort conversion (`SQL A5`) to evaluate May 2018 (`7.1%` vs `8.4%–11.0%` Jan–Apr). | Compare raw cumulative conversion | Older cohorts have more days to mature; fixed 30-day window guarantees fair month-on-month comparison. | Confirmed in `sql/05` A5 |

---

## 2. Business Assumptions (To Be Validated With Olist)

| ID | Assumption | Default Used | Why Needed | How to Validate |
|---|---|---|---|---|
| **A1** | Incomplete deal logging before Dec 2017 | Treated `Jun-Dec 2017` (`3.05%`) as incomplete recording | First `won_date` is `5 Dec 2017`; `Jun-Nov 2017` deals only appear if closed late. | Confirm CRM migration / launch date with data owner. |
| **A2** | Gap-closure shares for `social + email` (`R1`) | `25% / 50% / 75%` of gap to Search (`14.74%`) -> `8.0% / 10.2% / 12.5%` | Models realistic partial improvement without assuming social equals high-intent search. | 60-day qualification & speed-to-lead split test. |
| **A3** | Attribution recovery (`R3`) and Day-30 acceleration (`R4`) | `25% / 50% / 75%` editable in `Impact_Calculator` | Quantifies operational impact without inventing missing ad spend or rep cost. | Form UTM audit (`14`d) and SDR follow-up A/B test (`60`d). |
| **A4** | Missing cost, revenue, and SDR lead-count data | Explicitly labelled `"cost data needed"` | Kaggle tables exclude CPC/CAC, seller GMV, and MQLs per rep. | Connect ad-platform spend and CRM stage logs before budget shifts. |
