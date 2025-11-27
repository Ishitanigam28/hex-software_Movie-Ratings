# src/utils.py
import pandas as pd
import numpy as np

def load_csv(path, nrows=None):
    """Load CSV into DataFrame. nrows for quick testing with subset."""
    return pd.read_csv(path, parse_dates=["rating date"], nrows=nrows)

def save_csv(df, path):
    """Save DataFrame to CSV without index."""
    df.to_csv(path, index=False)
