# Interview Kit — Olist Marketing Funnel & Lead Conversion Analysis

> Prepared for Amazon-style Business Analyst interviews (Working Backwards, Dive Deep, Earn Trust, Input vs Output Metrics).

---

## 1. 30-Second Pitch

> "Only `10.5%` of Olist's `8,000` marketing leads become sellers, but headline numbers hide two data traps: the data suggests deal recording is incomplete before December 2017 (first deal `5 Dec 2017`), which artificially drags 2017 conversion to `3.0%` and inflates the sales cycle. Using the fair `Jan-May 2018` period (`13.0%` conversion, `12.5`-day median), Search drives `55%` of deals (`14.7%`), while Social (`6.3%`) and Email (`4.0%`) lag and Social takes nearly twice as long to close (`23` days). I recommended auditing Social/Email quality first and fixing `14.4%` unattributed tracking (`21.0%` conversion), estimating `32 to 95` additional deals under `25%–75%` gap closure, confirmed over `60–90` days."

---

## 2. Two-Minute Story (STAR Format)

- **Situation:** Olist relies on marketing leads (`MQLs`) to onboard marketplace sellers, yet only `842` of `8,000` leads convert and teams have limited ad budget and sales rep time.
- **Task:** Identify which channels generate real seller sign-ups, set reliable sales-cycle timing for follow-up, and uncover any data distortions before recommending budget shifts.
- **Action:**
  1. Left-joined `8,000` MQLs and `842` closed deals in Python and MySQL 8 without deleting rows (preserving `60` blank origins as `not_provided` and isolating `1` negative-day deal from timing stats).
  2. Built `21` SQL queries (`04` + `05` showcase with CTEs, window functions, recursive calendar spine, cohorts, percentiles), an Excel workbook (`6` native PivotTables, `6` charts, `Action_Matrix`, `Impact_Calculator`, `WBR_View`, and `22` automated checks), and a filterable HTML dashboard.
  3. Caught two connected traps from the December 2017 recording start: `Jun-Dec 2017` looked artificially weak (`3.05%` vs `13.02%`) and inflated the all-months `90+` day tail (`17.8%` vs `13.2%` fair period, `48.5` mean days vs `35.7`). Also built a Channel Time-to-Result matrix showing `social` closes at median `23` days (`P75 = 64.5` days) vs `13` days for Search.
- **Result (Estimated):** Recommended fixing lead-source tracking (`14.4%` fair leads converting at `21.0%`), auditing Social/Email qualification before adding spend, protecting Search while checking paid CAC, and setting a Day-30 follow-up cadence. Using a `25% / 50% / 75%` gap-closure model toward Search (`14.7%`), I estimated Social and Email improvements could add `32 / 63 / 95` deals (`+4.0% / +8.1% / +12.1%` over `781` fair deals), with first signal in `30` days (`70.6%` close `<= 30`d) and confirmation in `60–90` days.

---

## 3. Five Likely Follow-Up Questions & Model Answers

1. **Q: Why did you call `Jan-May 2018` the "fair" benchmark instead of reporting `10.5%`?**
   - **A:** Because the first `won_date` is `5 December 2017`, suggesting deal recording is incomplete before December 2017 (to be confirmed with the data owner). Consequently `Jun-Nov 2017` leads only appear as wins if they closed unusually late (median `216` days!), dragging overall conversion down to `10.5%` and inflating `90+`-day deals from `13.2%` to `17.8%`. Using `Jan-May 2018` (`13.0%`) compares like-for-like cohorts.
2. **Q: `unknown` converts at `20.7%` in the fair period—should Marketing spend more on it?**
   - **A:** No. `unknown` (`813` fair leads) and `not_provided` (`48` fair leads) are missing attribution tags, not a buyable channel. Because they deliver `23.2%` of fair deals (`181` of `781`), making UTM/source capture mandatory (`R3`) is the highest-confidence operational fix so Marketing knows which real channel deserves credit.
3. **Q: How did you set the "days to first signal" and "days to confirm" without guessing?**
   - **A:** Directly from the fair-period days-to-close distribution (`SQL A4` & `Action_Matrix`): `70.6%` of fair deals close within `30` days (`12.5`d median, `P75 = 38`d, `P90 = 111`d). For `social` specifically (`23`d median, `P75 = 64.5`d), `30` days gives a reliable early signal and `60–90` days captures `~75%+` of cohort conversions.
4. **Q: Paid search converts at `14.8%` vs organic search `14.7%`. Should Olist double paid search budget?**
   - **A:** Not until Finance/Marketing links ad spend. Conversion rate tells you volume per lead, not customer acquisition cost (`CAC`) or payback. `R2` explicitly states **"cost data needed"** before scaling paid search.
5. **Q: What happened in May 2018 (`10.0%` conversion vs `13.5%–14.5%` in Jan–Apr)?**
   - **A:** I tested whether channel mix caused it (`python/03_statistical_tests.py`): applying Jan–Apr channel rates to May's lead mix predicted `13.4%`, not `10.0%`. And SQL `A5` showed May stayed lower at day 30 (`7.1%`), day 60 (`7.8%`), and day 90 (`8.4%`), ruling out right-censoring alone. I flagged it as an open question for the data owner rather than inventing a story.

---

## 4. What Went Wrong / What I Would Do Differently

1. **First-version PDF report lag:** The written Word/PDF report (`documents/`) covered findings 1–8 from v1 before the fair-period days-to-close audit and May 2018 mix check were added; I documented that gap openly rather than hiding it.
2. **Power BI build deferred:** Focused on Excel PivotTables + interactive HTML first, leaving Power BI as a documented build guide (`powerbi/POWERBI_BUILD_GUIDE.md`) rather than half-building an unverified `.pbix`.
3. **Observational & missing-stage limits:** With only MQL and Won stages (no SDR call logs or ad spend), I could measure *where* funnel differences occur but not *cost* or *which middle stage* drops `social` leads.

---

## 5. Resume Bullets (Estimation & Pilot Framing)

- Audited `8,000` marketing leads and `842` seller deals in Python, MySQL 8 (`21` queries), and Excel, uncovering a pre-December 2017 deal-recording gap that understated baseline conversion (`10.5%` vs `13.0%` fair period) and inflated `90+`-day cycle share (`17.8%` vs `13.2%`).
- Built a Channel Action Matrix with Time-to-Result percentiles in Excel (`6` native PivotTables, `6` charts, `22` automated checks) and an interactive HTML dashboard, showing Search generates `55%` of deals (`14.7%`) while Social lags (`6.3%`, `23`-day median close) and `14.4%` unattributed leads convert at `21.0%`.
- Estimated via a gap-closure model that fixing Social/Email qualification (`25%–75%` gap toward Search) could yield `32 to 95` incremental seller deals (`+4.0%` to `+12.1%`) over a 5-month intake cohort, validated via a `30`-day signal / `60–90`-day holdout design.

---

## 6. Amazon Leadership Principles Mapping

1. **Dive Deep:** Refused to accept the `3.0%` 2017 conversion rate or `17.8%` slow-deal tail at face value; traced both to the `5 Dec 2017` first deal date, ran a cohort close curve (`SQL A5`), and ran a channel-mix counterfactual for the May 2018 dip (`10.0%` vs `13.4%` expected).
2. **Earn Trust:** Framed December 2017 carefully (*"data suggests incomplete recording; to be confirmed with data owner"*), kept `unknown` separate from buyable channels, explicitly flagged `"cost data needed"` on paid search instead of inventing CAC, and kept `"Power BI: not built yet"` honest.
3. **Insist on the Highest Standards:** Built a `22`-test self-reconciling `Checks` sheet in Excel (`GETPIVOTDATA` + `SUMIFS` + `Action_Matrix` checks) plus `verify_numbers.py` so every headline number reconciles across Python, SQL, Excel, and HTML.
