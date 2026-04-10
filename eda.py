import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import os

# Set aesthetic style
sns.set_theme(style="whitegrid", palette="muted")
plt.rcParams['figure.figsize'] = (12, 8)
plt.rcParams['font.size'] = 12

def perform_eda(file_path):
    print(f"Loading data from {file_path}...")
    df = pd.read_csv(file_path)
    
    # 1. Basic Info and Summary Statistics
    print("\n--- Summary Statistics ---")
    summary_stats = df.describe()
    print(summary_stats)
    summary_stats.to_csv('plots/summary_statistics.csv')
    
    print("\n--- Missing Values ---")
    missing_values = df.isnull().sum()
    print(missing_values[missing_values > 0])
    
    # 2. Distribution of Numeric Features
    print("\nGenerating Histograms and Boxplots...")
    numeric_features = ['Age', 'Fare', 'SibSp', 'Parch']
    
    for feat in numeric_features:
        fig, axes = plt.subplots(1, 2, figsize=(15, 5))
        
        # Histogram
        sns.histplot(df[feat].dropna(), kde=True, ax=axes[0], color='skyblue')
        axes[0].set_title(f'Distribution of {feat}')
        
        # Boxplot
        sns.boxplot(x=df[feat], ax=axes[1], color='lightcoral')
        axes[1].set_title(f'Boxplot of {feat}')
        
        plt.tight_layout()
        plt.savefig(f'plots/{feat.lower()}_distribution.png')
        plt.close()

    # 3. Categorical Feature Distributions
    print("Generating categorical count plots...")
    cat_features = ['Survived', 'Pclass', 'Sex', 'Embarked']
    
    fig, axes = plt.subplots(2, 2, figsize=(15, 12))
    axes = axes.flatten()
    
    for i, feat in enumerate(cat_features):
        sns.countplot(data=df, x=feat, ax=axes[i], palette='viridis')
        axes[i].set_title(f'Count of {feat}')
        
        # Add percentages on top of bars
        total = len(df[feat].dropna())
        for p in axes[i].patches:
            percentage = '{:.1f}%'.format(100 * p.get_height()/total)
            x = p.get_x() + p.get_width() / 2 - 0.05
            y = p.get_y() + p.get_height() + 0.5
            axes[i].annotate(percentage, (x, y), size=12)

    plt.tight_layout()
    plt.savefig('plots/categorical_distributions.png')
    plt.close()

    # 4. Feature Relationships (Correlation Matrix)
    print("Generating Correlation Matrix...")
    # Select only numeric columns for correlation
    numeric_df = df.select_dtypes(include=[np.number])
    corr_matrix = numeric_df.corr()
    
    plt.figure(figsize=(10, 8))
    sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt=".2f", linewidths=0.5)
    plt.title('Correlation Matrix of Numeric Features')
    plt.savefig('plots/correlation_matrix.png')
    plt.close()

    # 5. Survival Analysis (Inferences)
    print("Generating Survival Analysis plots...")
    
    # Survival by Sex and Class
    plt.figure(figsize=(10, 6))
    sns.barplot(data=df, x='Pclass', y='Survived', hue='Sex')
    plt.title('Survival Rate by Class and Sex')
    plt.savefig('plots/survival_by_class_sex.png')
    plt.close()

    # Survival by Age
    plt.figure(figsize=(12, 6))
    sns.histplot(data=df, x='Age', hue='Survived', multiple='stack', kde=True)
    plt.title('Survival Distribution by Age')
    plt.savefig('plots/survival_by_age.png')
    plt.close()
    
    # 6. Pairplot for overall relationships
    print("Generating Pairplot (this may take a moment)...")
    pair_df = df[['Survived', 'Pclass', 'Sex', 'Age', 'Fare']].dropna()
    sns.pairplot(pair_df, hue='Survived', palette='husl', diag_kind='kde')
    plt.savefig('plots/pairplot.png')
    plt.close()

    print("\nEDA Completed! Results saved in 'plots' folder.")

if __name__ == "__main__":
    perform_eda('Titanic-Dataset.csv')
