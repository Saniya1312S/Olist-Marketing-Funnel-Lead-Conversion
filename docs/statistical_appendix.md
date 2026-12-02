# Statistical Appendix — Olist Marketing Funnel & Lead Conversion

All statistical tests below are produced by [`python/03_statistical_tests.py`](../python/03_statistical_tests.py) on `data/raw/olist_marketing_qualified_leads_dataset.csv` (`8,000` leads) and `data/raw/olist_closed_deals_dataset.csv` (`842` deals). Saved outputs live in `data/query_results/stat_channel_confidence_intervals.csv` and `data/query_results/stat_summary.txt`.

---

## 1. Chi-Square & Cramér's V: Origin vs Sign-Up

| Window | $\chi^2$ | dof | $p$-value | Cramér's $V$ | Cells < 5 expected | Interpretation |
|---|---:|---:|---:|---:|---:|---|
| All months (`8,000` leads) | `140.7` | `10` | `3.05e-25` | `0.13` | `0` | Channel and sign-up are linked; modest effect size |
| Fair period (`Jan-May 2018`, `5,998` leads) | `138.8` | `10` | `7.57e-25` | `0.15` | `0` | Channel gap holds after removing incomplete 2017 logging |

---

## 2. Conversion Rate with 95% Wilson Confidence Intervals

Source: `data/query_results/stat_channel_confidence_intervals.csv`

| Origin | All Leads | All Conv % (95% CI) | Fair Leads (`Jan-May 2018`) | Fair Conv % (95% CI) |
|---|---:|---|---:|---|
| `organic_search` | 2,296 | `11.8%` (`10.5%–13.2%`) | 1,736 | `14.7%` (`13.1%–16.4%`) |
| `paid_search` | 1,586 | `12.3%` (`10.8%–14.0%`) | 1,182 | `14.8%` (`12.9%–16.9%`) |
| `social` | 1,350 | `5.6%` (`4.5%–6.9%`) | 1,051 | `6.3%` (`5.0%–7.9%`) |
| `unknown` | 1,099 | `16.3%` (`14.2%–18.6%`) | 813 | `20.7%` (`18.0%–23.6%`) |
| `direct_traffic` | 499 | `11.2%` (`8.7%–14.3%`) | 380 | `14.2%` (`11.1%–18.1%`) |
| `email` | 493 | `3.0%` (`1.9%–5.0%`) | 347 | `4.0%` (`2.4%–6.7%`) |
| `referral` | 284 | `8.5%` (`5.7%–12.3%`) | 211 | `11.4%` (`7.8%–16.4%`) |
| `other` | 150 | `2.7%` (`1.0%–6.7%`) | 114 | `3.5%` (`1.4%–8.7%`) |
| `display` | 118 | `5.1%` (`2.4%–10.7%`) | 75 | `6.7%` (`2.9%–14.7%`) |
| `other_publicities` | 65 | `4.6%` (`1.6%–12.7%`) | 41 | `7.3%` (`2.5%–19.4%`) |
| `not_provided` | 60 | `23.3%` (`14.4%–35.4%`) | 48 | `27.1%` (`16.6%–41.0%`) |

### Headline Group Comparison: Search vs Social + Email

| Window | Search (`organic + paid`) | Social + Email | 2x2 $\chi^2$ | $p$-value |
|---|---|---|---|---|
| All months | `466 / 3,882 = 12.0%` (`11.0%–13.1%`) | `90 / 1,843 = 4.9%` (`4.0%–6.0%`) | `72.3` | `1.88e-17` |
| Fair period (`Jan-May 2018`) | `430 / 2,918 = 14.7%` (`13.5%–16.1%`) | `80 / 1,398 = 5.7%` (`4.6%–7.1%`) | `73.7` | `9.12e-18` |

Confidence intervals do not overlap in either window.

---

## 3. Days-to-Close Skew, Recording Bias & Behaviour Profiles

- **All valid closed deals (`841` of `842`):** mean = `48.5` days, median = `14` days, skew = `2.29`, P25 = `5`, P75 = `55`, P90 = `162`. IQR fence = `130` days (`105` deals = `12.5%` slow outliers; kept as real deals).
- **Period comparison:**
  - `Jan-May 2018` (`780` deals): mean `35.7`, median `12.5`, closed within 30 days = `70.6%`, over 90 days = `13.2%`.
  - `Jun-Dec 2017` (`61` deals): mean `212.2`, median `216.0`, closed within 30 days = `4.9%`, over 90 days = `77.0%`.
- **Behaviour profile speed (`single profiles`):**
  - `eagle` (`123` deals): median `10.0` days (mean `36.0`)
  - `cat` (`406` deals): median `13.0` days (mean `40.8`)
  - `shark` (`24` deals): median `13.5` days (mean `75.4`)
  - `wolf` (`95` deals): median `36.0` days (mean `83.9`)
  - **Mann-Whitney U (`wolf` vs `cat`):** $p = 6.7 \times 10^{-5}$.
  - **Kruskal-Wallis (4 profiles):** $p = 4.9 \times 10^{-5}$.

---

## 4. May 2018 Conversion Dip (Channel-Mix Check)

- **Actual May 2018 conversion (`1,303` leads):** `10.0%` (`130 / 1,303`).
- **Expected conversion applying Jan–Apr 2018 channel rates to May's mix:** `13.4%`.
- **Conclusion:** Channel mix does not explain the May dip, and SQL cohort query `A5` shows May remained lower at day 30 (`7.1%`), day 60 (`7.8%`), and day 90 (`8.4%`).
