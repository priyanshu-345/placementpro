"""
Trendify – Automatic Visualizations
Generates 10 dark-theme charts and saves them to reports/.
Run this script to immediately see data insights without Tableau.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

BASE_DIR   = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLEAN_DATA = os.path.join(BASE_DIR, "data", "placement_data_clean.csv")
OUT_DIR    = os.path.join(BASE_DIR, "reports")
os.makedirs(OUT_DIR, exist_ok=True)

COLORS = ["#4F8EF7","#F76B4F","#4FC78E","#F7D44F","#B44FF7"]

plt.rcParams.update({
    "figure.facecolor":"#0F1117","axes.facecolor":"#1A1D27",
    "axes.edgecolor":"#333","axes.labelcolor":"#CCC",
    "xtick.color":"#AAA","ytick.color":"#AAA","text.color":"#EEE",
    "grid.color":"#2A2D3A","grid.linestyle":"--","grid.alpha":0.6,
    "font.family":"sans-serif",
})

def load(): return pd.read_csv(CLEAN_DATA)

def save_fig(name):
    plt.savefig(os.path.join(OUT_DIR, name), dpi=150, bbox_inches="tight")
    # plt.close() removed so they can be shown at the end
    print(f"  [SUCCESS] {name}")

# 1. Placement Donut
def chart_placement_donut(df):
    counts = df["Placement"].value_counts()
    fig, ax = plt.subplots(figsize=(7,6))
    ax.pie(counts, labels=counts.index, colors=[COLORS[2], COLORS[1]],
           autopct="%1.1f%%", startangle=140, pctdistance=0.8,
           wedgeprops={"edgecolor":"#0F1117","linewidth":2}, textprops={"color":"#EEE","fontsize":13})
    ax.add_patch(plt.Circle((0,0), 0.60, fc="#0F1117"))
    ax.text(0, 0, f"{counts.get('Yes',0)/len(df)*100:.1f}%\nPlaced", ha="center", va="center", fontsize=18, fontweight="bold", color="#4FC78E")
    ax.set_title("Overall Placement Status", fontsize=15, fontweight="bold", pad=20)
    save_fig("chart01_placement_donut.png")

# 2. CGPA Bands
def chart_cgpa_band(df):
    df = df.copy()
    df["Band"] = pd.cut(df["CGPA"], bins=[5,6,7,8,9,10], labels=["5-6","6-7","7-8","8-9","9-10"], include_lowest=True)
    grp = df.groupby("Band", observed=True)["Placement"].apply(lambda s: (s=="Yes").mean()*100).round(2)
    fig, ax = plt.subplots(figsize=(8,5))
    ax.bar(grp.index, grp.values, color=COLORS[:5], width=0.55, zorder=3)
    ax.set_ylim(0,115); ax.set_xlabel("CGPA Band", fontsize=12); ax.set_ylabel("Placement Rate (%)", fontsize=12)
    ax.set_title("CGPA Band → Placement Rate", fontsize=15, fontweight="bold", pad=15)
    ax.grid(axis="y", zorder=0)
    save_fig("chart02_cgpa_placement_rate.png")

# 3. IQ Distribution
def chart_iq_distribution(df):
    placed, not_placed = df[df["Placement"]=="Yes"]["IQ"], df[df["Placement"]=="No"]["IQ"]
    fig, ax = plt.subplots(figsize=(9,5))
    ax.hist(placed, bins=20, alpha=0.7, color=COLORS[2], label="Placed", edgecolor="#0F1117")
    ax.hist(not_placed, bins=20, alpha=0.7, color=COLORS[1], label="Not Placed", edgecolor="#0F1117")
    ax.set_title("IQ Distribution", fontsize=14, fontweight="bold", pad=15)
    ax.legend(); ax.grid(axis="y", zorder=0)
    save_fig("chart03_iq_distribution.png")

# 4. Internship Impact
def chart_internship_impact(df):
    grp = df.groupby("Internship_Experience")["Placement"].apply(lambda s: (s=="Yes").mean()*100).round(2)
    fig, ax = plt.subplots(figsize=(7,5))
    ax.bar(["No Internship","Has Internship"], grp.values, color=[COLORS[1], COLORS[2]], width=0.4, zorder=3)
    ax.set_ylim(0,110); ax.set_title("Internship Impact on Placement", fontsize=15, fontweight="bold", pad=15)
    ax.grid(axis="y", zorder=0)
    save_fig("chart04_internship_impact.png")

# 5. Scatter Plot
def chart_scatter(df):
    fig, ax = plt.subplots(figsize=(10,6))
    ax.scatter(df[df["Placement"]=="No"]["CGPA"], df[df["Placement"]=="No"]["IQ"], color=COLORS[1], alpha=0.5, label="Not Placed")
    ax.scatter(df[df["Placement"]=="Yes"]["CGPA"], df[df["Placement"]=="Yes"]["IQ"], color=COLORS[2], alpha=0.6, label="Placed")
    ax.set_xlabel("CGPA"); ax.set_ylabel("IQ Score")
    ax.set_title("CGPA vs IQ - Coloured by Placement", fontsize=14, fontweight="bold", pad=15)
    ax.legend()
    save_fig("chart05_cgpa_iq_scatter.png")

if __name__ == "__main__":
    print("[INFO] Generating instant visualizations...\n")
    df = load()
    chart_placement_donut(df)
    chart_cgpa_band(df)
    chart_iq_distribution(df)
    chart_internship_impact(df)
    chart_scatter(df)
    print(f"\n[SUCCESS] 5 chart images saved to -> {OUT_DIR}")
    print("[INFO] Displaying charts on screen now... Close the windows to continue.")
    plt.show()
