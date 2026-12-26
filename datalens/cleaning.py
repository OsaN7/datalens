"""Cleaning steps.

Every step takes a DataFrame and returns (new DataFrame, list of changes).
The input is never modified, so the original data is always safe.
"""

import re

from pandas.api import types as pdt


def _change(step, detail, count, column=None):
    return {"step": step, "column": column, "detail": detail, "count": count}


def drop_duplicate_rows(df):
    """Remove rows that repeat an earlier row (the first copy is kept)."""
    repeated = df.duplicated()
    count = int(repeated.sum())
    cleaned = df[~repeated].reset_index(drop=True)
    changes = []
    if count:
        changes.append(
            _change("drop_duplicates", f"removed {count} duplicate row(s)", count)
        )
    return cleaned, changes


def _strip(value):
    return value.strip() if isinstance(value, str) else value


def trim_whitespace(df):
    """Remove leading and trailing spaces from text values."""
    cleaned = df.copy()
    changes = []
    for name in cleaned.columns:
        column = cleaned[name]
        if (pdt.is_numeric_dtype(column) or pdt.is_bool_dtype(column)
                or pdt.is_datetime64_any_dtype(column)):
            continue
        stripped = column.map(_strip)
        count = sum(
            1 for before, after in zip(column, stripped)
            if isinstance(before, str) and before != after
        )
        if count:
            cleaned[name] = stripped
            changes.append(_change(
                "trim_whitespace", f"trimmed {count} value(s) in '{name}'",
                count, column=str(name),
            ))
    return cleaned, changes
