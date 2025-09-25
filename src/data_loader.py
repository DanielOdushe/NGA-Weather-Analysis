"""src/data_loader.py

Scaffolds for loading and preprocessing the Nigeria cities weather dataset.
Move relevant functions from your notebook here (date parsing, cleaning, resampling).
"""
import pandas as pd
from pathlib import Path

def load_csv(path: str, parse_dates=None) -> pd.DataFrame:
    """Load CSV into a DataFrame. Provide parse_dates if needed."""
    df = pd.read_csv(path, parse_dates=parse_dates)
    return df

def preview(df: pd.DataFrame, n=5):
    print(df.head(n))

def save_clean(df: pd.DataFrame, out_path: str):
    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(out_path, index=False)
