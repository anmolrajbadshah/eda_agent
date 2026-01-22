import os
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np


def generate_plots(df):
    """
    Generate EDA plots and save them to output/plots.
    """
    output_dir = "output/plots"
    os.makedirs(output_dir, exist_ok=True)

    numeric_cols = df.select_dtypes(include=np.number).columns

    plot_paths = []

    # 1. Histograms
    for col in numeric_cols:
        plt.figure()
        df[col].hist(bins=30)
        plt.title(f"Distribution of {col}")
        plt.xlabel(col)
        plt.ylabel("Frequency")

        path = f"{output_dir}/hist_{col}.png"
        plt.savefig(path)
        plt.close()

        plot_paths.append(path)

    # 2. Boxplots
    for col in numeric_cols:
        plt.figure()
        sns.boxplot(x=df[col])
        plt.title(f"Boxplot of {col}")

        path = f"{output_dir}/box_{col}.png"
        plt.savefig(path)
        plt.close()

        plot_paths.append(path)

    # 3. Correlation heatmap (only if >1 numeric column)
    if len(numeric_cols) > 1:
        plt.figure(figsize=(8, 6))
        corr = df[numeric_cols].corr()
        sns.heatmap(corr, annot=True, cmap="coolwarm", fmt=".2f")
        plt.title("Correlation Heatmap")

        path = f"{output_dir}/correlation_heatmap.png"
        plt.savefig(path)
        plt.close()

        plot_paths.append(path)

    return plot_paths
