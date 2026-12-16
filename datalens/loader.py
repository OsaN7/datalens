"""Load CSV files into pandas DataFrames."""

import pandas as pd


def load_csv(path):
    """Read a CSV file and return a DataFrame.

    Raises FileNotFoundError if the file does not exist and ValueError
    if the file has no data.
    """
    try:
        return pd.read_csv(path)
    except pd.errors.EmptyDataError:
        raise ValueError(f"CSV file is empty: {path}") from None
