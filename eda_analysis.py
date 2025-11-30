import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import fetch_california_housing
import os

# Set style
sns.set(style="whitegrid")

def load_data():
    print("Loading California Housing dataset...")
    housing = fetch_california_housing()
    df = pd.DataFrame(housing.data, columns=housing.feature_names)
    df['Target'] = housing.target
    print(f"Dataset loaded: {df.shape[0]} rows, {df.shape[1]} columns")
    return df

def perform_eda(df):
    print("\n--- Basic Statistics ---")
    print(df.describe())
    
    print("\n--- Missing Values ---")
    print(df.isnull().sum())
    
    # Create output directory for plots
    os.makedirs("plots", exist_ok=True)
    
    # 1. Distribution of Target Variable
    plt.figure(figsize=(10, 6))
    sns.histplot(df['Target'], kde=True, bins=30)
    plt.title('Distribution of Median House Value')
    plt.xlabel('Median House Value ($100k)')
    plt.savefig('plots/target_distribution.png')
    print("Saved plots/target_distribution.png")
    plt.close()
    
    # 2. Correlation Matrix
    plt.figure(figsize=(12, 10))
    corr = df.corr()
    sns.heatmap(corr, annot=True, cmap='coolwarm', fmt=".2f")
    plt.title('Correlation Matrix')
    plt.savefig('plots/correlation_matrix.png')
    print("Saved plots/correlation_matrix.png")
    plt.close()
    
    # 3. Scatter Plot: MedInc vs Target
    plt.figure(figsize=(10, 6))
    sns.scatterplot(x='MedInc', y='Target', data=df, alpha=0.5)
    plt.title('Median Income vs. Median House Value')
    plt.xlabel('Median Income')
    plt.ylabel('Median House Value')
    plt.savefig('plots/income_vs_value.png')
    print("Saved plots/income_vs_value.png")
    plt.close()
    
    # 4. Pairplot (subset of columns to avoid clutter)
    cols = ['MedInc', 'AveRooms', 'AveOccup', 'Target']
    sns.pairplot(df[cols], diag_kind='kde', plot_kws={'alpha': 0.5})
    plt.savefig('plots/pairplot.png')
    print("Saved plots/pairplot.png")
    plt.close()

if __name__ == "__main__":
    df = load_data()
    perform_eda(df)
    print("\nEDA Completed Successfully.")
