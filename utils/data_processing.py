import pandas as pd
import numpy as np
from sklearn.preprocessing import MinMaxScaler, StandardScaler, RobustScaler

def handle_missing_values(df, col, method, fill_value=None):
    """Handles missing values for a given column."""
    df_clean = df.copy()
    if method == "Mean":
        df_clean[col].fillna(df_clean[col].mean(), inplace=True)
    elif method == "Median":
        df_clean[col].fillna(df_clean[col].median(), inplace=True)
    elif method == "Mode":
        if not df_clean[col].mode().empty:
            df_clean[col].fillna(df_clean[col].mode()[0], inplace=True)
    elif method == "Forward Fill":
        df_clean[col].fillna(method='ffill', inplace=True)
    elif method == "Drop Rows":
        df_clean.dropna(subset=[col], inplace=True)
    return df_clean

def remove_duplicates(df):
    """Removes duplicate rows."""
    initial_rows = len(df)
    df_clean = df.drop_duplicates()
    removed = initial_rows - len(df_clean)
    return df_clean, removed

def convert_datatype(df, col, target_type):
    """Converts a column to a specific datatype."""
    df_clean = df.copy()
    try:
        if target_type == "category":
            df_clean[col] = df_clean[col].astype('category')
        elif target_type == "datetime":
            df_clean[col] = pd.to_datetime(df_clean[col], errors='coerce')
        elif target_type == "integer":
            df_clean[col] = pd.to_numeric(df_clean[col], errors='coerce').astype('Int64')
        elif target_type == "float":
            df_clean[col] = pd.to_numeric(df_clean[col], errors='coerce').astype(float)
        elif target_type == "string":
            df_clean[col] = df_clean[col].astype(str)
        return df_clean, True, ""
    except Exception as e:
        return df, False, str(e)

def handle_outliers(df, col, method):
    """Filters out outliers based on IQR or Z-score."""
    df_clean = df.copy()
    if not pd.api.types.is_numeric_dtype(df_clean[col]):
        return df_clean, 0

    initial_rows = len(df_clean)
    if method == "IQR":
        Q1 = df_clean[col].quantile(0.25)
        Q3 = df_clean[col].quantile(0.75)
        IQR = Q3 - Q1
        lower_bound = Q1 - 1.5 * IQR
        upper_bound = Q3 + 1.5 * IQR
        df_clean = df_clean[(df_clean[col] >= lower_bound) & (df_clean[col] <= upper_bound)]
    elif method == "Z-score":
        mean = df_clean[col].mean()
        std = df_clean[col].std()
        if std > 0:
            z_scores = (df_clean[col] - mean) / std
            df_clean = df_clean[np.abs(z_scores) <= 3]
    
    removed = initial_rows - len(df_clean)
    return df_clean, removed

def normalize_data(df, col, method):
    """Applies normalization to a column."""
    df_clean = df.copy()
    if not pd.api.types.is_numeric_dtype(df_clean[col]):
        return df_clean

    data = df_clean[[col]].values
    if method == "Min-Max":
        scaler = MinMaxScaler()
    elif method == "Standard":
        scaler = StandardScaler()
    elif method == "Robust":
        scaler = RobustScaler()
    else:
        return df_clean

    df_clean[col] = scaler.fit_transform(data)
    return df_clean
