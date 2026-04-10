# 🚢 Titanic Dataset: Exploratory Data Analysis (EDA)
### Data Science Internship - Task 2

![Banner](https://img.shields.io/badge/Internship-Task--2-blue?style=for-the-badge)
![Tools](https://img.shields.io/badge/Python-Pandas-Seaborn-Matplotlib-green?style=for-the-badge)

## 📌 Project Overview
This repository contains a comprehensive Exploratory Data Analysis (EDA) on the legendary Titanic dataset. As part of my first internship task, I've followed a structured 10-step analytical roadmap to uncover the factors that influenced passenger survival.

---

## 🛠️ Methodology & Analytical Roadmap
I followed a professional data science workflow as outlined in the Task 2 guidelines:

1. **Basic Overview**: Loaded the data and performed an initial audit of the structure.
2. **Summary Statistics**: Calculated means, medians, and distributions for both numerical and categorical data.
3. **Missing Values Check**: Identified critical gaps (Age, Cabin) that require handling.
4. **Distribution Analysis**: Used histograms to visualize data spread and skewness.
5. **Outlier Detection**: Identified extreme values in `Fare` and `Age` using boxplots.
6. **Correlation Matrix**: Mapped relationships between variables to find key survival predictors.
7. **Pairplots**: Visualized multi-dimensional clusters and survival patterns.
8. **Survival Analysis**: Deep-dive countplots into Gender, Class, and Age survival distributions.
9. **Key Insights**: Extracted actionable findings (see below).
10. **Interactive Bonus**: Developed an interactive Plotly chart for dynamic data exploration.

---

## 📌 9. Key Insights (Final Report)
Based on the analysis, the following core findings were identified:

- ✔ **Gender Priority**: Females had a significantly higher survival rate than males, confirming the maritime protocols of the time.
- ✔ **Socio-Economic Impact**: Higher class passengers (1st Class) survived more frequently than those in lower classes, reflecting the impact of ticket class on safety access.
- ✔ **Economic Factor**: Ticket Fare positively correlates with survival, reinforcing the class-based survival trend.
- ✔ **Demographic Influence**: Age has a weaker overall influence on survival compared to gender and class, though a spike in survival for young children was observed.
- ✔ **Data Integrity**: The dataset contains significant missing values in the `Age` and `Cabin` columns, which are critical for future feature engineering.
- ✔ **Outliers**: The `Fare` feature is highly skewed with extreme outliers reaching up to $512, which may require scaling.

---

## 🚀 10. Interactive Visualization (Bonus)
I have included an interactive **Plotly** visualization to allow for deeper data exploration.
- **File**: `plots/10_interactive_age_survival.html`
- **Utility**: This interactive histogram allows users to hover, zoom, and filter data by age and survival status dynamically in any web browser.

---

## 📂 Repository Structure
- `Titanic-Dataset.csv` : Raw data source.
- `eda.py` : The full analysis pipeline script following the 10-step guide.
- `plots/` : High-resolution exports (Histograms, Boxplots, Heatmaps) and the Interactive HTML.
- `summary_statistics.csv` : Detailed numerical overview for quick reference.

---
*Created with passion as part of my internship journey. Ready for Task 3: Predictive Modeling!*
