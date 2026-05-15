# Trendify - Statistical Analysis
# This script performs statistical analysis on the placement dataset.
# It requires the 'readr', 'dplyr', 'ggplot2', and 'corrplot' packages.

# Load libraries (install if not present)
if (!require(readr)) install.packages("readr")
if (!require(dplyr)) install.packages("dplyr")
if (!require(corrplot)) install.packages("corrplot")
if (!require(ggplot2)) install.packages("ggplot2")

library(readr)
library(dplyr)
library(corrplot)
library(ggplot2)

# Set base paths
base_dir <- dirname(dirname(normalizePath(sys.frame(1)$ofile, winslash = "/", mustWork = FALSE)))
if (base_dir == "." || length(base_dir) == 0) {
    base_dir <- getwd()
    # Adjust if we are inside scripts/
    if (basename(base_dir) == "scripts") {
        base_dir <- dirname(base_dir)
    }
}

data_path <- file.path(base_dir, "data", "placement_data_clean.csv")
report_dir <- file.path(base_dir, "reports")

if (!dir.exists(report_dir)) {
  dir.create(report_dir)
}

print(paste("Loading data from:", data_path))

# Load the clean dataset
if(file.exists(data_path)) {
  df <- read_csv(data_path, show_col_types = FALSE)
} else {
  stop("Clean dataset not found. Please run Python data_cleaning.py first.")
}

# Ensure Placement is a factor
df$Placement_Factor <- as.factor(df$Placement)
df$Placed_Binary <- ifelse(df$Placement == "Yes", 1, 0)
df$Intern_Binary <- ifelse(df$Internship_Experience == "Yes", 1, 0)

print("\n--- Summary Statistics ---")
summary(df)

# 1. T-Test: Is there a significant difference in CGPA between Placed and Not Placed?
print("\n--- Two-Sample T-Test: CGPA by Placement ---")
ttest_cgpa <- t.test(CGPA ~ Placement_Factor, data = df)
print(ttest_cgpa)

# 2. T-Test: IQ vs Placement
print("\n--- Two-Sample T-Test: IQ by Placement ---")
ttest_iq <- t.test(IQ ~ Placement_Factor, data = df)
print(ttest_iq)

# 3. Correlation Matrix
print("\n--- Correlation Matrix ---")
num_cols <- df %>% select(IQ, CGPA, Prev_Sem_Result, Academic_Performance, 
                          Extra_Curricular_Score, Communication_Skills, 
                          Projects_Completed, Placed_Binary, Intern_Binary)

cor_matrix <- cor(num_cols, use = "complete.obs")
print(round(cor_matrix, 3))

# Save correlation plot
png(file.path(report_dir, "R_correlation_plot.png"), width = 800, height = 800, res=100)
corrplot(cor_matrix, method = "color", type = "upper", 
         addCoef.col = "black", tl.col = "black", tl.srt = 45,
         title = "Feature Correlation Matrix", mar=c(0,0,2,0))
dev.off()
print("[✓] Saved R_correlation_plot.png")

# 4. Logistic Regression: Predict Placement based on features
print("\n--- Logistic Regression Model Summary ---")
logit_model <- glm(Placed_Binary ~ IQ + CGPA + Academic_Performance + 
                     Intern_Binary + Extra_Curricular_Score + 
                     Communication_Skills + Projects_Completed, 
                   data = df, family = "binomial")

summary_model <- summary(logit_model)
print(summary_model)

# Save logistic regression summary to text file
capture.output(summary_model, file = file.path(report_dir, "R_statistical_summary.txt"))
capture.output(ttest_cgpa, file = file.path(report_dir, "R_statistical_summary.txt"), append = TRUE)

# 5. Boxplots for key features
png(file.path(report_dir, "R_boxplot_cgpa.png"), width = 600, height = 500)
ggplot(df, aes(x=Placement_Factor, y=CGPA, fill=Placement_Factor)) + 
  geom_boxplot() + 
  theme_minimal() + 
  labs(title="CGPA Distribution by Placement Status", x="Placement", y="CGPA") +
  scale_fill_manual(values=c("#F85149", "#3FB950"))
dev.off()
print("[✓] Saved R_boxplot_cgpa.png")

print("\n[✓] statistical_analysis.R completed successfully. Reports saved to 'reports/' directory.")
