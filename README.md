# 🎓 Trendify – College Placement Analysis System

## 📌 Project Overview
**Trendify** is a structured College Placement Analysis System designed to analyze placement trends, identify the highest salary packages (if relevant data is provided), and uncover in-demand skills. It helps students and institutions make informed decisions through data-driven insights, statistical modeling, and interactive dashboards.

This project utilizes a structured synthetic dataset based on the [Kaggle: College Student Placement Factors Dataset](https://www.kaggle.com/datasets/sahilislam007/college-student-placement-factors-dataset).

---

## 🛠️ Tools & Technologies
The architecture strictly follows a flexible methodology:
1. **Python** (Pandas, NumPy, Matplotlib) — Data Collection, Cleaning, Visualization, and Exploratory Data Analysis (EDA)
2. **HTML/JavaScript** (Chart.js) — Immediate Interactive Quick Dashboard
3. **R / RStudio** (dplyr, ggplot2, corrplot) — Deep Statistical Analysis (Optional Advanced Track)
4. **Tableau** — Advanced visualization dashboard (Optional Advanced Track)

---

## 🚀 How to Run the Project & See the Results Instantly

Because installing R and Tableau takes time, you can run the built-in visual pipeline to **immediately see the project working**.

### Automated Execution (Recommended)
You can run the entire pipeline, generate data, output analysis, and open visuals automatically by running:
```bash
python main.py
```

---

### Manual Execution Steps

### Step 1: Generate & Clean the Data
```bash
python scripts/generate_dataset.py
python scripts/data_cleaning.py
```

### Step 2: Print Exploratory Insights to the Terminal
```bash
python scripts/analysis.py
```

### Step 3: Generate Visual Charts instantly
Run the following script to instantly generate 5 high-quality PNG charts. They will be saved to the `reports/` folder. Just open the files to see them!
```bash
python scripts/visualization.py
```

### Step 4: Open the Live Interactive Dashboard
Instead of setting up Tableau, just open the live multi-page dashboard securely contained in your project folders:
1. Navigate to the `dashboard/` folder.
2. Open `index.html` in your favorite web browser (Chrome, Edge, Safari).
3. **Login/Register**: Use the new Maroon & Black themed authentication pages.
4. **Dashboard**: Access the main `dashboard.html` to see the live interactive charts!

---

## 📈 R and Tableau Pipeline (Advanced Extension)
If you have R and Tableau installed, you may also utilize the advanced analytical tools:
1. Run `Rscript scripts/statistical_analysis.R` to run T-tests and Logistic Regression models.
2. Link Tableau Data Source directly to `data/placement_data_clean.csv`.
