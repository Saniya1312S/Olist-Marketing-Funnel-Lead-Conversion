"""
04_build_olist_impact_data.py
-----------------------------
Builds reproducible CSVs for:
1. Channel Action Matrix with Time-to-Result view (fair-period metrics + days-to-close percentiles)
2. Recommendation Impact & Timeline scenarios (Low / Base / High via gap-closure on Jan-May 2018 data)
3. Weekly Business Review (WBR) baseline metrics and RAG thresholds

Run from the repo root:
    python python/04_build_olist_impact_data.py
"""
import os

import pandas as pd

CLEAN_PATH = os.path.join("data", "cleaned", "lead_master.csv")
OUT_DIR = os.path.join("data", "query_results")


def main():
    df = pd.read_csv(CLEAN_PATH)
    fair = df[df["cohort_period"] == "Jan-May 2018"].copy()
    fair_deals_total = int(fair["converted_flag"].sum())
    fair_leads_total = len(fair)

    search_fair = fair[fair["origin"].isin(["organic_search", "paid_search"])]
    search_fair_rate = float(search_fair["converted_flag"].mean())

    # 1. Channel Action Matrix + Time-to-Result view
    action_map = {
        "organic_search": "SCALE (high volume & converts)",
        "paid_search": "SCALE (check paid CAC cost first)",
        "direct_traffic": "SCALE (converts above benchmark)",
        "social": "REVIEW QUALITY & FOLLOW-UP (high volume, weak conversion)",
        "email": "REVIEW QUALITY & TARGETING (weak conversion)",
        "unknown": "FIX TRACKING (high conversion, source hidden)",
        "not_provided": "FIX TRACKING (small sample, source hidden)",
        "referral": "WATCH (small channel)",
        "display": "WATCH (small channel)",
        "other": "WATCH (small channel)",
        "other_publicities": "WATCH (small channel)",
    }

    chan_rows = []
    for orig, g in df.groupby("origin"):
        gf = fair[fair["origin"] == orig]
        d_fair = gf.loc[gf["converted_flag"] == 1, "days_to_close"].dropna()
        med_d = float(d_fair.median()) if len(d_fair) else None
        p75_d = float(d_fair.quantile(0.75)) if len(d_fair) else None
        pct_30 = float((d_fair <= 30).mean() * 100) if len(d_fair) else None
        conv_fair = float(gf["converted_flag"].mean()) if len(gf) else 0.0
        gap_pts = (conv_fair - search_fair_rate) * 100
        # Signal = max(14, round(median)); Confirm = max(30, round(p75)) rounded to practical review window
        sig_days = max(14, int(round(med_d))) if med_d is not None else 30
        conf_days = max(30, int(round(p75_d))) if p75_d is not None else 60
        chan_rows.append({
            "origin": orig,
            "leads_all": len(g),
            "deals_all": int(g["converted_flag"].sum()),
            "conv_all_pct": round(float(g["converted_flag"].mean()) * 100, 2),
            "leads_fair": len(gf),
            "deals_fair": int(gf["converted_flag"].sum()),
            "vol_share_fair_pct": round(100.0 * len(gf) / fair_leads_total, 1),
            "conv_fair_pct": round(conv_fair * 100, 2),
            "gap_to_search_pts": round(gap_pts, 2),
            "median_days_fair": round(med_d, 1) if med_d is not None else None,
            "p75_days_fair": round(p75_d, 1) if p75_d is not None else None,
            "pct_closed_30d_fair": round(pct_30, 1) if pct_30 is not None else None,
            "first_signal_days_est": sig_days,
            "confirm_days_est": conf_days,
            "recommended_action": action_map.get(orig, "WATCH"),
        })
    chan_df = pd.DataFrame(chan_rows).sort_values("leads_fair", ascending=False)
    chan_df.to_csv(os.path.join(OUT_DIR, "channel_action_time_to_result.csv"), index=False)

    # 2. Recommendation Impact Scenarios (Jan-May 2018 fair baseline = 5,998 leads, 781 deals, 13.02%)
    rec_rows = []

    # R1: Social + Email gap-closure toward Search (14.74%) in Jan-May 2018
    se = fair[fair["origin"].isin(["social", "email"])]
    se_leads = len(se)
    se_deals = int(se["converted_flag"].sum())
    se_rate = se_deals / se_leads  # 5.72%
    gap = search_fair_rate - se_rate  # 9.01 pts

    for scen, share in [("Low", 0.25), ("Base", 0.50), ("High", 0.75)]:
        target_rate = se_rate + gap * share
        extra_deals = se_leads * target_rate - se_deals
        rec_rows.append({
            "rec_id": "R1",
            "recommendation": "Review social & email quality and follow-up before adding budget",
            "scenario": scen,
            "gap_closure_pct": int(share * 100),
            "baseline_metric": f"{se_deals} deals / {se_leads} leads ({se_rate*100:.2f}%)",
            "target_rate_pct_est": round(target_rate * 100, 2),
            "extra_or_impacted_deals_est": round(extra_deals, 1),
            "uplift_vs_fair_deals_pct_est": round(100.0 * extra_deals / fair_deals_total, 1),
            "first_signal_days": 30,
            "confirm_days": "60-90",
            "cost_note": "No cost data in Kaggle; CAC check required before scaling spend",
        })

    # R3: Fix lead-source tracking (unknown + not_provided in Jan-May 2018: 861 leads, 181 deals)
    un = fair[fair["origin"].isin(["unknown", "not_provided"])]
    un_leads = len(un)
    un_deals = int(un["converted_flag"].sum())
    for scen, share in [("Low", 0.25), ("Base", 0.50), ("High", 0.75)]:
        leads_attr = un_leads * share
        deals_attr = un_deals * share
        rec_rows.append({
            "rec_id": "R3",
            "recommendation": "Make lead-source tracking mandatory to eliminate unknown/blank attribution",
            "scenario": scen,
            "gap_closure_pct": int(share * 100),
            "baseline_metric": f"{un_leads} unknown/blank leads ({un_deals} deals, 14.4% fair share)",
            "target_rate_pct_est": round((1 - share) * (100.0 * un_leads / fair_leads_total), 1),
            "extra_or_impacted_deals_est": round(deals_attr, 1),
            "uplift_vs_fair_deals_pct_est": round(100.0 * deals_attr / fair_deals_total, 1),
            "first_signal_days": 14,
            "confirm_days": "30",
            "cost_note": "Attribution gain (0 extra spend); reassigns hidden deals to true channels",
        })

    # R4: Day-30 follow-up cadence & wolf-profile handling (accelerate 31-90 day fair deals into <=30d)
    valid_fair = fair.loc[fair["converted_flag"] == 1, "days_to_close"].dropna()
    mid_tail_31_90 = int(((valid_fair > 30) & (valid_fair <= 90)).sum())  # 126 deals
    within_30 = int((valid_fair <= 30).sum())  # 551 deals
    for scen, share in [("Low", 0.25), ("Base", 0.50), ("High", 0.75)]:
        accel_deals = mid_tail_31_90 * share
        new_30d_share = 100.0 * (within_30 + accel_deals) / len(valid_fair)
        rec_rows.append({
            "rec_id": "R4",
            "recommendation": "Enforce Day-30 follow-up cadence & fast-track wolf-profile leads",
            "scenario": scen,
            "gap_closure_pct": int(share * 100),
            "baseline_metric": f"{mid_tail_31_90} deals closed in 31-90d (70.6% <=30d in fair window)",
            "target_rate_pct_est": round(new_30d_share, 1),
            "extra_or_impacted_deals_est": round(accel_deals, 1),
            "uplift_vs_fair_deals_pct_est": round(100.0 * accel_deals / len(valid_fair), 1),
            "first_signal_days": 30,
            "confirm_days": "60-90",
            "cost_note": "Measures cycle-time acceleration; new conversion lift needs SDR cost & loss-reason logs",
        })

    rec_df = pd.DataFrame(rec_rows)
    rec_df.to_csv(os.path.join(OUT_DIR, "recommendations_impact_summary.csv"), index=False)

    # 3. WBR baseline metrics and RAG thresholds
    wbr_rows = [
        {"metric_type": "Output", "metric_name": "30-Day Cohort Conversion % (Fair Benchmark)", "baseline_value": 9.18,
         "unit": "%", "green_threshold": ">= 9.5%", "amber_threshold": "7.5% - 9.4%", "red_threshold": "< 7.5%",
         "owner": "Marketing & Sales Managers"},
        {"metric_type": "Output", "metric_name": "Social + Email Fair Conversion %", "baseline_value": round(se_rate * 100, 2),
         "unit": "%", "green_threshold": ">= 9.0%", "amber_threshold": "6.5% - 8.9%", "red_threshold": "< 6.5%",
         "owner": "Marketing Manager"},
        {"metric_type": "Output", "metric_name": "Share Closed Within 30 Days % (Fair)", "baseline_value": round(100.0 * within_30 / len(valid_fair), 1),
         "unit": "%", "green_threshold": ">= 75.0%", "amber_threshold": "65.0% - 74.9%", "red_threshold": "< 65.0%",
         "owner": "Sales Manager"},
        {"metric_type": "Input", "metric_name": "Unknown / Blank Source Lead Share %", "baseline_value": round(100.0 * un_leads / fair_leads_total, 1),
         "unit": "%", "green_threshold": "<= 2.0%", "amber_threshold": "2.1% - 5.0%", "red_threshold": "> 5.0%",
         "owner": "Sales / BI Operations"},
        {"metric_type": "Input", "metric_name": "Day-30 Open-Lead Follow-Up SLA %", "baseline_value": 0.0,
         "unit": "%", "green_threshold": ">= 90.0%", "amber_threshold": "75.0% - 89.9%", "red_threshold": "< 75.0%",
         "owner": "Sales Manager"},
        {"metric_type": "Input", "metric_name": "MQL Seller-Type & Segment Capture %", "baseline_value": 0.0,
         "unit": "%", "green_threshold": ">= 95.0%", "amber_threshold": "85.0% - 94.9%", "red_threshold": "< 85.0%",
         "owner": "Sales Operations"},
        {"metric_type": "Input", "metric_name": "Search Share of Fair-Period Leads %", "baseline_value": round(100.0 * len(search_fair) / fair_leads_total, 1),
         "unit": "%", "green_threshold": ">= 48.0%", "amber_threshold": "40.0% - 47.9%", "red_threshold": "< 40.0%",
         "owner": "Marketing Manager"},
    ]
    pd.DataFrame(wbr_rows).to_csv(os.path.join(OUT_DIR, "wbr_metrics_baseline.csv"), index=False)

    print("Channel Action Matrix:")
    print(chan_df[["origin", "leads_fair", "conv_fair_pct", "gap_to_search_pts", "median_days_fair", "p75_days_fair", "first_signal_days_est", "confirm_days_est"]].to_string(index=False))
    print("\nRecommendation Impact Summary:")
    print(rec_df[["rec_id", "scenario", "gap_closure_pct", "target_rate_pct_est", "extra_or_impacted_deals_est", "first_signal_days", "confirm_days"]].to_string(index=False))


if __name__ == "__main__":
    main()
