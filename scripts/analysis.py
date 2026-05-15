"""
Trendify – Advanced Analysis Script
Runs comprehensive EDA on the Kaggle-schema placement dataset.
"""

import pandas as pd
import numpy as np
import os

BASE_DIR   = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLEAN_DATA = os.path.join(BASE_DIR, "data", "placement_data_clean.csv")


def load():
    if not os.path.exists(CLEAN_DATA):
        raise FileNotFoundError("Run data_cleaning.py first.")
    return pd.read_csv(CLEAN_DATA)


# ── 1. Placement Rate Overview ─────────────────────────────────────────────
def overview(df):
    total   = len(df)
    placed  = (df["Placement"] == "Yes").sum()
    rate    = placed / total * 100
    print(f"\n{'='*55}")
    print(f"  TOTAL STUDENTS   : {total}")
    print(f"  PLACED           : {placed}  ({rate:.1f}%)")
    print(f"  NOT PLACED       : {total - placed}  ({100-rate:.1f}%)")
    print(f"{'='*55}")
    return {"total": total, "placed": placed, "rate": rate}


# ── 2. Feature Averages: Placed vs Not Placed ──────────────────────────────
def placed_vs_not(df):
    num_cols = ["IQ","CGPA","Prev_Sem_Result","Academic_Performance",
                "Extra_Curricular_Score","Communication_Skills","Projects_Completed"]
    grp = df.groupby("Placement")[num_cols].mean().round(2)
    print("\n-- Avg Feature Values: Placed vs Not Placed ------------")
    print(grp.T.to_string())
    return grp


# -- 3. Internship Impact --------------------------------------------------
def internship_impact(df):
    grp = df.groupby("Internship_Experience")["Placement"].apply(
        lambda s: round((s == "Yes").mean() * 100, 2)
    ).reset_index()
    grp.columns = ["Internship", "Placement_Rate_%"]
    print("\n-- Internship Impact on Placement ----------------------")
    print(grp.to_string(index=False))
    return grp


# -- 4. CGPA Bucket Analysis ------------------------------------------------
def cgpa_bucket(df):
    bins   = [5, 6, 7, 8, 9, 10]
    labels = ["5-6","6-7","7-8","8-9","9-10"]
    df = df.copy()
    df["CGPA_Band"] = pd.cut(df["CGPA"], bins=bins, labels=labels, include_lowest=True)
    grp = df.groupby("CGPA_Band", observed=True)["Placement"].apply(
        lambda s: round((s == "Yes").mean() * 100, 2)
    ).reset_index()
    grp.columns = ["CGPA_Band","Placement_Rate_%"]
    print("\n-- CGPA Band -> Placement Rate --------------------------")
    print(grp.to_string(index=False))
    return grp


# -- 5. Projects Completed Analysis -----------------------------------------
def projects_analysis(df):
    grp = df.groupby("Projects_Completed")["Placement"].apply(
        lambda s: round((s == "Yes").mean() * 100, 2)
    ).reset_index()
    grp.columns = ["Projects","Placement_Rate_%"]
    print("\n-- Projects Completed -> Placement Rate -----------------")
    print(grp.to_string(index=False))
    return grp


# -- 6. IQ Analysis ---------------------------------------------------------
def iq_analysis(df):
    bins   = [60, 80, 90, 100, 110, 120, 145]
    labels = ["60-80","80-90","90-100","100-110","110-120","120+"]
    df = df.copy()
    df["IQ_Band"] = pd.cut(df["IQ"], bins=bins, labels=labels, include_lowest=True)
    grp = df.groupby("IQ_Band", observed=True)["Placement"].apply(
        lambda s: round((s == "Yes").mean() * 100, 2)
    ).reset_index()
    grp.columns = ["IQ_Band","Placement_Rate_%"]
    print("\n-- IQ Band -> Placement Rate ----------------------------")
    print(grp.to_string(index=False))
    return grp


# -- 7. Communication Skills Analysis ---------------------------------------
def comm_analysis(df):
    grp = df.groupby("Communication_Skills")["Placement"].apply(
        lambda s: round((s == "Yes").mean() * 100, 2)
    ).reset_index()
    grp.columns = ["Comm_Score","Placement_Rate_%"]
    print("\n-- Communication Score -> Placement Rate ----------------")
    print(grp.to_string(index=False))
    return grp


# -- 8. Correlation Matrix --------------------------------------------------
def correlation(df):
    df2 = df.copy()
    df2["Placed_01"] = (df2["Placement"] == "Yes").astype(int)
    df2["Intern_01"] = (df2["Internship_Experience"] == "Yes").astype(int)
    cols = ["IQ","CGPA","Prev_Sem_Result","Academic_Performance",
            "Extra_Curricular_Score","Communication_Skills",
            "Projects_Completed","Intern_01","Placed_01"]
    corr = df2[cols].corr().round(3)
    print("\n-- Correlation Matrix ----------------------------------")
    print(corr.to_string())
    return corr


# -- 9. College-wise Analysis -----------------------------------------------
def college_analysis(df):
    grp = df.groupby("College_ID").agg(
        Students   = ("Placement","count"),
        Placed     = ("Placement", lambda s: (s=="Yes").sum()),
        Avg_CGPA   = ("CGPA","mean"),
        Avg_IQ     = ("IQ","mean"),
    ).round(2)
    grp["Placement_Rate_%"] = (grp["Placed"] / grp["Students"] * 100).round(1)
    grp.sort_values("Placement_Rate_%", ascending=False, inplace=True)
    print("\n-- Top 10 Colleges by Placement Rate -------------------")
    print(grp.head(10).to_string())
    return grp


# ── Main ───────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    df = load()

    overview(df)
    placed_vs_not(df)
    internship_impact(df)
    cgpa_bucket(df)
    projects_analysis(df)
    iq_analysis(df)
    comm_analysis(df)
    correlation(df)
    college_analysis(df)

    print("\n[SUCCESS] analysis.py finished.")
