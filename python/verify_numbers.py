"""
verify_numbers.py
-----------------
Recomputes every headline figure in README.md directly from the original raw
Kaggle CSVs (data/raw/*.csv), printing the exact source file on every PASS/FAIL line.

Run from the repo root:
    python python/verify_numbers.py
"""
import os
import sys

import numpy as np
import pandas as pd


def check(label, source_file, actual, expected, tol=0.05):
    ok = abs(actual - expected) <= tol
    status = "PASS" if ok else "FAIL"
    print(f"[{status}] ({source_file}) {label}: actual={actual}, expected={expected}")
    return ok


def main():
    mql_path = os.path.join("data", "raw", "olist_marketing_qualified_leads_dataset.csv")
    deals_path = os.path.join("data", "raw", "olist_closed_deals_dataset.csv")
    rec_path = os.path.join("data", "query_results", "recommendations_impact_summary.csv")
    raw_src = "data/raw/olist_mql + olist_closed_deals"

    leads = pd.read_csv(mql_path)
    deals = pd.read_csv(deals_path)
    rec = pd.read_csv(rec_path)

    leads["origin"] = leads["origin"].fillna("not_provided")
    df = leads.merge(deals[["mql_id", "won_date", "lead_behaviour_profile"]], on="mql_id", how="left")
    df["converted_flag"] = df["won_date"].notna().astype(int)
    df["first_contact_date"] = pd.to_datetime(df["first_contact_date"])
    df["won_day"] = pd.to_datetime(df["won_date"]).dt.normalize()
    df["days_to_close"] = (df["won_day"] - df["first_contact_date"]).dt.days
    df.loc[df["days_to_close"] < 0, "days_to_close"] = np.nan
    df["cohort_period"] = np.where(df["first_contact_date"] < "2018-01-01", "Jun-Dec 2017", "Jan-May 2018")
    df["first_contact_month"] = df["first_contact_date"].dt.to_period("M").astype(str)

    fair = df[df["cohort_period"] == "Jan-May 2018"]
    early = df[df["cohort_period"] == "Jun-Dec 2017"]

    search_all = df[df["origin"].isin(["organic_search", "paid_search"])]
    search_fair = fair[fair["origin"].isin(["organic_search", "paid_search"])]
    social_all = df[df["origin"] == "social"]
    email_all = df[df["origin"] == "email"]
    social_fair = fair[fair["origin"] == "social"]
    email_fair = fair[fair["origin"] == "email"]
    se_fair = fair[fair["origin"].isin(["social", "email"])]
    unk_all = df[df["origin"].isin(["unknown", "not_provided"])]

    d_all = df.loc[df["converted_flag"] == 1, "days_to_close"].dropna()
    d_fair = fair.loc[fair["converted_flag"] == 1, "days_to_close"].dropna()
    d_wolf = df.loc[(df["converted_flag"] == 1) & (df["lead_behaviour_profile"] == "wolf"), "days_to_close"].dropna()
    d_cat = df.loc[(df["converted_flag"] == 1) & (df["lead_behaviour_profile"] == "cat"), "days_to_close"].dropna()
    d_eagle = df.loc[(df["converted_flag"] == 1) & (df["lead_behaviour_profile"] == "eagle"), "days_to_close"].dropna()

    may = fair[fair["first_contact_month"] == "2018-05"]
    pre_may = fair[fair["first_contact_month"] < "2018-05"]
    ref = pre_may.groupby("origin")["converted_flag"].mean()
    may_expected = float(may["origin"].map(ref).mean() * 100)

    results = [
        check("Total MQLs", mql_path, len(leads), 8000, 0),
        check("Closed deals (all months)", deals_path, len(deals), 842, 0),
        check("Overall conversion %", raw_src, round(100 * df["converted_flag"].mean(), 1), 10.5, 0.1),
        check("Fair period (Jan-May 2018) MQLs", raw_src, len(fair), 5998, 0),
        check("Fair period closed deals", raw_src, int(fair["converted_flag"].sum()), 781, 0),
        check("Fair period conversion %", raw_src, round(100 * fair["converted_flag"].mean(), 1), 13.0, 0.1),
        check("Jun-Dec 2017 conversion %", raw_src, round(100 * early["converted_flag"].mean(), 1), 3.0, 0.1),
        check("Search share of all MQLs %", raw_src, round(100 * len(search_all) / len(df), 1), 48.5, 0.1),
        check("Search share of all deals %", raw_src, round(100 * search_all["converted_flag"].sum() / df["converted_flag"].sum(), 1), 55.3, 0.1),
        check("Search fair conversion %", raw_src, round(100 * search_fair["converted_flag"].mean(), 1), 14.7, 0.1),
        check("Social all-months conversion %", raw_src, round(100 * social_all["converted_flag"].mean(), 1), 5.6, 0.1),
        check("Social fair conversion %", raw_src, round(100 * social_fair["converted_flag"].mean(), 1), 6.3, 0.1),
        check("Social fair median days", raw_src, float(social_fair.loc[social_fair["converted_flag"] == 1, "days_to_close"].median()), 23.0, 0.1),
        check("Email all-months conversion %", raw_src, round(100 * email_all["converted_flag"].mean(), 1), 3.0, 0.1),
        check("Email fair conversion %", raw_src, round(100 * email_fair["converted_flag"].mean(), 1), 4.0, 0.1),
        check("Social+Email fair conversion %", raw_src, round(100 * se_fair["converted_flag"].mean(), 1), 5.7, 0.1),
        check("Unknown+not_provided share of all MQLs %", raw_src, round(100 * len(unk_all) / len(df), 1), 14.5, 0.1),
        check("Unknown+not_provided share of all deals %", raw_src, round(100 * unk_all["converted_flag"].sum() / df["converted_flag"].sum(), 1), 22.9, 0.1),
        check("Unknown fair conversion %", raw_src, round(100 * fair[fair["origin"] == "unknown"]["converted_flag"].mean(), 1), 20.7, 0.1),
        check("All-months median days to close", raw_src, float(d_all.median()), 14.0, 0.1),
        check("All-months avg days to close", raw_src, round(float(d_all.mean()), 1), 48.5, 0.1),
        check("All-months >90d %", raw_src, round(100 * (d_all > 90).mean(), 1), 17.8, 0.1),
        check("Fair median days to close", raw_src, float(d_fair.median()), 12.5, 0.1),
        check("Fair avg days to close", raw_src, round(float(d_fair.mean()), 1), 35.7, 0.1),
        check("Fair <=30d %", raw_src, round(100 * (d_fair <= 30).mean(), 1), 70.6, 0.1),
        check("Fair >90d %", raw_src, round(100 * (d_fair > 90).mean(), 1), 13.2, 0.1),
        check("Wolf median days", raw_src, float(d_wolf.median()), 36.0, 0.1),
        check("Cat median days", raw_src, float(d_cat.median()), 13.0, 0.1),
        check("Eagle median days", raw_src, float(d_eagle.median()), 10.0, 0.1),
        check("May 2018 actual conversion %", raw_src, round(100 * may["converted_flag"].mean(), 1), 10.0, 0.1),
        check("May 2018 expected conversion %", raw_src, round(may_expected, 1), 13.4, 0.1),
        check("R1 Base extra deals est (50% gap)", rec_path, float(rec[(rec["rec_id"] == "R1") & (rec["scenario"] == "Base")]["extra_or_impacted_deals_est"].iloc[0]), 63.0, 0.5),
    ]

    passed = sum(results)
    print(f"\nSummary: {passed}/{len(results)} checks PASSED.")
    sys.exit(0 if passed == len(results) else 1)


if __name__ == "__main__":
    main()
