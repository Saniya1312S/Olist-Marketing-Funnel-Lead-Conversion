"""
verify_numbers.py
-----------------
Recomputes every headline figure in README.md from data/cleaned/lead_master.csv
and data/query_results/recommendations_impact_summary.csv, printing PASS or FAIL.

Run from the repo root:
    python python/verify_numbers.py
"""
import os
import sys

import pandas as pd


def check(label, actual, expected, tol=0.05):
    ok = abs(actual - expected) <= tol
    status = "PASS" if ok else "FAIL"
    print(f"[{status}] {label}: actual={actual}, expected={expected}")
    return ok


def main():
    df = pd.read_csv(os.path.join("data", "cleaned", "lead_master.csv"))
    rec = pd.read_csv(os.path.join("data", "query_results", "recommendations_impact_summary.csv"))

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
    unk_fair = fair[fair["origin"].isin(["unknown", "not_provided"])]

    d_all = df.loc[df["converted_flag"] == 1, "days_to_close"].dropna()
    d_fair = fair.loc[fair["converted_flag"] == 1, "days_to_close"].dropna()
    d_wolf = df.loc[(df["converted_flag"] == 1) & (df["behaviour_profile"] == "wolf"), "days_to_close"].dropna()
    d_cat = df.loc[(df["converted_flag"] == 1) & (df["behaviour_profile"] == "cat"), "days_to_close"].dropna()
    d_eagle = df.loc[(df["converted_flag"] == 1) & (df["behaviour_profile"] == "eagle"), "days_to_close"].dropna()

    may = fair[fair["first_contact_month"] == "2018-05"]
    pre_may = fair[fair["first_contact_month"] < "2018-05"]
    ref = pre_may.groupby("origin")["converted_flag"].mean()
    may_expected = float(may["origin"].map(ref).mean() * 100)

    results = [
        check("Total MQLs", len(df), 8000, 0),
        check("Closed deals (all months)", int(df["converted_flag"].sum()), 842, 0),
        check("Overall conversion %", round(100 * df["converted_flag"].mean(), 1), 10.5, 0.1),
        check("Fair period (Jan-May 2018) MQLs", len(fair), 5998, 0),
        check("Fair period closed deals", int(fair["converted_flag"].sum()), 781, 0),
        check("Fair period conversion %", round(100 * fair["converted_flag"].mean(), 1), 13.0, 0.1),
        check("Jun-Dec 2017 conversion %", round(100 * early["converted_flag"].mean(), 1), 3.0, 0.1),
        check("Search share of all MQLs %", round(100 * len(search_all) / len(df), 1), 48.5, 0.1),
        check("Search share of all deals %", round(100 * search_all["converted_flag"].sum() / df["converted_flag"].sum(), 1), 55.3, 0.1),
        check("Search fair conversion %", round(100 * search_fair["converted_flag"].mean(), 1), 14.7, 0.1),
        check("Social all-months conversion %", round(100 * social_all["converted_flag"].mean(), 1), 5.6, 0.1),
        check("Social fair conversion %", round(100 * social_fair["converted_flag"].mean(), 1), 6.3, 0.1),
        check("Social fair median days", float(social_fair.loc[social_fair["converted_flag"] == 1, "days_to_close"].median()), 23.0, 0.1),
        check("Email all-months conversion %", round(100 * email_all["converted_flag"].mean(), 1), 3.0, 0.1),
        check("Email fair conversion %", round(100 * email_fair["converted_flag"].mean(), 1), 4.0, 0.1),
        check("Social+Email fair conversion %", round(100 * se_fair["converted_flag"].mean(), 1), 5.7, 0.1),
        check("Unknown+not_provided share of all MQLs %", round(100 * len(unk_all) / len(df), 1), 14.5, 0.1),
        check("Unknown+not_provided share of all deals %", round(100 * unk_all["converted_flag"].sum() / df["converted_flag"].sum(), 1), 22.9, 0.1),
        check("Unknown fair conversion %", round(100 * fair[fair["origin"] == "unknown"]["converted_flag"].mean(), 1), 20.7, 0.1),
        check("All-months median days to close", float(d_all.median()), 14.0, 0.1),
        check("All-months avg days to close", round(float(d_all.mean()), 1), 48.5, 0.1),
        check("All-months >90d %", round(100 * (d_all > 90).mean(), 1), 17.8, 0.1),
        check("Fair median days to close", float(d_fair.median()), 12.5, 0.1),
        check("Fair avg days to close", round(float(d_fair.mean()), 1), 35.7, 0.1),
        check("Fair <=30d %", round(100 * (d_fair <= 30).mean(), 1), 70.6, 0.1),
        check("Fair >90d %", round(100 * (d_fair > 90).mean(), 1), 13.2, 0.1),
        check("Wolf median days", float(d_wolf.median()), 36.0, 0.1),
        check("Cat median days", float(d_cat.median()), 13.0, 0.1),
        check("Eagle median days", float(d_eagle.median()), 10.0, 0.1),
        check("May 2018 actual conversion %", round(100 * may["converted_flag"].mean(), 1), 10.0, 0.1),
        check("May 2018 expected conversion %", round(may_expected, 1), 13.4, 0.1),
        check("R1 Base extra deals est (50% gap)", float(rec[(rec["rec_id"] == "R1") & (rec["scenario"] == "Base")]["extra_or_impacted_deals_est"].iloc[0]), 63.0, 0.5),
    ]

    passed = sum(results)
    print(f"\nSummary: {passed}/{len(results)} checks PASSED.")
    sys.exit(0 if passed == len(results) else 1)


if __name__ == "__main__":
    main()
