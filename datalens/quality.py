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
