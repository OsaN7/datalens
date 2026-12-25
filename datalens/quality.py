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


def format_profile(df):
    """Build a readable data quality report for a DataFrame."""
    lines = ["Missing values"]
    missing = missing_report(df)
    if missing:
        width = max(len(name) for name in missing)
        for name, info in missing.items():
            lines.append(
                f"  {name:<{width}}  {info['missing']} ({info['missing_pct']}%)"
            )
    else:
        lines.append("  none")

    dups = duplicate_rows(df)
    duplicate_line = f"Duplicate rows: {len(dups)}"
    if len(dups):
        duplicate_line += f" (row indexes: {', '.join(str(i) for i in dups.index)})"
    lines += ["", duplicate_line, "", "Outliers (IQR rule)"]

    numeric = [(str(c), df[c]) for c in df.columns if detect_type(df[c]) == "numeric"]
    if not numeric:
        lines.append("  no numeric columns")
    else:
        width = max(len(name) for name, _ in numeric)
        for name, column in numeric:
            found = find_outliers(column)
            if found.empty:
                detail = "none"
            else:
                values = ", ".join(str(v) for v in found.tolist())
                detail = f"{len(found)} value(s): {values}"
            lines.append(f"  {name:<{width}}  {detail}")
    return "\n".join(lines)


def quality_data(df):
    """Return missing values, duplicates and outliers as plain Python data."""
    dups = duplicate_rows(df)
    outliers = {}
    for name in df.columns:
        if detect_type(df[name]) == "numeric":
            outliers[str(name)] = find_outliers(df[name]).tolist()
    return {
        "missing": missing_report(df),
        "duplicate_rows": {
            "count": len(dups),
            "indexes": [int(i) for i in dups.index],
        },
        "outliers": outliers,
    }


def quality_data(df):
    """Return missing values, duplicates and outliers as plain Python data."""
    dups = duplicate_rows(df)
    outliers = {}
    for name in df.columns:
        if detect_type(df[name]) == "numeric":
            outliers[str(name)] = find_outliers(df[name]).tolist()
    return {
        "missing": missing_report(df),
        "duplicate_rows": {
            "count": len(dups),
            "indexes": [int(i) for i in dups.index],
        },
        "outliers": outliers,
    }


def quality_data(df):
    """Return missing values, duplicates and outliers as plain Python data."""
    dups = duplicate_rows(df)
    outliers = {}
    for name in df.columns:
        if detect_type(df[name]) == "numeric":
            outliers[str(name)] = find_outliers(df[name]).tolist()
    return {
        "missing": missing_report(df),
        "duplicate_rows": {
            "count": len(dups),
            "indexes": [int(i) for i in dups.index],
        },
        "outliers": outliers,
    }
