def profile_data(df):
    return {
        "rows": df.shape[0],
        "columns": list(df.columns),
        "missing_values": df.isnull().sum().to_dict(),
        "high_risk_columns": []
    }
