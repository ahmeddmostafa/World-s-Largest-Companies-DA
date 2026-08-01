import re
from pathlib import Path
import pandas as pd

def clean_column_names(df_clean):
    df_clean.columns = df_clean.columns.str.strip().str.lower()
    df_clean.columns = df_clean.columns.str.replace(r'[^a-z0-9]', '_', regex=True)
    df_clean.columns = df_clean.columns.str.replace(r'_+', '_', regex=True).str.strip('_')
    return df_clean

def clean_text(value):
    if pd.isna(value):
        return value
    value_str = str(value)
    value_str = re.sub(r'\[.*?\\]', '', value_str)
    value_str = re.sub(r'\s+', ' ', value_str)
    return value_str.strip()
    text_columns = ['company', 'country', 'industry']
    for col in text_columns:
        if col in df_clean.columns:
            df_clean[col] = df_clean[col].apply(clean_text)


def clean_numeric(value):
    if pd.isna(value):
        return value
    val_str = str(value)
    val_str = re.sub(r'\[.*?\\]', '', val_str)
    val_str = re.sub(r'[$,%\s]', '', val_str)
    return val_str
    numeric_columns = ['revenue', 'employees','profit']
    for col in numeric_columns:
        if col in df_clean.columns:
            df_clean[col] = df_clean[col].apply(clean_numeric)
            original_na_count = df_clean[col].isna().sum()
        df_clean[col] = pd.to_numeric(df_clean[col], errors='coerce')
        new_na_count = df_clean[col].isna().sum()


def handle_missing_values(df_clean):
    if 'industry' in df_clean.columns:
        df_clean['industry'] = df_clean['industry'].fillna('Unknown')
    if 'profit' in df_clean.columns:
        df_clean['profit'] = df_clean['profit'].fillna(df_clean.groupby('industry')['profit'].transform('median'))
    if 'employees' in df_clean.columns:
        emp_median = df_clean['employees'].median()
        df_clean['employees'] = df_clean['employees'].fillna(emp_median)
        print(f"Filled missing 'employees' with median: {emp_median}")   
    if 'revenue' in df_clean.columns:
        initial_len = len(df_clean)
        df_clean = df_clean.dropna(subset=['revenue'])
        print(f"Dropped {initial_len - len(df_clean)} rows due to missing 'revenue'.")
    return df_clean
