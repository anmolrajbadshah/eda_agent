import numpy as np
import pandas as pd


def advanced_eda(df: pd.DataFrame) -> dict:
    """
    Perform advanced exploratory data analysis on numeric columns.

    Includes:
    - Skewness
    - Kurtosis
    - Outlier counts (Z-score method)
    - Variance
    """

    numeric_df = df.select_dtypes(include=np.number)

    if numeric_df.empty:
        return {
            "message": "No numeric columns available for advanced EDA."
        }

    results = {
        "skewness": {},
        "kurtosis": {},
        "variance": {},
        "outliers": {}
    }

    for col in numeric_df.columns:
        series = numeric_df[col].dropna()

        if series.empty:
            continue

        mean = series.mean()
        std = series.std()

        # Z-score based outlier detection
        if std == 0 or np.isnan(std):
            outlier_count = 0
        else:
            z_scores = (series - mean).abs() / std
            outlier_count = int((z_scores > 3).sum())

        results["skewness"][col] = float(series.skew())
        results["kurtosis"][col] = float(series.kurtosis())
        results["variance"][col] = float(series.var())
        results["outliers"][col] = outlier_count

    return results
