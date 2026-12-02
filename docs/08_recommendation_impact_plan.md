# 08. Recommendation Impact and Timeline Plan

> **Truth notice:** All projected impact figures below are **estimates based on stated assumptions**, computed by [`python/04_build_olist_impact_data.py`](../python/04_build_olist_impact_data.py) and stored in `data/query_results/recommendations_impact_summary.csv`. No cost data exists in the Kaggle dataset, so where a recommendation depends on ad spend or rep cost, this document states **"cost data needed"**.
>
> **Non-overlapping & R1/R4 coincidence note:** Recommendations **overlap and must not be added together**. `R1` (`social + email` gap closure) and `R4` (Day-30 speed acceleration) both yield `31.5 / 63.0 / 94.5` by coincidence (`1,398 leads x 9.014% gap = 126.0`, matching `126` fair deals in `31–90` days). `R4` measures **speed (deals closed sooner, not extra deals)** and must never be added to `R1` or any extra-deals total.

---

## Summary Table (Top Recommendations)

| ID | Recommendation & Owner | Fair Baseline (`Jan-May 2018`) | Low / Base / High Estimate | First Signal | Confirm | Cost Note |
|---|---|---|---|---|---|---|
| **R1** | Audit lead quality & follow-up on `social` + `email` before adding budget (Marketing + Sales Mgrs) | `80` deals / `1,398` leads (`5.72%`) vs Search `14.74%` | `+31.5` (`+4.0%`) / `+63.0` (`+8.1%`) / `+94.5` (`+12.1%`) extra deals, **estimate** *(also matches `32 / 60 / 88` at `8/10/12%`)* | `30` days (`70.6%` close <=30d) | `60–90` days | Cost data needed before changing ad spend |
| **R2** | Protect Search share & check paid-search CAC before scaling (Marketing Mgr) | `430` deals / `2,918` leads (`14.74%`; `55.1%` of fair deals) | Protects core `55%` deal flow; scaling requires paid CAC vs organic baseline | `14–30` days (`13`d median) | `47–60` days (`P75` `47–49`d) | **Cost data needed** (paid search has ad spend) |
| **R3** | Make lead-source capture mandatory to eliminate `unknown` + `not_provided` (Sales / BI Ops) | `861` fair leads (`14.4%`), `181` deals (`23.2%` of fair deals) | `45.2` / `90.5` / `135.8` deals properly attributed (`25/50/75%` gap cut), **estimate** | `14` days (form check) | `30` days | Engineering/CRM config only |
| **R4** | Day-30 follow-up cadence & dedicated `wolf` / `90+` day track (Sales Mgr) | `126` fair deals in `31–90`d (`70.6%` <=30d); `wolf` `36`d median vs `13`d `cat` | **Speed (deals closed sooner, NOT extra deals):** `31.5 / 63.0 / 94.5` deals pulled inside 30d (`74.7% -> 82.8% <=30d`), **estimate** | `30` days | `60–90` days | Sales time cost needed for new win-rate lift |
| **R5–R7** | Fixed 30-day cohort tracking + May 2018 audit (R5), capture seller type/segment at MQL (R6), log SDR workload (R7) | May 2018 `10.0%` vs `13.4%` expected; `0%` pre-deal segment/rep-load tracking | Eliminates reporting distortion and unlocks stage-level & SDR conversion KPIs | `7–30` days | `30–60` days | BI/CRM instrumentation only |

---

## Detailed Recommendation Cards

### Card R1: Review Lead Quality and Follow-Up for Social & Email Before Adding Budget

| Field | Detail |
|---|---|
| **Recommendation** | Marketing Manager and Sales Manager audit lead qualification, landing-page fit, and SDR response speed on `social` (`6.28%`) and `email` (`4.03%`) before approving budget increases. |
| **Problem it solves** | Finding 3: In `Jan-May 2018`, `social` (`1,051` leads, `66` deals) and `email` (`347` leads, `14` deals) generate `23.3%` of leads (`1,398`) for only `10.2%` of closed deals (`80` of `781`). Moreover, `social` takes `23.0` median days (`P75 = 64.5` days) vs `13.0` days for Search. |
| **Lever** | Tighten landing-page qualification criteria and enforce rapid first-touch SLA on `social`/`email` MQLs rather than pouring more spend into low-converting forms. |
| **Projected impact (Low / Base / High)** | Closing `25% / 50% / 75%` of the `9.01`-point gap to Search (`14.74%`) moves combined `social + email` conversion from `5.72%` to:<br>- **Low (25% gap):** `7.98%` -> `+31.5` extra deals (`+4.0%` over `781` fair deals), **estimate**.<br>- **Base (50% gap):** `10.23%` -> `+63.0` extra deals (`+8.1%`), **estimate**.<br>- **High (75% gap):** `12.48%` -> `+94.5` extra deals (`+12.1%`), **estimate**.<br>*(Matches existing rounded `8% / 10% / 12%` illustration = `+32 / +60 / +88` extra deals.)* |
| **How the estimate is calculated** | `baseline_leads (1,398) x (5.72% + gap_to_search (9.01%) x gap_closure_share) - baseline_deals (80)`. |
| **Assumptions** | - Fair-period counts (`1,398` leads, `80` deals; Search `14.74%`) *(from the data)*.<br>- `25% / 50% / 75%` gap closure achievable via qualification/follow-up *(assumption, to be validated)*.<br>- **Cost data needed before any budget change:** no spend or CAC table exists, so profit impact cannot be calculated. |
| **Time to first signal** | `30` days (in the fair period `70.6%` of closed deals close within 30 days; `social` median is `23` days, `email` median is `19.5` days). |
| **Time to confirm** | `60 to 90` days (`social` P75 is `64.5` days and `13.2%` of all fair deals take `> 90` days). |
| **Input metric (leading)** | Share of `social`/`email` MQLs contacted within `24` hours; share passing landing-page qualification check. |
| **Output metric (lagging)** | Fixed-window `30`-day conversion rate for `social` (`59.1%` of wins within 30d) and `email` (`71.4%`). |
| **How to validate** | 50/50 split test on incoming `social` and `email` MQLs over a `60`-day intake cohort tracked through Day 30 and Day 60. Success: `30`-day cohort conversion rises from `~3.8%` to `>= 5.5%`. Stop rule: SDR workload rises > `20%` with zero Day-30 lift. |
| **Main risk** | Stricter form qualification cuts raw MQL volume, alarming teams measured on MQL count; mitigate by shifting Marketing KPIs from raw MQLs to qualified 30-day deals. |

---

### Card R2: Protect Search Engine & Verify Paid-Search CAC Before Scaling

| Field | Detail |
|---|---|
| **Recommendation** | Marketing Manager protects Search lead quality and links ad-spend data to evaluate `paid_search` (`14.81%`) CAC against `organic_search` (`14.69%`) before increasing paid budget. |
| **Problem it solves** | Finding 2: Search delivers `48.6%` of fair-period leads (`2,918` of `5,998`) and `55.1%` of closed deals (`430` of `781`). |
| **Lever** | Preserve organic SEO landing pages and gate paid-search budget expansion on verified CAC. |
| **Projected impact (Low / Base / High)** | **Cost data needed:** `paid_search` converts identically to `organic_search` (`14.81%` vs `14.69%`), so volume expansion without CAC risks unprofitable deals. Protects `55%` core deal supply; exact net deal gain depends on marginal CPC/CAC. |
| **How the estimate is calculated** | Fair-period share (`430 / 781 = 55.1%`) from `data/cleaned/lead_master.csv`. |
| **Assumptions** | - Paid and organic Search counts *(from the data)*.<br>- **Cost data needed:** ad spend per click/MQL *(missing, must come from ad platform export)*. |
| **Time to first signal** | `14` days (Search median time to close is `13.0` days). |
| **Time to confirm** | `47–60` days (Search P75 is `46.8–48.5` days). |
| **Input metric (leading)** | Search share of fair-period leads (`>= 48.0%`) and paid-search CAC tracking completeness (`100%`). |
| **Output metric (lagging)** | Search `30`-day cohort conversion % and CAC per closed seller. |
| **How to validate** | Back-test 3 months of Google Ads spend against `mql_id` wins; scale keywords where CAC < seller LTV payback target. |
| **Main risk** | Expanding broad-match paid keywords lowers conversion rate; mitigate with weekly landing-page conversion monitoring. |

---

### Card R3: Fix Lead-Source Tracking (`unknown` and `not_provided`)

| Field | Detail |
|---|---|
| **Recommendation** | Sales / BI Operations make UTM source/origin capture mandatory on all landing-page forms and CRM imports. |
| **Problem it solves** | Finding 4: `14.4%` of fair-period leads (`861` of `5,998`: `813` `unknown` + `48` `not_provided`; `14.5%` all months) are unattributed yet convert at `21.0%` (`181` fair deals, `23.2%` of fair wins). |
| **Lever** | Enforce client-side UTM persistence + required origin field with fallback referrer parsing. |
| **Projected impact (Low / Base / High)** | Reducing unknown/blank share by `25% / 50% / 75%` recovers channel attribution on **Low:** `215` leads / `45.2` deals; **Base:** `431` leads / `90.5` deals; **High:** `646` leads / `135.8` deals in a 5-month window (**estimate**, attribution recovery rather than net new deals). |
| **How the estimate is calculated** | `Fair unknown+not_provided deals (181) x attribution recovery share (25% / 50% / 75%)`. |
| **Assumptions** | - `861` unattributed fair leads and `181` deals *(from the data)*.<br>- Form validation and UTM tagging capture `25%–75%` of missing origins *(assumption, to be validated)*. |
| **Time to first signal** | `14` days (field completeness is observable immediately on incoming MQLs; `unknown` median close is `10` days). |
| **Time to confirm** | `30` days (`unknown` P75 is `25.0` days; `76.8%` close within 30 days). |
| **Input metric (leading)** | Share of new weekly MQLs with `unknown` or `not_provided` origin (target `<= 2.0%` vs `14.4%` baseline). |
| **Output metric (lagging)** | Share of closed deals attributable to a named marketing channel (`>= 98%`). |
| **How to validate** | Audit 14 days of incoming MQL forms after deployment. Stop rule: form submission rate drops > `2%` if validation blocks users without hidden-field fallback. |
| **Main risk** | Required visible dropdowns frustrate users; mitigate by capturing UTM/referrer in hidden fields rather than user-facing dropdowns. |

---

### Card R4: Day-30 Follow-Up Cadence & Dedicated Track for `wolf` / `90+` Day Leads

| Field | Detail |
|---|---|
| **Recommendation** | Sales Manager institutes a mandatory Day-30 review/nudge on open leads and routes `wolf`-profile leads (`36`-day median) to a dedicated longer-cycle nurture workflow. |
| **Problem it solves** | Findings 5 & 6: In `Jan-May 2018`, `70.6%` (`551 / 780`) of deals close within 30 days (`12.5`-day median), `16.2%` (`126`) take `31–90` days, and `13.2%` (`103`) take `> 90` days. `wolf` deals take `36.0` median days vs `13.0` (`cat`) and `10.0` (`eagle`). |
| **Lever** | Automated Day-14 and Day-30 CRM reminders for active leads + early tagging of `wolf` behaviour traits for senior consultative handoff. |
| **Projected impact (Low / Base / High)** | Accelerating `25% / 50% / 75%` of the `126` fair-period `31–90` day deals into `<= 30` days pulls **Low:** `31.5` deals (`<=30d` share `74.7%`); **Base:** `63.0` deals (`78.7%`); **High:** `94.5` deals (`82.8%`) inside 30 days (**estimate**; incremental win-rate lift requires rep-capacity and loss-reason logging). |
| **How the estimate is calculated** | `31-90d fair deals (126) x acceleration share (25% / 50% / 75%)`. |
| **Assumptions** | - Fair-period days-to-close counts (`551` `<=30d`, `126` `31–90d`, `103` `>90d`) *(from the data)*.<br>- **Cost/stage data needed:** sales rep capacity and lost-lead reasons are missing, so new deal-win uplift is not invented. |
| **Time to first signal** | `30` days (direct change in `<= 30`-day closure share). |
| **Time to confirm** | `60 to 90` days (captures full `31–90` day cohort window). |
| **Input metric (leading)** | Share of open MQLs receiving a logged Day-30 follow-up touch (`>= 90%` target). |
| **Output metric (lagging)** | Share of closed deals closing within `30` days (baseline `70.6%`) and median days to close (`12.5`d). |
| **How to validate** | A/B test Day-14/Day-30 CRM nudges by SDR team over 60 days. Stop rule: SDR call volume exceeds capacity SLA without shortening median days. |
| **Main risk** | `behaviour_profile` is currently logged only on closed deals (`21%` missing); mitigate via R6/R7 by logging lead traits at qualification. |

---

### Cards R5–R7: Governance, Pipeline & Instrumentation Enablers

| ID | Recommendation & Owner | Problem Solved | Lever | Estimated Effect & Timeline |
|---|---|---|---|---|
| **R5** | Investigate May 2018 dip (`10.0%` vs `13.4%` expected) with data owner and adopt fixed 30-day cohort reporting (BI Team) | Naive all-period rate (`10.5%`) and late-2017 artifacts distort trends | Standardise `30`-day maturity cohort KPI in WBR (`sql/05` A5) | Prevents misallocation from truncated windows; confirm in `30` days |
| **R6** | Capture `lead_type` and `business_segment` at MQL intake (Sales Operations) | Currently logged only on `842` won deals, preventing segment conversion rates | Add 2 required intake fields at SDR qualification | Unlocks conversion rate by seller size/segment; `14–30` days post-release |
| **R7** | Log MQLs assigned per SDR (`sdr_id`) alongside won deals (Sales Manager) | Currently only won deals show `sdr_id` (`4b339f95` has `140` deals), hiding rep conversion rates | Log `sdr_id` at lead assignment in CRM | Enables fair SDR coaching and workload balancing; `30` days post-release |
