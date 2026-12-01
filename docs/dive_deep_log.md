# Dive Deep Log — From Clicks to Customers

Real data-quality and reporting traps uncovered and verified from `data/raw/*.csv`.

---

## Issue: Pre-December 2017 Deal-Recording Gap & Cycle-Length Inflation

| Stage | Detail |
|---|---|
| **Symptom** | `Jun-Dec 2017` leads convert at only `3.0%` (`61 / 2,002`) vs `13.0%` (`781 / 5,998`) in `Jan-May 2018`, while all-months `90+` day deals read `17.8%` (`48.5`d mean) vs `13.2%` (`35.7`d mean) in 2018. |
| **Check** | Inspected `MIN(won_day)` and monthly won-deal counts (`sql/13_dive_deep.sql`, `sql/05` A7): the very first recorded deal won date is `5 December 2017`, and `Jun-Nov 2017` leads only appear as wins if they closed late (`216.0`d median). |
| **Root cause** | The data suggests deal recording is incomplete before December 2017 (first deal `5 Dec 2017`); to be confirmed with the data owner. |
| **Fix** | Established `Jan-May 2018` (`5,998` leads, `781` deals, `13.0%` conversion, `12.5`d median) as the fair benchmark and added a fixed `30`-day cohort close curve (`sql/05` A5). |
| **Prevention** | Added `monthly_deal_completeness_post_2017` and `30`-day cohort monitoring inside `sql/15_data_health.sql` and `WBR_View`. |
