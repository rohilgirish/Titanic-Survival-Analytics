import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import plotly.express as px
import os

# Set aesthetic style for Seaborn/Matplotlib
sns.set_theme(style="whitegrid")

def perform_comprehensive_eda(file_path):
    print("Starting Step 1: Basic Overview of Data...")
    df = pd.read_csv(file_path)
    print("\n--- Basic Info ---")
    print(df.info())
    print("\n--- First 5 Rows ---")
    print(df.head())

    print("\nStarting Step 2: Summary Statistics...")
    print("\n--- Numerical Summary ---")
    print(df.describe())
    print("\n--- Categorical Summary ---")
    print(df.describe(include='object'))

    print("\nStarting Step 3: Missing Values Check...")
    missing = df.isnull().sum()
    print(missing[missing > 0])

    # Ensure plots directory exists
    if not os.path.exists('plots'):
        os.makedirs('plots')

    print("\nStarting Step 4: Histograms (Distribution)...")
    df.hist(figsize=(12,10), color='teal', edgecolor='black')
    plt.suptitle("Feature Distributions", fontsize=16)
    plt.tight_layout(rect=[0, 0.03, 1, 0.95])
    plt.savefig('plots/04_histograms.png')
    plt.close()

    print("\nStarting Step 5: Boxplots (Outlier Detection)...")
    plt.figure(figsize=(10,6))
    sns.boxplot(data=df[['Age','Fare']], palette="Set2")
    plt.title("Outlier Detection: Age and Fare")
    plt.savefig('plots/05_boxplots.png')
    plt.close()

    print("\nStarting Step 6: Correlation Matrix...")
    plt.figure(figsize=(10,6))
    sns.heatmap(df.corr(numeric_only=True), annot=True, cmap='coolwarm', fmt=".2f")
    plt.title("Correlation Matrix")
    plt.savefig('plots/06_correlation_heatmap.png')
    plt.close()

    print("\nStarting Step 7: Pairplot (Feature Relationships)...")
    pair_plot = sns.pairplot(df[['Survived','Pclass','Age','Fare']], hue='Survived', palette='husl')
    pair_plot.savefig('plots/07_pairplot.png')
    plt.close()

    print("\nStarting Step 8: Survival Analysis...")
    # 8a. Survival Count
    plt.figure(figsize=(6,4))
    sns.countplot(x='Survived', data=df, palette='viridis')
    plt.title("Overall Survival Count (0=No, 1=Yes)")
    plt.savefig('plots/08a_survival_count.png')
    plt.close()

    # 8b. Survival by Gender
    plt.figure(figsize=(8,5))
    sns.countplot(x='Sex', hue='Survived', data=df, palette='magma')
    plt.title("Survival by Gender")
    plt.savefig('plots/08b_survival_by_gender.png')
    plt.close()

    # 8c. Survival by Class
    plt.figure(figsize=(8,5))
    sns.countplot(x='Pclass', hue='Survived', data=df, palette='cubehelix')
    plt.title("Survival by Ticket Class")
    plt.savefig('plots/08c_survival_by_class.png')
    plt.close()

    # 8d. Age Distribution by Survival
    plt.figure(figsize=(10,6))
    sns.histplot(data=df, x='Age', hue='Survived', kde=True, palette='cool', multiple="stack")
    plt.title("Age Distribution by Survival Status")
    plt.savefig('plots/08d_age_survival_dist.png')
    plt.close()

    print("\nStarting Step 10: Plotly Interactive Bonus...")
    fig = px.histogram(df, x="Age", color="Survived", 
                       title="Interactive: Age vs Survival",
                       labels={"Survived": "Survived (1=Yes)"},
                       marginal="box", # Adds boxplot on top
                       template="plotly_dark")
    fig.write_html("plots/10_interactive_age_survival.html")
    print("Done! Plotly chart saved as 'plots/10_interactive_age_survival.html'")

    print("\nEDA Completed! All artifacts are in the 'plots/' folder.")

if __name__ == "__main__":
    perform_comprehensive_eda('Titanic-Dataset.csv')
