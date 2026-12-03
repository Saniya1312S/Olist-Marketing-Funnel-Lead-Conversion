# Statistical Appendix — From Clicks to Customers

All confidence-range figures below are computed by [`python/03_statistical_tests.py`](../python/03_statistical_tests.py) from `data/raw/*.csv`. This project keeps **one** statistical method: **a likely range (the 95% Wilson range)** for small channels.

---

## Method Card: A Likely Range (the 95% Wilson Range)

### 1. What It Is
A likely range (the 95% Wilson range) gives a realistic low-to-high band for a channel's conversion rate when lead counts are small.

### 2. How It Works (with Worked Example)
The Wilson formula widens the range when the group size is small and keeps bounds safely between `0%` and `100%`. In words: start with the observed conversion share, adjust slightly toward `50%` based on lead count, and add or subtract a margin scaled by `1.96` standard errors.

- **Worked example (`display`, `not_provided`, and `other_publicities` in `Jan–May 2018`):**
  - `display`: `5` sign-ups out of `75` fair-period leads = **`6.7%`**. Because `75` leads is small, a likely range (the 95% Wilson range) runs from **`2.9%` to `14.7%`** — do not decide on `display` alone.
  - `not_provided`: `13` sign-ups out of `48` fair-period leads = **`27.1%`**, with a wide range of **`16.6%` to `41.0%`**.
  - `other_publicities`: `3` sign-ups out of `41` fair-period leads = **`7.3%`**, with a wide range of **`2.5%` to `19.4%`**.

### 3. Why We Used It Here
Small channels (`< 100` leads) swing wildly when 2 or 3 extra deals close. A likely range separates real channel gaps (`Search` `13.5%` to `16.1%` vs `Social + Email` `4.6%` to `7.1%`) from small-group noise.

### 4. What It Showed
- Large groups (`Search` `2,918` fair leads at `14.7%` vs `Social + Email` `1,398` fair leads at `5.7%`) sit far apart without overlapping ranges.
- Small channels (`display`, `not_provided`, `other_publicities`) carry wide ranges and are flagged `"read with caution"`.

### 5. What It Does Not Tell Us
A likely range (the 95% Wilson range) measures precision from lead count only; it does not separate channel quality from landing-page mix or missing ad-spend cost.
