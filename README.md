#  Titanic: Exploratory Data Analysis (EDA)


## 📌 Overview
Exploratory Data Analysis (EDA) is the most crucial step before any modeling. It is the process of performing initial investigations on data to discover patterns, spot anomalies, and test hypotheses using summary statistics and graphical representations. 

This project demonstrates a meticulous, structured approach to understanding the legendary Titanic dataset. By analyzing demographic and socio-economic variables, we uncover the underlying factors that determined survival on that fateful night in 1912.

---

## 📊 Dataset Description
The Titanic dataset contains records of 891 passengers. The objective is to analyze features that have the strongest correlation with survival.

| Column | Data Type | Description |
| :--- | :--- | :--- |
| **PassengerId** | Integer | Unique identifier per passenger |
| **Survived** | Integer | Target variable (0 = No, 1 = Yes) |
| **Pclass** | Integer | Ticket class (1 = 1st, 2 = 2nd, 3 = 3rd) |
| **Sex** | String | Gender of the passenger |
| **Age** | Float | Age in years |
| **SibSp** | Integer | # of siblings / spouses aboard |
| **Parch** | Integer | # of parents / children aboard |
| **Fare** | Float | Fare paid in British pounds |
| **Embarked** | String | Port of embarkation (C, Q, S) |

---

## 🛠️ Tools and Libraries
| Library | Purpose |
| :--- | :--- |
| **Python 3.x** | Core programming language |
| **pandas** | Data manipulation and summary statistics |
| **numpy** | Numerical computing |
| **matplotlib** | Fundamental data visualization |
| **seaborn** | Advanced statistical visualization |
| **plotly** | Interactive data exploration |

---

## 📁 Project Structure
```text
Task-2/
|-- Titanic-Dataset.csv        # Raw dataset
|-- eda.py                     # Main analysis script
|-- README.md                  # Professional documentation
|-- plots/                     # Generated Visualizations
    |-- 1_histograms.png       # Feature distributions
    |-- 2_boxplots.png         # Outlier detection
    |-- 3_heatmap.png          # Correlation matrix
    |-- ...                    # Categorical analysis plots
    |-- 9_interactive.html     # Plotly interactive bonus
```

---

## ⚙️ Code Architecture
The `eda.py` script is organized into 10 logical milestones following professional standards for readability and modularity.

| Milestone | Function | Description |
| :--- | :--- | :--- |
| **1** | `load_data()` | Ingestion and initial `head()` / `info()` audit. |
| **2 & 3** | `summary_stats()` | Numerical and categorical summary statistics & null check. |
| **4 & 5** | `plot_univariate()` | Feature distributions and outlier detection (Boxplots). |
| **6 & 7** | `plot_multivariate()` | Heatmap and Pairplots for feature inter-dependencies. |
| **8** | `plot_survival_analysis()` | Consolidated 2x2 grid of survival drivers (Sex, Class, Age). |
| **10** | `plotly_interactive()` | Generation of an interactive HTML report. |

---

## 🔍 Analytical Steps & Insights

### Step 1 — Summary Statistics & Data Health
The data was audited for skewness and central tendency.
*   **Fare**: Highly right-skewed with a median of £14.45 but a max of £512.
*   **Missing Values**: Identified 177 missing entries in `Age` and 687 in `Cabin`.

### Step 2 — Univariate Analysis (Distributions & Outliers)
We used histograms and boxplots to visualize the spread and detect anomalies. 
```python
df.hist(figsize=(12,10), color='teal', edgecolor='black')
```
*   **Insight**: Most passengers were in the 20-40 age range. Boxplots confirmed significant outliers in the `Fare` column.

### Step 3 — Survival Driver Analysis
We utilized a consolidated 2x2 grid of charts to compare features against survival.
*   **Gender Driver**: A stark contrast was found—Females survived at a drastically higher rate (~74%) than males (~19%).
*   **Class Driver**: 1st Class passengers had a significantly higher survival probability.

### Step 4 — Correlation Mapping
A heatmap was generated to identify how features move together, confirming that socio-economic status (Class/Fare) and Gender are the strongest predictors.

---

## 📌 Key Insights (Final Report)
- ✔ **Gender Priority**: Females had a significantly higher survival rate than males.
- ✔ **Socio-Economic Impact**: Higher class passengers survived more frequently.
- ✔ **Economic Factor**: Ticket Fare positively correlates with survival.
- ✔ **Demographic Influence**: Age has a weaker influence than gender/class.
- ✔ **Data Integrity**: Significant missing values in `Age` and `Cabin` need attention.
- ✔ **Outliers**: `Fare` is highly skewed with extreme outliers reaching £512.

---

## 🚀 Interactive Visualization (Bonus)
The project includes a **Plotly Interactive Histogram** (`plots/9_interactive_age_survival.html`). 
*   **Why interactive?** It allows for granular exploration—users can zoom into specific age brackets (e.g., infants vs. elderly) and hover to see exact survival counts that are often lost in static images.

---

## 🧠 Key Concepts Applied
1.  **Central Tendency (Median vs Mean)**: Used median to interpret skewed "Fare" data as it is more robust to outliers.
2.  **Dispersion Audit**: Used Boxplots to visualize the Interquartile Range (IQR) and identify data anomalies.
3.  **Bivariate Correlation**: Using heatmaps to avoid "Multicollinearity" in future modeling phases.
4.  **Data Visualization Literacy**: Choosing appropriate charts (Histograms for continuous data, Countplots for categorical).

---
*Developed as part of my Internship Journey. Ready for Task 3: Predictive Modeling!*
