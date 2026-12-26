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
