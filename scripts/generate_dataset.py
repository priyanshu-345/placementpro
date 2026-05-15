"""
Generate a faithful synthetic replica of the Kaggle dataset:
  "College Student Placement Factors Dataset" by Sahil Islam007
  https://www.kaggle.com/datasets/sahilislam007/college-student-placement-factors-dataset

Columns (matching Kaggle schema):
  College_ID, IQ, Prev_Sem_Result, CGPA, Academic_Performance,
  Internship_Experience, Extra_Curricular_Score, Communication_Skills,
  Projects_Completed, Placement
"""

import numpy as np
import pandas as pd
import os

np.random.seed(42)
N = 1000

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE_DIR, "data", "placement_data.csv")

# College IDs (CLG0001 – CLG0020 for 20 colleges)
college_ids = [f"CLG{str(i).zfill(4)}" for i in np.random.randint(1, 21, N)]

# Branches
branches_list = ["CSE", "IT", "ECE", "MECH", "CIVIL"]
branches = np.random.choice(branches_list, N, p=[0.3, 0.25, 0.2, 0.15, 0.1])

# Companies
companies_list = ["Google", "Microsoft", "Amazon", "TCS", "Infosys", "Wipro", "Accenture"]

# IQ – normally distributed around 100, sd=15, clipped to [70, 145]
iq = np.clip(np.random.normal(100, 15, N), 70, 145).astype(int)

# CGPA – 5.0 to 10.0, positively correlated with IQ
cgpa = np.clip(5.0 + (iq - 70) / 75 * 4.5 + np.random.normal(0, 0.5, N), 5.0, 10.0).round(2)

# Prev_Sem_Result – correlated with CGPA
prev_sem = np.clip(cgpa + np.random.normal(0, 0.4, N), 5.0, 10.0).round(2)

# Academic_Performance – 1 to 10, correlated with CGPA
acad_perf = np.clip(np.round((cgpa - 5.0) / 5.0 * 9 + 1 + np.random.normal(0, 1, N)), 1, 10).astype(int)

# Internship_Experience – Yes/No; higher CGPA → higher chance
intern_prob = np.clip(0.2 + (cgpa - 5.0) / 5.0 * 0.6, 0.2, 0.8)
internship = np.where(np.random.rand(N) < intern_prob, "Yes", "No")

# Extra_Curricular_Score – 0 to 10
extra = np.clip(np.random.normal(5, 2, N), 0, 10).round(1)

# Communication_Skills – 1 to 10
comm = np.clip(np.random.normal(6, 2, N), 1, 10).round(1).astype(int)
comm = np.clip(comm, 1, 10)

# Projects_Completed – 0 to 5
projects = np.clip(np.random.poisson(2, N), 0, 5)

# Placement – logistic model using all features
logit = (
    -8.0
    + 0.04 * (iq - 70)
    + 0.6  * (cgpa - 5.0)
    + 0.3  * acad_perf
    + 0.5  * (internship == "Yes").astype(int)
    + 0.15 * extra
    + 0.3  * comm
    + 0.4  * projects
    + np.random.normal(0, 0.5, N)
)
placement_prob = 1 / (1 + np.exp(-logit))
placement = np.where(placement_prob > 0.5, "Yes", "No")

# Salary (LPA) - Only for placed students
salary = np.zeros(N)
placed_indices = np.where(placement == "Yes")[0]
# Base salary depends on CGPA and IQ, with some randomness
salary[placed_indices] = np.clip(
    3.0 + (cgpa[placed_indices] - 5.0) * 2.0 + (iq[placed_indices] - 90) * 0.1 + np.random.normal(0, 1.5, len(placed_indices)),
    3.5, 45.0
).round(2)

# Assigned Company - Only for placed students
assigned_company = np.array(["None"] * N, dtype=object)
for i in placed_indices:
    if salary[i] > 25:
        assigned_company[i] = np.random.choice(["Google", "Microsoft", "Amazon"])
    elif salary[i] > 12:
        assigned_company[i] = np.random.choice(["Accenture", "Amazon", "Microsoft"])
    else:
        assigned_company[i] = np.random.choice(["TCS", "Infosys", "Wipro", "Accenture"])

df = pd.DataFrame({
    "College_ID":             college_ids,
    "Branch":                 branches,
    "IQ":                     iq,
    "Prev_Sem_Result":        prev_sem,
    "CGPA":                   cgpa,
    "Academic_Performance":   acad_perf,
    "Internship_Experience":  internship,
    "Extra_Curricular_Score": extra,
    "Communication_Skills":   comm,
    "Projects_Completed":     projects,
    "Placement":              placement,
    "Salary":                 salary,
    "Company":                assigned_company
})

df.to_csv(OUT, index=False)
placed_pct = (df["Placement"] == "Yes").mean() * 100
avg_salary = df[df["Placement"] == "Yes"]["Salary"].mean()
print(f"[SUCCESS] Generated {N} rows -> {OUT}")
print(f"    Placement rate : {placed_pct:.1f}%")
print(f"    Avg Salary     : {avg_salary:.2f} LPA")
print(f"    Avg CGPA       : {df['CGPA'].mean():.2f}")
print(f"    Avg IQ         : {df['IQ'].mean():.1f}")
print(df.head())
