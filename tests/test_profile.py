from pathlib import Path

import pandas as pd

from datalens.loader import load_csv
from datalens.quality import format_profile

DATA = Path(__file__).parent / "data"


def test_profile_sections_for_people():
    lines = format_profile(load_csv(DATA / "people.csv")).splitlines()
    assert lines[0] == "Missing values"
    assert any(l.strip().startswith("age") and "1 (20.0%)" in l for l in lines)
    assert "Duplicate rows: 1 (row indexes: 4)" in lines
    assert "Outliers (IQR rule)" in lines


def test_profile_lists_outliers():
    df = pd.DataFrame({"x": [10, 12, 12, 13, 12, 11, 14, 13, 15, 102, 12, 14]})
    assert "1 value(s): 102" in format_profile(df)


def test_profile_of_clean_data():
    text = format_profile(pd.DataFrame({"x": [1, 2, 3, 4, 5, 6]}))
    assert "  none" in text
    assert "Duplicate rows: 0" in text


def test_profile_without_numeric_columns():
    df = pd.DataFrame({"city": ["a", "b", "a", "b", "a", "b"]})
    assert "no numeric columns" in format_profile(df)
