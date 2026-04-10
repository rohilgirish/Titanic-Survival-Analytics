# Titanic: Exploratory Data Analysis (EDA)
### Data Science Internship - Task 2

## Overview
Exploratory Data Analysis (EDA) is the most crucial step before any modeling. It is the process of performing initial investigations on data to discover patterns, spot anomalies, and test hypotheses using summary statistics and graphical representations. 

This project demonstrates a meticulous, structured approach to understanding the legendary Titanic dataset. By analyzing demographic and socio-economic variables, we uncover the underlying factors that determined survival on that fateful night in 1912.

---

## Initial Hypotheses
Before commencing the visual and statistical analysis, the following assumptions were made:
- Women and children had significantly higher survival chances due to maritime rescue protocols.
- Higher-class passengers (1st Class) had priority access to lifeboats and safety information.
- Wealth (measured by ticket Fare) positively influenced survival probability.

**EDA results validated these hypotheses through empirical evidence.**

---

## Dataset Description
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

## Tools and Libraries
| Library | Purpose |
| :--- | :--- |
| **Python 3.x** | Core programming language |
| **pandas** | Data manipulation and summary statistics |
| **numpy** | Numerical computing |
| **matplotlib** | Fundamental data visualization |
| **seaborn** | Advanced statistical visualization |
| **plotly** | Interactive data exploration |

---

## Code Architecture
The `eda.py` script is organized into logical milestones following professional standards for readability and modularity.

| Milestone | Function | Description |
| :--- | :--- | :--- |
| **1** | `load_data()` | Ingestion and initial data audit. |
| **2 & 3** | `summary_stats()` | Statistical summary statistics & null check. |
| **4 & 5** | `plot_univariate()` | Feature distributions and outlier detection (Boxplots). |
| **6 & 7** | `plot_multivariate()` | Heatmap and Pairplots for feature inter-dependencies. |
| **8** | `plot_survival_analysis()` | Consolidated 2x2 grid of survival drivers (Sex, Class, Age). |
| **10** | `plotly_interactive()` | Generation of an interactive HTML report. |

---

## Analytical Steps & Insights

### Step 1 — Summary Statistics & Data Health
The data was audited for skewness and central tendency.
- **Fare**: Highly right-skewed with a median of £14.45 but a max of £512.
- **Missing Values**: Identified 177 missing entries in **Age** and 687 in **Cabin**.

### Step 2 — Univariate Analysis (Distributions & Outliers)
We used histograms and boxplots to visualize the spread and detect anomalies. 
- **Insight**: Most passengers were in the 20-40 age range. Boxplots confirmed significant outliers in the **Fare** column.

### Step 3 — Survival Driver Analysis
We utilized a consolidated 2x2 grid of charts to compare features against survival.
- **Gender Driver**: Females survived at a drastically higher rate (~74%) than males (~19%).
- **Class Driver**: 1st Class passengers had a significantly higher survival probability.

### Step 4 — Correlation Mapping
A heatmap confirmed that socio-economic status (Class/Fare) and Gender are the strongest predictors.

---

## Key Insights (Final Report)
- **Gender Priority**: Females had a significantly higher survival rate than males.
- **Socio-Economic Impact**: Higher class passengers survived more frequently.
- **Economic Factor**: Ticket Fare positively correlates with survival.
- **Demographic Influence**: Age has a weaker influence than gender/class.
- **Data Integrity**: Significant missing values in Age and Cabin need attention.
- **Outliers**: Fare is highly skewed with extreme outliers reaching £512.

---

## Limitations
In the interest of rigorous data science, the following constraints were identified:
- **Missing Data**: The significant number of missing values in the **Age** column may affect the precision of age-based inferences.
- **Sparsity**: **Cabin** data was omitted from several visualizations due to 77% of it being null.
- **Sample Size**: The dataset represents only a subset (891) of the actual Titanic passenger list.
- **External Factors**: Survival was influenced by factors not captured here, such as ship structure, crew decisions, and distance to lifeboats.

---

## Feature Importance Preview
As a bridge to Task 3 (Predictive Modeling), the following features have been identified as the most influential for model training:
1. **Sex** (Primary Indicator)
2. **Pclass** (Social Status)
3. **Fare** (Economic Access)
4. **Age** (Moderate Impact)

These features will be prioritized for feature engineering and model optimization.

---

## Interactive Visualization (Bonus)
The project includes a **Plotly Interactive Histogram** (`plots/9_interactive_age_survival.html`). 
- **Utility**: Allows for granular exploration—users can zoom into specific age brackets (e.g., infants vs. elderly).

---

## Key Concepts Applied
1. **Central Tendency (Median vs Mean)**: Used median to interpret skewed "Fare" data as it is more robust to outliers.
2. **Dispersion Audit**: Used Boxplots to visualize the Interquartile Range (IQR) and identify data anomalies.
3. **Bivariate Correlation**: Analysis of relationships to avoid multicollinearity in modeling.
4. **Data Visualization Literacy**: Choosing appropriate charts for categorical vs. continuous data.

---

## Final Insight
Survival on the Titanic was not random—it followed a structured pattern driven by socio-economic status, gender norms, and access to resources.

---
*Developed as part of my Internship Journey. Ready for Task 3: Predictive Modeling!*
