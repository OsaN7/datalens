"""Data quality checks: missing values, duplicates and outliers."""

from pandas.api import types as pdt

from .coltypes import detect_type


def missing_report(df):
    """Return {column: {'missing': n, 'missing_pct': p}} for columns with gaps.

    The column with the most missing values comes first.
    """
    total = len(df)
    counts = df.isna().sum()
    rows = {
        str(name): {"missing": int(n), "missing_pct": round(100 * n / total, 1)}
        for name, n in counts.items()
        if n > 0
    }
    return dict(sorted(rows.items(), key=lambda item: -item[1]["missing"]))


def duplicate_rows(df):
    """Return the rows that repeat an earlier row (the first copy is kept)."""
    return df[df.duplicated()]


def outlier_bounds(series, k=1.5):
    """Return (low, high) using the IQR rule, or None with fewer than 4 values."""
    values = series.dropna()
    if len(values) < 4:
        return None
    q1, q3 = values.quantile(0.25), values.quantile(0.75)
    iqr = q3 - q1
    return float(q1 - k * iqr), float(q3 + k * iqr)


def find_outliers(series, k=1.5):
    """Return the values of a numeric column that fall outside the IQR bounds."""
    if not pdt.is_numeric_dtype(series) or pdt.is_bool_dtype(series):
        raise ValueError("outlier detection needs a numeric column")
    bounds = outlier_bounds(series, k)
    if bounds is None:
        return series.iloc[0:0]
    low, high = bounds
    return series[(series < low) | (series > high)]
