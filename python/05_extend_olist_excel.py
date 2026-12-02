"""
05_extend_olist_excel.py
------------------------
Extends excel/Olist_Funnel_Dashboard.xlsx using Microsoft Excel COM automation
(win32com.client) so all 6 existing PivotTables, 6 charts, and 9 sheets remain
intact while adding:
  - Action_Matrix (Signature Feature: Channel Action Matrix + Time-to-Result view)
  - Impact_Calculator (Low/Base/High dropdown, channel targets, extra deals, pilot timing)
  - WBR_View (Weekly Business Review input/output metrics with RAG thresholds)
  - Extended Checks (tests 19-22 added to Checks sheet)

Run from the repo root (Windows with Microsoft Excel installed):
    python python/05_extend_olist_excel.py
"""
import os
import time

import pandas as pd
import pywintypes
import win32com.client


def com_retry(fn, retries=30, delay=0.5):
    """Retry COM calls when Excel returns RPC_E_CALL_REJECTED (-2147418111)."""
    for i in range(retries):
        try:
            return fn()
        except pywintypes.com_error as exc:
            if exc.hresult == -2147418111 and i < retries - 1:
                time.sleep(delay)
                continue
            raise

WB_PATH = os.path.abspath(os.path.join("excel", "Olist_Funnel_Dashboard.xlsx"))
CHAN_CSV = os.path.join("data", "query_results", "channel_action_time_to_result.csv")


def style_header_row(ws, row, max_col):
    rng = ws.Range(ws.Cells(row, 1), ws.Cells(row, max_col))
    rng.Font.Bold = True
    rng.Font.Color = 0xFFFFFF
    rng.Interior.Color = 0x97552F  # BGR for #2F5597
    rng.WrapText = True
    rng.HorizontalAlignment = -4108  # xlCenter


def style_banner(ws, max_col, title, subtitle):
    rng = ws.Range(ws.Cells(1, 1), ws.Cells(1, max_col))
    ws.Cells(1, 1).Value = title
    rng.Font.Bold = True
    rng.Font.Size = 13
    rng.Font.Color = 0xFFFFFF
    rng.Interior.Color = 0x784E1F  # BGR for #1F4E78
    ws.Rows(1).RowHeight = 26
    ws.Cells(2, 1).Value = subtitle
    ws.Cells(2, 1).Font.Italic = True
    ws.Cells(2, 1).Font.Size = 10


def recreate_sheet(wb, name, after_sheet):
    for s in wb.Worksheets:
        if s.Name == name:
            s.Delete()
            break
    ws = wb.Worksheets.Add(After=after_sheet)
    ws.Name = name
    return ws


def main():
    chan_df = pd.read_csv(CHAN_CSV)

    excel = win32com.client.gencache.EnsureDispatch("Excel.Application")
    excel.Visible = False
    excel.DisplayAlerts = False
    excel.AskToUpdateLinks = False
    excel.EnableEvents = False

    wb = None
    try:
        wb = com_retry(lambda: excel.Workbooks.Open(WB_PATH, UpdateLinks=0, ReadOnly=False))
        time.sleep(1.0)

        ws_checks = wb.Worksheets("Checks")
        ws_analysis = wb.Worksheets("Analysis")
        ws_dash = wb.Worksheets("Dashboard")
        ws_dash.Cells(1, 1).Value = "From Clicks to Customers: Funnel Conversion and Lead Drop-off Analytics"
        ws_dash.Cells(2, 1).Value = "Decision this supports: Where to spend sales and marketing effort to turn more leads into sellers."

        # ---------------- 1. Action_Matrix (Signature Feature) ----------------
        ws_act = recreate_sheet(wb, "Action_Matrix", ws_analysis)
        style_banner(
            ws_act,
            13,
            "Channel Action Matrix & Time-to-Result View (Jan-May 2018 Fair Benchmark)",
            "All volume & conversion cells are live formulas on Master_Data. Time-to-Result uses fair-period days-to-close percentiles."
        )
        ws_act.Cells(4, 1).Value = "1. Channel Volume, Conversion, Gap to Search & Time-to-Result"
        ws_act.Cells(4, 1).Font.Bold = True
        ws_act.Cells(4, 1).Font.Size = 11

        hdrs_act = [
            "Channel (origin)", "All-Months MQLs", "All-Months Conv %",
            "Fair MQLs (Jan-May)", "Fair Deals", "Fair Vol Share %",
            "Fair Conv %", "Gap vs Search (pts)", "Fair Median Days",
            "Fair P75 Days", "First Signal (Days)", "Confirm Window (Days)",
            "Recommended Action"
        ]
        for c_i, h in enumerate(hdrs_act, 1):
            ws_act.Cells(5, c_i).Value = h
        style_header_row(ws_act, 5, 13)

        for idx, row in enumerate(chan_df.itertuples(index=False)):
            r = 6 + idx
            ws_act.Cells(r, 1).Value = row.origin
            ws_act.Cells(r, 2).Formula = f'=COUNTIF(Master_Data!$D$2:$D$8001,A{r})'
            ws_act.Cells(r, 3).Formula = f'=IFERROR(COUNTIFS(Master_Data!$D$2:$D$8001,A{r},Master_Data!$G$2:$G$8001,1)/B{r},0)'
            ws_act.Cells(r, 4).Formula = f'=COUNTIFS(Master_Data!$D$2:$D$8001,A{r},Master_Data!$S$2:$S$8001,"Jan-May 2018")'
            ws_act.Cells(r, 5).Formula = f'=COUNTIFS(Master_Data!$D$2:$D$8001,A{r},Master_Data!$S$2:$S$8001,"Jan-May 2018",Master_Data!$G$2:$G$8001,1)'
            ws_act.Cells(r, 6).Formula = f'=D{r}/D$17'
            ws_act.Cells(r, 7).Formula = f'=IFERROR(E{r}/D{r},0)'
            ws_act.Cells(r, 8).Formula = f'=(G{r}-$G$18)*100'
            # Array formulas on Master_Data for fair-period Median and P75 days to close
            cond = f'(Master_Data!$D$2:$D$8001=A{r})*(Master_Data!$S$2:$S$8001="Jan-May 2018")*(Master_Data!$G$2:$G$8001=1)*(ISNUMBER(Master_Data!$J$2:$J$8001))'
            ws_act.Cells(r, 9).FormulaArray = f'=IFERROR(MEDIAN(IF({cond},Master_Data!$J$2:$J$8001)),0)'
            ws_act.Cells(r, 10).FormulaArray = f'=IFERROR(PERCENTILE.INC(IF({cond},Master_Data!$J$2:$J$8001),0.75),0)'
            ws_act.Cells(r, 11).Formula = f'=MAX(14,ROUND(I{r},0))'
            ws_act.Cells(r, 12).Formula = f'=MAX(30,ROUND(J{r},0))'
            ws_act.Cells(r, 13).Formula = (
                f'=IF(OR(A{r}="unknown",A{r}="not_provided"),"FIX TRACKING (source hidden)",'
                f'IF(D{r}<100,"WATCH (small sample <100)",'
                f'IF(G{r}>=Analysis!$B$11,IF(A{r}="paid_search","SCALE (check paid CAC first)","SCALE"),'
                f'"REVIEW QUALITY & FOLLOW-UP")))'
            )
            ws_act.Cells(r, 2).NumberFormat = "#,##0"
            ws_act.Cells(r, 3).NumberFormat = "0.0%"
            ws_act.Cells(r, 4).NumberFormat = "#,##0"
            ws_act.Cells(r, 5).NumberFormat = "#,##0"
            ws_act.Cells(r, 6).NumberFormat = "0.0%"
            ws_act.Cells(r, 7).NumberFormat = "0.0%"
            ws_act.Cells(r, 8).NumberFormat = "+0.0;-0.0;0.0"
            ws_act.Cells(r, 9).NumberFormat = "0.0"
            ws_act.Cells(r, 10).NumberFormat = "0.0"
            ws_act.Cells(r, 11).NumberFormat = "0"
            ws_act.Cells(r, 12).NumberFormat = "0"

        # Row 17: Total; Row 18: Search Benchmark
        ws_act.Cells(17, 1).Value = "Total (All Channels)"
        ws_act.Cells(17, 2).Formula = "=SUM(B6:B16)"
        ws_act.Cells(17, 3).Formula = "=COUNTIFS(Master_Data!$G$2:$G$8001,1)/B17"
        ws_act.Cells(17, 4).Formula = "=SUM(D6:D16)"
        ws_act.Cells(17, 5).Formula = "=SUM(E6:E16)"
        ws_act.Cells(17, 6).Formula = "=SUM(F6:F16)"
        ws_act.Cells(17, 7).Formula = "=E17/D17"
        ws_act.Rows(17).Font.Bold = True
        ws_act.Cells(17, 2).NumberFormat = "#,##0"
        ws_act.Cells(17, 3).NumberFormat = "0.0%"
        ws_act.Cells(17, 4).NumberFormat = "#,##0"
        ws_act.Cells(17, 5).NumberFormat = "#,##0"
        ws_act.Cells(17, 6).NumberFormat = "0.0%"
        ws_act.Cells(17, 7).NumberFormat = "0.0%"

        ws_act.Cells(18, 1).Value = "Search Benchmark (organic + paid)"
        ws_act.Cells(18, 2).Formula = '=SUMIFS(B6:B16,A6:A16,"organic_search")+SUMIFS(B6:B16,A6:A16,"paid_search")'
        ws_act.Cells(18, 4).Formula = '=SUMIFS(D6:D16,A6:A16,"organic_search")+SUMIFS(D6:D16,A6:A16,"paid_search")'
        ws_act.Cells(18, 5).Formula = '=SUMIFS(E6:E16,A6:A16,"organic_search")+SUMIFS(E6:E16,A6:A16,"paid_search")'
        ws_act.Cells(18, 6).Formula = "=D18/D17"
        ws_act.Cells(18, 7).Formula = "=E18/D18"
        ws_act.Rows(18).Font.Bold = True
        ws_act.Cells(18, 2).NumberFormat = "#,##0"
        ws_act.Cells(18, 4).NumberFormat = "#,##0"
        ws_act.Cells(18, 5).NumberFormat = "#,##0"
        ws_act.Cells(18, 6).NumberFormat = "0.0%"
        ws_act.Cells(18, 7).NumberFormat = "0.0%"
        ws_act.Range(ws_act.Cells(5, 1), ws_act.Cells(18, 13)).Borders.LineStyle = 1
        ws_act.Columns.AutoFit()

        # ---------------- 2. Impact_Calculator ----------------
        ws_imp = recreate_sheet(wb, "Impact_Calculator", ws_act)
        style_banner(
            ws_imp,
            9,
            "Impact_Calculator — What-If Model & Pilot Timing (Jan-May 2018 Fair Baseline)",
            "Blue cells are editable assumptions. All projected impacts are estimates based on gap-closure to Search benchmark (14.7%)."
        )
        ws_imp.Cells(4, 1).Value = "1. Scenario Selector & Editable Assumptions"
        ws_imp.Cells(4, 1).Font.Bold = True

        # Scenario selector & assumptions
        imp_inputs = [
            ("Selected Scenario (Low / Base / High)", "Base", "@", "Select Low (25%), Base (50%), or High (75%) gap closure", "Olist_Scenario"),
            ("Low Scenario Gap Closure (%)", 0.25, "0%", "Conservative assumption", "Olist_Gap_Low"),
            ("Base Scenario Gap Closure (%)", 0.50, "0%", "Central assumption", "Olist_Gap_Base"),
            ("High Scenario Gap Closure (%)", 0.75, "0%", "Optimistic assumption", "Olist_Gap_High"),
        ]
        for idx, (lbl, val, nfmt, note, nr_name) in enumerate(imp_inputs):
            r = 5 + idx
            ws_imp.Cells(r, 1).Value = lbl
            ws_imp.Cells(r, 1).Font.Bold = True
            c_v = ws_imp.Cells(r, 2)
            c_v.Value = val
            c_v.Font.Bold = True
            c_v.Font.Color = 0xFF0000  # Blue in BGR
            c_v.Interior.Color = 0xF1E6DC  # Light blue in BGR
            c_v.NumberFormat = nfmt
            c_v.Borders.LineStyle = 1
            ws_imp.Cells(r, 3).Value = note
            wb.Names.Add(Name=nr_name, RefersTo=f"=Impact_Calculator!$B${r}")

        # Add dropdown validation on B5
        ws_imp.Cells(5, 2).Validation.Delete()
        ws_imp.Cells(5, 2).Validation.Add(Type=3, AlertStyle=1, Operator=1, Formula1="Low,Base,High")

        ws_imp.Cells(10, 1).Value = "Active Gap-Closure Share (by Scenario)"
        ws_imp.Cells(10, 1).Font.Bold = True
        ws_imp.Cells(10, 2).Formula = '=IF(Olist_Scenario="Low",Olist_Gap_Low,IF(Olist_Scenario="Base",Olist_Gap_Base,Olist_Gap_High))'
        ws_imp.Cells(10, 2).Font.Bold = True
        ws_imp.Cells(10, 2).NumberFormat = "0%"
        wb.Names.Add(Name="Olist_Active_Gap", RefersTo="=Impact_Calculator!$B$10")

        # Section 2: Channel-Level R1 What-If (Social & Email)
        ws_imp.Cells(12, 1).Value = "2. R1 What-If: Social & Email Quality / Follow-Up Uplift (Jan-May 2018)"
        ws_imp.Cells(12, 1).Font.Bold = True
        hdrs_r1 = [
            "Channel", "Fair Leads", "Baseline Deals", "Baseline Conv %",
            "Search Benchmark %", "Target Conv % (Est.)", "Projected Extra Deals (Est.)",
            "First Signal (Days)", "Confirm (Days)"
        ]
        for c_i, h in enumerate(hdrs_r1, 1):
            ws_imp.Cells(13, c_i).Value = h
        style_header_row(ws_imp, 13, 9)

        # Row 14: social (Action_Matrix row 8), Row 15: email (Action_Matrix row 11)
        for idx, am_row in enumerate([8, 11]):
            r = 14 + idx
            ws_imp.Cells(r, 1).Formula = f"=Action_Matrix!A{am_row}"
            ws_imp.Cells(r, 2).Formula = f"=Action_Matrix!D{am_row}"
            ws_imp.Cells(r, 3).Formula = f"=Action_Matrix!E{am_row}"
            ws_imp.Cells(r, 4).Formula = f"=Action_Matrix!G{am_row}"
            ws_imp.Cells(r, 5).Formula = "=Action_Matrix!$G$18"
            ws_imp.Cells(r, 6).Formula = f"=D{r}+(E{r}-D{r})*Olist_Active_Gap"
            ws_imp.Cells(r, 7).Formula = f"=B{r}*F{r}-C{r}"
            ws_imp.Cells(r, 8).Value = 30
            ws_imp.Cells(r, 9).Value = "60-90"
            ws_imp.Cells(r, 2).NumberFormat = "#,##0"
            ws_imp.Cells(r, 3).NumberFormat = "#,##0"
            ws_imp.Cells(r, 4).NumberFormat = "0.0%"
            ws_imp.Cells(r, 5).NumberFormat = "0.0%"
            ws_imp.Cells(r, 6).NumberFormat = "0.0%"
            ws_imp.Cells(r, 7).NumberFormat = "0.0"

        ws_imp.Cells(16, 1).Value = "Total Social + Email (R1)"
        ws_imp.Cells(16, 2).Formula = "=SUM(B14:B15)"
        ws_imp.Cells(16, 3).Formula = "=SUM(C14:C15)"
        ws_imp.Cells(16, 4).Formula = "=C16/B16"
        ws_imp.Cells(16, 5).Formula = "=Action_Matrix!$G$18"
        ws_imp.Cells(16, 6).Formula = "=(C16+G16)/B16"
        ws_imp.Cells(16, 7).Formula = "=SUM(G14:G15)"
        ws_imp.Cells(16, 8).Value = 30
        ws_imp.Cells(16, 9).Value = "60-90"
        ws_imp.Rows(16).Font.Bold = True
        ws_imp.Cells(16, 2).NumberFormat = "#,##0"
        ws_imp.Cells(16, 3).NumberFormat = "#,##0"
        ws_imp.Cells(16, 4).NumberFormat = "0.0%"
        ws_imp.Cells(16, 5).NumberFormat = "0.0%"
        ws_imp.Cells(16, 6).NumberFormat = "0.0%"
        ws_imp.Cells(16, 7).NumberFormat = "0.0"

        ws_imp.Cells(17, 1).Value = "Estimated Uplift vs Fair Total (781 deals)"
        ws_imp.Cells(17, 7).Formula = "=G16/Analysis!B10"
        ws_imp.Cells(17, 7).NumberFormat = "0.0%"
        ws_imp.Rows(17).Font.Bold = True

        # Section 3: R3 & R4 Summary
        ws_imp.Cells(19, 1).Value = "3. Additional Recommendations (R3 Attribution Recovery & R4 Day-30 Acceleration)"
        ws_imp.Cells(19, 1).Font.Bold = True
        hdrs_r34 = ["Rec ID", "Recommendation Scope", "Baseline Count", "Active %", "Projected Impact (Deals, Est.)", "First Signal (Days)", "Confirm (Days)"]
        for c_i, h in enumerate(hdrs_r34, 1):
            ws_imp.Cells(20, c_i).Value = h
        style_header_row(ws_imp, 20, 7)

        # R3: unknown + not_provided deals in Jan-May 2018 (Action_Matrix rows 9 & 15)
        ws_imp.Cells(21, 1).Value = "R3"
        ws_imp.Cells(21, 2).Value = "Fix tracking: deals attributed from unknown + not_provided (fair period)"
        ws_imp.Cells(21, 3).Formula = "=Action_Matrix!E9+Action_Matrix!E15"
        ws_imp.Cells(21, 4).Formula = "=Olist_Active_Gap"
        ws_imp.Cells(21, 5).Formula = "=C21*D21"
        ws_imp.Cells(21, 6).Value = 14
        ws_imp.Cells(21, 7).Value = "30"
        ws_imp.Cells(21, 3).NumberFormat = "#,##0"
        ws_imp.Cells(21, 4).NumberFormat = "0%"
        ws_imp.Cells(21, 5).NumberFormat = "0.0"

        # R4: 31-90 day fair deals accelerated into <=30d (speed only, NOT extra deals)
        ws_imp.Cells(22, 1).Value = "R4"
        ws_imp.Cells(22, 2).Value = "Day-30 cadence (SPEED ONLY: deals closed sooner, NOT extra deals; do not add to R1)"
        ws_imp.Cells(22, 3).Formula = '=COUNTIFS(Master_Data!$S$2:$S$8001,"Jan-May 2018",Master_Data!$T$2:$T$8001,"31-90 days")'
        ws_imp.Cells(22, 4).Formula = "=Olist_Active_Gap"
        ws_imp.Cells(22, 5).Formula = "=C22*D22"
        ws_imp.Cells(22, 6).Value = 30
        ws_imp.Cells(22, 7).Value = "60-90"
        ws_imp.Cells(22, 3).NumberFormat = "#,##0"
        ws_imp.Cells(22, 4).NumberFormat = "0%"
        ws_imp.Cells(22, 5).NumberFormat = "0.0"

        ws_imp.Cells(24, 1).Value = "Note: R1 (1,398 x 9.014% gap = 126.0) and R4 (126 deals in 31-90d) match at 31.5 / 63.0 / 94.5 by coincidence. Never add R1 and R4 together."
        ws_imp.Cells(24, 1).Font.Italic = True

        ws_imp.Range(ws_imp.Cells(13, 1), ws_imp.Cells(17, 9)).Borders.LineStyle = 1
        ws_imp.Range(ws_imp.Cells(20, 1), ws_imp.Cells(22, 7)).Borders.LineStyle = 1
        ws_imp.Columns.AutoFit()

        # ---------------- 3. WBR_View ----------------
        ws_wbr = recreate_sheet(wb, "WBR_View", ws_imp)
        style_banner(
            ws_wbr,
            8,
            "WBR_View — Weekly Business Review (Input vs Output Metrics)",
            "Scorecard separating controllable Input metrics from lagging Output conversion results (Jan-May 2018 fair baseline)."
        )
        hdrs_wbr = ["Type", "Metric Name", "Current Baseline (Formula)", "Unit", "Green", "Amber", "Red", "Owner"]
        for c_i, h in enumerate(hdrs_wbr, 1):
            ws_wbr.Cells(4, c_i).Value = h
        style_header_row(ws_wbr, 4, 8)

        wbr_defs = [
            ("Output", "30-Day Cohort Conversion % (Fair Window)", '=COUNTIFS(Master_Data!$S$2:$S$8001,"Jan-May 2018",Master_Data!$R$2:$R$8001,1)/Analysis!B9', "0.0%", ">= 9.5%", "7.5% - 9.4%", "< 7.5%", "Marketing & Sales Managers"),
            ("Output", "Social + Email Fair Conversion %", "=Impact_Calculator!D16", "0.0%", ">= 9.0%", "6.5% - 8.9%", "< 6.5%", "Marketing Manager"),
            ("Output", "Share Closed Within 30 Days % (Fair)", '=COUNTIFS(Master_Data!$S$2:$S$8001,"Jan-May 2018",Master_Data!$R$2:$R$8001,1)/COUNTIFS(Master_Data!$S$2:$S$8001,"Jan-May 2018",Master_Data!$G$2:$G$8001,1)', "0.0%", ">= 75.0%", "65.0% - 74.9%", "< 65.0%", "Sales Manager"),
            ("Input", "Unknown / Blank Source Lead Share % (Fair)", "=(Action_Matrix!D9+Action_Matrix!D15)/Action_Matrix!D17", "0.0%", "<= 2.0%", "2.1% - 5.0%", "> 5.0%", "Sales / BI Operations"),
            ("Input", "Search Share of Fair Leads %", "=Action_Matrix!F18", "0.0%", ">= 48.0%", "40.0% - 47.9%", "< 40.0%", "Marketing Manager"),
            ("Input", "Day-30 Open-Lead Follow-Up SLA % (To-Be)", "=0", "0.0%", ">= 90.0%", "75.0% - 89.9%", "< 75.0%", "Sales Manager"),
            ("Input", "MQL Seller-Type & Segment Capture % (To-Be)", "=0", "0.0%", ">= 95.0%", "85.0% - 94.9%", "< 85.0%", "Sales Operations"),
        ]
        for idx, (mtype, mname, form, fmt, g, a, rd, own) in enumerate(wbr_defs):
            r = 5 + idx
            ws_wbr.Cells(r, 1).Value = mtype
            ws_wbr.Cells(r, 2).Value = mname
            ws_wbr.Cells(r, 3).Formula = form
            ws_wbr.Cells(r, 3).NumberFormat = fmt
            ws_wbr.Cells(r, 4).Value = "%"
            ws_wbr.Cells(r, 5).Value = g
            ws_wbr.Cells(r, 6).Value = a
            ws_wbr.Cells(r, 7).Value = rd
            ws_wbr.Cells(r, 8).Value = own
        ws_wbr.Range(ws_wbr.Cells(4, 1), ws_wbr.Cells(11, 8)).Borders.LineStyle = 1
        ws_wbr.Columns.AutoFit()

        # ---------------- 3b. Exceptions ----------------
        ws_exc = recreate_sheet(wb, "Exceptions", ws_wbr)
        style_banner(
            ws_exc,
            7,
            "Exceptions — Channels Off Target vs Fair Benchmark",
            "Blue cell sets alert margin below 13.0% fair benchmark. Flags channels needing same-week quality or follow-up review."
        )
        ws_exc.Cells(4, 1).Value = "Alert Margin Below Fair Benchmark (assumption)"
        ws_exc.Cells(4, 1).Font.Bold = True
        c_m = ws_exc.Cells(4, 2)
        c_m.Value = 0.05
        c_m.Font.Bold = True
        c_m.Font.Color = 0xFF0000
        c_m.Interior.Color = 0xF1E6DC
        c_m.NumberFormat = "0.0%"
        c_m.Borders.LineStyle = 1
        wb.Names.Add(Name="Olist_Exc_Margin", RefersTo="=Exceptions!$B$4")

        for c_i, h in enumerate(["Channel", "Fair MQLs", "Fair Deals", "Fair Conv %", "Gap vs 13.0% Bench", "Status", "Owner & Action"], 1):
            ws_exc.Cells(6, c_i).Value = h
        style_header_row(ws_exc, 6, 7)
        for idx in range(11):
            r = 7 + idx
            ar = 6 + idx
            ws_exc.Cells(r, 1).Formula = f"=Action_Matrix!A{ar}"
            ws_exc.Cells(r, 2).Formula = f"=Action_Matrix!D{ar}"
            ws_exc.Cells(r, 3).Formula = f"=Action_Matrix!E{ar}"
            ws_exc.Cells(r, 4).Formula = f"=Action_Matrix!G{ar}"
            ws_exc.Cells(r, 5).Formula = f"=D{r}-Analysis!$B$11"
            ws_exc.Cells(r, 6).Formula = f'=IF(E{r}<-Olist_Exc_Margin,"EXCEPTION: BELOW TARGET","OK")'
            ws_exc.Cells(r, 7).Formula = f'=IF(F{r}="OK","Monitor in WBR","Marketing + Sales Mgr: Audit lead quality & speed")'
            ws_exc.Cells(r, 2).NumberFormat = "#,##0"
            ws_exc.Cells(r, 3).NumberFormat = "#,##0"
            ws_exc.Cells(r, 4).NumberFormat = "0.0%"
            ws_exc.Cells(r, 5).NumberFormat = "+0.0%;-0.0%;0.0%"
        ws_exc.Range(ws_exc.Cells(6, 1), ws_exc.Cells(17, 7)).Borders.LineStyle = 1
        ws_exc.Columns.AutoFit()

        # ---------------- 3c. Pilot_Scorecard ----------------
        ws_pil = recreate_sheet(wb, "Pilot_Scorecard", ws_exc)
        style_banner(
            ws_pil,
            8,
            "Pilot_Scorecard — Day-30 Follow-Up & Wolf Nurture Pilot",
            "Pilot columns are intentionally blank ('to be filled during the pilot'). Decision updates automatically once pilot results are entered."
        )
        for c_i, h in enumerate(["Metric", "Fair Baseline", "Target (Base)", "Pilot Control (to be filled)", "Pilot Treatment (to be filled)", "Stop Rule", "RAG Status", "Decision"], 1):
            ws_pil.Cells(4, c_i).Value = h
        style_header_row(ws_pil, 4, 8)
        pil_defs = [
            ("Share Closed Within 30d %", "=WBR_View!C7", 0.787, "Abort if SDR backlog > 48h", "0.0%"),
            ("Social + Email Fair Conv %", "=Impact_Calculator!D16", 0.102, "Abort if MQL volume drops > 30% with 0 lift", "0.0%"),
            ("Unknown / Blank Source Share %", "=WBR_View!C8", 0.02, "Abort if form abandonment rises > 2%", "0.0%"),
        ]
        for idx, (m, bf, tf, sr, fmt) in enumerate(pil_defs):
            r = 5 + idx
            ws_pil.Cells(r, 1).Value = m
            ws_pil.Cells(r, 2).Formula = bf
            ws_pil.Cells(r, 2).NumberFormat = fmt
            ws_pil.Cells(r, 3).Value = tf
            ws_pil.Cells(r, 3).NumberFormat = fmt
            ws_pil.Cells(r, 4).Interior.Color = 0xF1E6DC
            ws_pil.Cells(r, 5).Interior.Color = 0xF1E6DC
            ws_pil.Cells(r, 4).NumberFormat = fmt
            ws_pil.Cells(r, 5).NumberFormat = fmt
            ws_pil.Cells(r, 6).Value = sr
            if idx == 2:
                ws_pil.Cells(r, 7).Formula = f'=IF(ISBLANK(E{r}),"PENDING",IF(E{r}<=C{r},"GREEN",IF(E{r}<=B{r},"AMBER","RED")))'
                ws_pil.Cells(r, 8).Formula = f'=IF(ISBLANK(E{r}),"PENDING PILOT",IF(E{r}<=C{r},"SCALE",IF(E{r}<=B{r},"ITERATE","STOP")))'
            else:
                ws_pil.Cells(r, 7).Formula = f'=IF(ISBLANK(E{r}),"PENDING",IF(E{r}>=C{r},"GREEN",IF(E{r}>=B{r},"AMBER","RED")))'
                ws_pil.Cells(r, 8).Formula = f'=IF(ISBLANK(E{r}),"PENDING PILOT",IF(E{r}>=C{r},"SCALE",IF(E{r}>=B{r},"ITERATE","STOP")))'
        ws_pil.Range(ws_pil.Cells(4, 1), ws_pil.Cells(7, 8)).Borders.LineStyle = 1
        ws_pil.Columns.AutoFit()

        # ---------------- 3d. Lead_Dropoff (Additive View) ----------------
        ws_drp = recreate_sheet(wb, "Lead_Dropoff", ws_pil)
        style_banner(
            ws_drp,
            6,
            "Lead_Dropoff — Lost Leads by Channel & Days Since First Contact",
            "Additive analysis of leads that did not become deals (no seller retention data exists; late-2018 leads had less time to convert)."
        )
        for c_i, h in enumerate(["Channel (origin)", "All Leads", "Closed Deals", "Lost Leads", "Share of All Lost Leads", "Fair Lost Leads (Jan-May 2018)"], 1):
            ws_drp.Cells(4, c_i).Value = h
        style_header_row(ws_drp, 4, 6)
        for idx in range(11):
            r = 5 + idx
            ar = 6 + idx
            ws_drp.Cells(r, 1).Formula = f"=Action_Matrix!A{ar}"
            ws_drp.Cells(r, 2).Formula = f"=Action_Matrix!B{ar}"
            ws_drp.Cells(r, 3).Formula = f"=Action_Matrix!B{ar}*Action_Matrix!C{ar}"
            ws_drp.Cells(r, 4).Formula = f"=B{r}-C{r}"
            ws_drp.Cells(r, 5).Formula = f"=D{r}/D$16"
            ws_drp.Cells(r, 6).Formula = f"=Action_Matrix!D{ar}-Action_Matrix!E{ar}"
            ws_drp.Cells(r, 2).NumberFormat = "#,##0"
            ws_drp.Cells(r, 3).NumberFormat = "#,##0"
            ws_drp.Cells(r, 4).NumberFormat = "#,##0"
            ws_drp.Cells(r, 5).NumberFormat = "0.0%"
            ws_drp.Cells(r, 6).NumberFormat = "#,##0"
        ws_drp.Cells(16, 1).Value = "Total"
        ws_drp.Cells(16, 2).Formula = "=SUM(B5:B15)"
        ws_drp.Cells(16, 3).Formula = "=SUM(C5:C15)"
        ws_drp.Cells(16, 4).Formula = "=SUM(D5:D15)"
        ws_drp.Cells(16, 5).Formula = "=SUM(E5:E15)"
        ws_drp.Cells(16, 6).Formula = "=SUM(F5:F15)"
        ws_drp.Rows(16).Font.Bold = True
        ws_drp.Cells(16, 2).NumberFormat = "#,##0"
        ws_drp.Cells(16, 3).NumberFormat = "#,##0"
        ws_drp.Cells(16, 4).NumberFormat = "#,##0"
        ws_drp.Cells(16, 5).NumberFormat = "0.0%"
        ws_drp.Cells(16, 6).NumberFormat = "#,##0"
        ws_drp.Range(ws_drp.Cells(4, 1), ws_drp.Cells(16, 6)).Borders.LineStyle = 1
        ws_drp.Columns.AutoFit()

        # ---------------- 4. Extend Checks Sheet (rows 23-26) ----------------
        new_checks = [
            ("Action_Matrix: Fair leads add up to Jan-May 2018 total", "=Analysis!B9", "=Action_Matrix!D17", '=IF(ABS(C23-B23)<=E23,"OK","CHECK")', 0, "Action_Matrix vs Analysis!B9"),
            ("Action_Matrix: Fair deals add up to Jan-May 2018 total", "=Analysis!B10", "=Action_Matrix!E17", '=IF(ABS(C24-B24)<=E24,"OK","CHECK")', 0, "Action_Matrix vs Analysis!B10"),
            ("Impact_Calculator: R1 Base extra deals > 0", 1, "=Impact_Calculator!G16", '=IF(C25>=B25,"OK","CHECK")', 0, "Gap-closure sanity check"),
            ("WBR_View: Fair 30-day cohort conv matches 551/5998", "=551/5998", "=WBR_View!C5", '=IF(ABS(C26-B26)<=E26,"OK","CHECK")', 0.001, "WBR vs Jan-May 2018 30d wins"),
        ]
        for idx, (desc, exp_f, act_f, st_f, tol, src) in enumerate(new_checks):
            r = 23 + idx
            ws_checks.Cells(r, 1).Value = desc
            ws_checks.Cells(r, 2).Formula = exp_f if isinstance(exp_f, str) else None
            if not isinstance(exp_f, str):
                ws_checks.Cells(r, 2).Value = exp_f
            ws_checks.Cells(r, 3).Formula = act_f
            ws_checks.Cells(r, 4).Formula = st_f
            ws_checks.Cells(r, 5).Value = tol
            ws_checks.Cells(r, 6).Value = src

        # Shift legend row down to 28 and update D2 summary formula
        ws_checks.Cells(28, 1).Value = "Legend: blue = typed input taken from the raw CSV files or the Colab notebook; black = formula. Tolerance = largest allowed difference."
        ws_checks.Cells(2, 4).Formula = '=IF(COUNTIF(D5:D26,"CHECK")=0,"ALL CHECKS PASS","REVIEW: "&COUNTIF(D5:D26,"CHECK")&" check(s) failing")'
        ws_checks.Columns.AutoFit()

        com_retry(lambda: excel.CalculateFullRebuild())
        time.sleep(0.5)
        tmp_path = WB_PATH.replace(".xlsx", ".tmp.xlsx")
        if os.path.exists(tmp_path):
            os.remove(tmp_path)
        com_retry(lambda: wb.SaveAs(tmp_path, FileFormat=51))
        print("Extended Olist workbook successfully. Sheets =", wb.Worksheets.Count, "Checks D2 =", ws_checks.Cells(2, 4).Value)
    finally:
        if wb is not None:
            try:
                com_retry(lambda: wb.Close(False))
            except Exception:
                pass
        try:
            com_retry(lambda: excel.Quit())
        except Exception:
            pass
    if os.path.exists(tmp_path):
        os.replace(tmp_path, WB_PATH)


if __name__ == "__main__":
    main()
