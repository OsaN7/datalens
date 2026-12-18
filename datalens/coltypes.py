"""Work out what kind of data each column holds."""

import re

import pandas as pd
from pandas.api import types as pdt

_BOOL_WORDS = {"true", "false", "yes", "no", "y", "n"}
_DATE_PATTERN = re.compile(r"^\d{4}-\d{1,2}-\d{1,2}([ T]\d{1,2}:\d{2}(:\d{2})?)?$")

MAX_CATEGORIES = 20
MAX_UNIQUE_RATIO = 0.6


def detect_type(series):
    """Return 'numeric', 'boolean', 'datetime', 'categorical', 'text' or 'empty'."""
    values = series.dropna()
    if values.empty:
        return "empty"

    # Order matters: pandas treats bool as numeric, so check bool first.
    if pdt.is_bool_dtype(series):
        return "boolean"
    if pdt.is_numeric_dtype(series):
        return "numeric"
    if pdt.is_datetime64_any_dtype(series):
        return "datetime"

    text = values.astype(str).str.strip()
    if text.str.lower().isin(_BOOL_WORDS).all():
        return "boolean"
    if text.map(lambda v: bool(_DATE_PATTERN.match(v))).all():
        return "datetime"

    unique = text.nunique()
    if unique <= MAX_CATEGORIES and unique / len(text) <= MAX_UNIQUE_RATIO:
        return "categorical"
    return "text"


def detect_types(df):
    """Return a {column name: type} dictionary for a DataFrame."""
    return {str(name): detect_type(df[name]) for name in df.columns}
