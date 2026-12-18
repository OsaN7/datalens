"""Summary statistics for a DataFrame."""

import pandas as pd

from .coltypes import detect_type


def _round(value, digits=2):
    """Round a number, or return None when it is missing."""
    if pd.isna(value):
        return None
    return round(float(value), digits)


def summarize_column(series):
    """Return a dictionary of facts about one column."""
    kind = detect_type(series)
    total = len(series)
    missing = int(series.isna().sum())

    info = {
        "type": kind,
        "count": total - missing,
        "missing": missing,
        "missing_pct": round(100 * missing / total, 1) if total else 0.0,
        "unique": int(series.nunique()),
    }

    if kind == "numeric":
        info.update(
            min=_round(series.min()),
            max=_round(series.max()),
            mean=_round(series.mean()),
            median=_round(series.median()),
            std=_round(series.std()),
        )
    elif kind in ("categorical", "text", "boolean"):
        counts = series.value_counts()
        info["top"] = str(counts.index[0])
        info["top_count"] = int(counts.iloc[0])
    return info


def summarize(df):
    """Return table-level facts plus a summary of every column."""
    return {
        "rows": len(df),
        "columns": len(df.columns),
        "duplicate_rows": int(df.duplicated().sum()),
        "column_info": {str(name): summarize_column(df[name]) for name in df.columns},
    }
