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


def clean_column_name(name):
    """Lower-case a name and replace runs of other characters with '_'."""
    return re.sub(r"[^0-9a-zA-Z]+", "_", str(name).strip().lower()).strip("_")


def standardize_column_names(df):
    """Give every column a tidy, unique, lower_case_name."""
    used, new_names, changes = set(), [], []
    for position, old in enumerate(df.columns, start=1):
        base = clean_column_name(old) or f"column_{position}"
        candidate, number = base, 1
        while candidate in used:
            number += 1
            candidate = f"{base}_{number}"
        used.add(candidate)
        new_names.append(candidate)
        if candidate != old:
            changes.append(_change(
                "rename_columns", f"renamed '{old}' to '{candidate}'", 1,
                column=str(old),
            ))
    cleaned = df.copy()
    cleaned.columns = new_names
    return cleaned, changes


# The order matters: names first, then trimming, and duplicates last so that
# rows which only differed by stray spaces are recognised as duplicates.
STEPS = {
    "names": standardize_column_names,
    "trim": trim_whitespace,
    "duplicates": drop_duplicate_rows,
}


def clean(df, steps=None):
    """Run cleaning steps (all by default). Returns (new DataFrame, changes)."""
    chosen = list(STEPS) if steps is None else list(steps)
    unknown = [step for step in chosen if step not in STEPS]
    if unknown:
        raise ValueError(
            f"unknown cleaning step(s): {', '.join(unknown)} "
            f"(available: {', '.join(STEPS)})"
        )
    changes = []
    for key, step in STEPS.items():
        if key in chosen:
            df, step_changes = step(df)
            changes.extend(step_changes)
    return df, changes


def format_changes(changes):
    """Describe a list of changes as readable text."""
    if not changes:
        return "No changes needed."
    lines = [f"Changes ({len(changes)}):"]
    lines += [f"  - {change['detail']}" for change in changes]
    return "\n".join(lines)
