"""Load CSV files into pandas DataFrames."""

import pandas as pd


def load_csv(path):
    """Read a CSV file and return a DataFrame."""
    return pd.read_csv(path)
