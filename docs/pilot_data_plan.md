# Pilot Data Plan & Channel Readiness — From Clicks to Customers

## 1. Pre-Pilot Data Plan (`R4`: Day-30 Follow-Up & `wolf` Nurture Track)

| Item | Specification |
|---|---|
| **Pilot objective** | Test whether structured Day-14 / Day-30 SDR follow-ups and early `wolf`-profile routing pull `31–90` day deals inside `30` days. |
| **Control vs Treatment** | 50/50 SDR-team split on incoming `Jan-May`-style qualified leads (`Control`: standard ad-hoc follow-up; `Treatment`: automated Day-14/30 CRM tasks + `wolf` senior handoff). |
| **Primary metrics** | **Output:** Share Closed Within 30 Days % (fair baseline `70.6%`, target `78.7%` Base) and `30`-Day Cohort Conversion % (`9.2%` baseline). **Input:** Day-30 Open-Lead Follow-Up SLA % (`>= 90%` target). |
| **Collection method** | Log `mql_id`, `sdr_id`, contact timestamps, `lead_behaviour_profile` at intake, and `won_date` into `olist_mart.pilot_scorecard_view` (`sql/14_pilot_scorecard.sql`). |
| **Duration** | First signal at `30` days (`70.6%` of wins close `<= 30`d); confirmation at `60–90` days (captures `31–90`d window). |
| **Success criteria** | `<= 30`d closure share reaches `>= 75%` without reducing overall `60`-day conversion. |
| **Stop rule** | Pause if SDR call backlog exceeds `48` hours or `30`-day conversion drops `> 1.5` pts below Control. |
| **Owner** | Sales Manager (execution) + BI Operations (weekly `Pilot_Scorecard` readout). |

---

## 2. Channel Readiness Table

| Channel Group | Fair Leads (`Jan-May 2018`) | Fair Conv % | Fair Median Days | Readiness Status | Rationale |
|---|---:|---:|---:|---|---|
| **Search** (`organic_search`, `paid_search`) | `2,918` (`48.6%`) | `14.7%` | `13.0`d | **Ready to Protect / Scale (check paid CAC)** | High volume and top conversion; requires ad-spend linkage before increasing paid bids (`R2`). |
| **Unknown / Blank** (`unknown`, `not_provided`) | `861` (`14.4%`) | `21.0%` | `10.0`d | **Ready for Tracking Fix (`R3`)** | High-converting traffic (`181` deals) hidden by missing UTM/referrer capture. |
| **Social + Email** (`social`, `email`) | `1,398` (`23.3%`) | `5.7%` | `23.0`d / `19.5`d | **Not Ready to Scale — Audit First (`R1`)** | `24.5%` of all lost leads (`1,753`); slow close (`social` `P75 = 64.5`d). |
| **Small Known** (`referral`, `display`, `other`, `other_publicities`) | `441` (`7.4%`) | `7.7%` | `9–35`d | **Watch Only** | Small samples (`< 100` to `211` fair leads); wide confidence intervals. |
