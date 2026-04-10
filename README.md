# Titanic Exploratory Data Analysis (EDA) - Task 2

## Project Overview
This project performs an Exploratory Data Analysis (EDA) on the Titanic dataset to understand the factors that influenced passenger survival. This is part of the Task 2 assignment for the internship.

## Dataset
The dataset used is `Titanic-Dataset.csv`, which contains information about 891 passengers, including:
- **Survived**: Survival (0 = No, 1 = Yes)
- **Pclass**: Ticket class (1 = 1st, 2 = 2nd, 3 = 3rd)
- **Sex**: Passenger gender
- **Age**: Age in years
- **SibSp**: # of siblings / spouses aboard the Titanic
- **Parch**: # of parents / children aboard the Titanic
- **Fare**: Passenger fare
- **Embarked**: Port of Embarkation (C = Cherbourg, Q = Queenstown, S = Southampton)

## Objective
- Generate summary statistics.
- Visualize distributions of numeric and categorical features.
- Explore correlations between features.
- Identify patterns and trends related to survival.

## Key Findings
1. **Gender**: Females had a significantly higher survival rate (~74%) than males (~19%).
2. **Social Class**: Passengers in 1st Class were much more likely to survive than those in 3rd Class.
3. **Age**: Children under the age of 5 had a higher survival rate than other age groups.
4. **Correlations**: Survival is negatively correlated with `Pclass` (higher class equals better survival) and positively correlated with `Fare`.

## Files in the Repository
- `Titanic-Dataset.csv`: The raw dataset.
- `eda.py`: Python script used for the analysis.
- `plots/`: Directory containing all generated visualizations (Histograms, Boxplots, Correlation Heatmap, etc.).
- `summary_statistics.csv`: CSV file containing detailed statistical summaries.

## How to Run
1. Ensure you have Python installed.
2. Install dependencies: `pip install pandas matplotlib seaborn`
3. Run the analysis: `python eda.py`

## Visualizations Preview
The script generates several plots in the `plots/` folder:
- `categorical_distributions.png`: Counts of survived, sex, and class.
- `correlation_matrix.png`: Heatmap showing feature relationships.
- `survival_by_class_sex.png`: Barplot of survival rates by class and gender.
- `survival_by_age.png`: Stacked histogram of survival by age.
