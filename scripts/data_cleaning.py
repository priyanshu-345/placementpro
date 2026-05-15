"""
Trendify – Advanced Data Cleaning
Cleans the Kaggle-schema placement dataset.
"""

import pandas as pd
import numpy as np
import os

BASE_DIR   = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DATA   = os.path.join(BASE_DIR, "data", "placement_data.csv")
CLEAN_DATA = os.path.join(BASE_DIR, "data", "placement_data_clean.csv")


def load(path):
    df = pd.read_csv(path)
    print(f"[SUCCESS] Loaded  : {df.shape[0]} rows x {df.shape[1]} cols")
    return df


def inspect(df):
    print("\n-- Dtypes ------------------------------------------")
    print(df.dtypes)
    print("\n-- Missing Values ----------------------------------")
    print(df.isnull().sum())
    print("\n-- Describe ----------------------------------------")
    print(df.describe())


def clean(df):
    df = df.copy()

    # Strip strings
    for c in df.select_dtypes("object").columns:
        df[c] = df[c].str.strip().str.title()

    # Enforce Placement ∈ {Yes, No}
    df = df[df["Placement"].isin(["Yes", "No"])].copy()

    # Clip numeric ranges
    df["IQ"]                     = df["IQ"].clip(60, 160)
    df["CGPA"]                   = df["CGPA"].clip(5.0, 10.0).round(2)
    df["Prev_Sem_Result"]        = df["Prev_Sem_Result"].clip(5.0, 10.0).round(2)
    df["Academic_Performance"]   = df["Academic_Performance"].clip(1, 10)
    df["Extra_Curricular_Score"] = df["Extra_Curricular_Score"].clip(0, 10)
    df["Communication_Skills"]   = df["Communication_Skills"].clip(1, 10)
    df["Projects_Completed"]     = df["Projects_Completed"].clip(0, 5)
    df["Salary"]                 = df["Salary"].clip(0, 50).round(2)

    # Ensure Branch and Company are Title Case
    df["Branch"]  = df["Branch"].fillna("Unknown").str.strip().str.upper() # Branches like CSE, IT should be upper
    df["Company"] = df["Company"].fillna("None").str.strip().str.title()

    # Fill missing numeric with median
    num_cols = df.select_dtypes(include=np.number).columns
    df[num_cols] = df[num_cols].fillna(df[num_cols].median())

    # Drop duplicates
    before = len(df)
    df.drop_duplicates(inplace=True)
    df.reset_index(drop=True, inplace=True)
    print(f"\n[SUCCESS] Removed {before - len(df)} duplicates. Final: {df.shape}")
    return df


def save(df, path):
    df.to_csv(path, index=False)
    # Extract json into javascript file to bypass CORS issues for local html
    js_path = path.replace(".csv", ".js")
    with open(js_path, "w") as f:
        f.write("const PLACEMENT_DATA = " + df.to_json(orient='records') + ";")
    print(f"[SUCCESS] Saved   : {path}")


if __name__ == "__main__":
    df = load(RAW_DATA)
    inspect(df)
    df = clean(df)
    save(df, CLEAN_DATA)
    print("\n[SUCCESS] data_cleaning.py finished.")
