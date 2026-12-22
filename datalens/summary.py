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


def column_details(info):
    if info["type"] == "numeric":
        parts = [
            f"min {info['min']}",
            f"max {info['max']}",
            f"mean {info['mean']}",
            f"median {info['median']}",
        ]
        if info["std"] is not None:
            parts.append(f"std {info['std']}")
        return " | ".join(parts)
    if "top" in info:
        return f"top: {info['top']} ({info['top_count']})"
    return ""


def format_summary(summary):
    """Turn the output of summarize() into a readable text table."""
    lines = [
        f"Rows: {summary['rows']}   Columns: {summary['columns']}   "
        f"Duplicate rows: {summary['duplicate_rows']}",
        "",
    ]
    width = max([len(name) for name in summary["column_info"]] + [6])
    header = (f"{'column':<{width}}  {'type':<11} {'count':>5} "
              f"{'missing':>7} {'unique':>6}  details")
    lines.append(header)
    lines.append("-" * len(header))
    for name, info in summary["column_info"].items():
        lines.append(
            f"{name:<{width}}  {info['type']:<11} {info['count']:>5} "
            f"{info['missing']:>7} {info['unique']:>6}  {column_details(info)}".rstrip()
        )
    return "\n".join(lines)
