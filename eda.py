import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import plotly.express as px
import os

# Set global aesthetic style
sns.set_theme(style="whitegrid")

def load_data(file_path):
    """Step 1: Load dataset and perform initial audit."""
    print("Step 1: Ingesting Data...")
    df = pd.read_csv(file_path)
    print(f"Data Loaded: {df.shape[0]} rows, {df.shape[1]} columns")
    return df

def summary_stats(df):
    """Step 2 & 3: Generate statistical summaries and check for nulls."""
    print("\nStep 2: Generating Summary Statistics...")
    print("\n--- Numerical Analysis ---\n", df.describe())
    print("\n--- Categorical Analysis ---\n", df.describe(include='object'))
    print("\nStep 3: Auditing Missing Values...")
    print(df.isnull().sum())

def plot_univariate(df):
    """Step 4 & 5: Analyze distributions and detect outliers."""
    print("\nStep 4: Plotting Distributions...")
    df.hist(figsize=(12,10), color='teal', edgecolor='black')
    plt.suptitle("Feature Distributions", fontsize=16)
    plt.tight_layout(rect=[0, 0.03, 1, 0.95])
    plt.savefig('plots/1_histograms.png')
    plt.close()

    print("Step 5: Detecting Outliers via Boxplots...")
    plt.figure(figsize=(10,6))
    sns.boxplot(data=df[['Age','Fare']], palette="Set2")
    plt.title("Outlier Detection: Age and Fare")
    plt.savefig('plots/2_boxplots.png')
    plt.close()

def plot_multivariate(df):
    """Step 6 & 7: Explore feature inter-dependencies."""
    print("\nStep 6: Generating Correlation Heatmap...")
    plt.figure(figsize=(10,6))
    sns.heatmap(df.corr(numeric_only=True), annot=True, cmap='coolwarm', fmt=".2f")
    plt.title("Feature Correlation Heatmap")
    plt.savefig('plots/3_correlation_heatmap.png')
    plt.close()

    print("Step 7: Generating Pairplot for Clusters...")
    pair_plot = sns.pairplot(df[['Survived','Pclass','Age','Fare']], hue='Survived', palette='husl')
    pair_plot.savefig('plots/4_pairplot.png')
    plt.close()

def plot_survival_analysis(df):
    """Step 8: Deep-dive into Survival Drivers."""
    print("\nStep 8: Conducting Bivariate Survival Analysis...")
    
    fig, axes = plt.subplots(2, 2, figsize=(15, 12))
    
    # Sex vs Survival
    sns.countplot(x='Sex', hue='Survived', data=df, palette='magma', ax=axes[0,0])
    axes[0,0].set_title("Survival count by Gender")
    
    # Class vs Survival
    sns.countplot(x='Pclass', hue='Survived', data=df, palette='cubehelix', ax=axes[0,1])
    axes[0,1].set_title("Survival count by Ticket Class")
    
    # Overall Survival
    sns.countplot(x='Survived', data=df, palette='viridis', ax=axes[1,0])
    axes[1,0].set_title("Overall Survival Distribution")
    
    # Age vs Survival
    sns.histplot(data=df, x='Age', hue='Survived', kde=True, palette='cool', multiple="stack", ax=axes[1,1])
    axes[1,1].set_title("Age Distribution by Survival Status")

    plt.tight_layout()
    plt.savefig('plots/5_survival_drivers.png') # Combined for cleaner structure
    plt.close()

def plotly_interactive(df):
    """Step 10: Generate Interactive Bonus Visualization."""
    print("\nStep 10: Generating Interactive Plotly Report...")
    fig = px.histogram(df, x="Age", color="Survived", 
                       title="Interactive Exploration: Age vs Survival",
                       labels={"Survived": "Survived (1=Yes)"},
                       marginal="box",
                       template="plotly_dark")
    fig.write_html("plots/9_interactive_age_survival.html")
    print("Done! Plotly chart is ready.")

def main():
    # Ensure plots directory exists
    if not os.path.exists('plots'):
        os.makedirs('plots')

    # Execute Pipeline
    dataset_path = 'Titanic-Dataset.csv'
    titanic_df = load_data(dataset_path)
    
    summary_stats(titanic_df)
    plot_univariate(titanic_df)
    plot_multivariate(titanic_df)
    plot_survival_analysis(titanic_df)
    plotly_interactive(titanic_df)

    print("\nProfessional EDA Pipeline Complete. All artifacts saved in 'plots/'.")

if __name__ == "__main__":
    main()
