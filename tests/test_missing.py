from pathlib import Path

import pandas as pd

from datalens.loader import load_csv
from datalens.quality import missing_report

DATA = Path(__file__).parent / "data"


def test_missing_report_for_people():
    df = load_csv(DATA / "people.csv")
    assert missing_report(df) == {
        "age": {"missing": 1, "missing_pct": 20.0},
        "salary": {"missing": 1, "missing_pct": 20.0},
    }


def test_columns_without_missing_values_are_left_out():
    df = pd.DataFrame({"a": [1, 2], "b": [None, 3]})
    assert list(missing_report(df)) == ["b"]


def test_most_missing_comes_first():
    df = pd.DataFrame({"a": [None, 1, 2], "b": [None, None, 3]})
    assert list(missing_report(df)) == ["b", "a"]


def test_complete_table_has_an_empty_report():
    assert missing_report(pd.DataFrame({"a": [1, 2]})) == {}


def test_table_with_no_rows_has_an_empty_report():
    assert missing_report(pd.DataFrame({"a": []})) == {}
