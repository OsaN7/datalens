from pathlib import Path

import pandas as pd
import pytest

from datalens.loader import load_csv
from datalens.summary import summarize, summarize_column

DATA = Path(__file__).parent / "data"


@pytest.fixture
def people():
    return load_csv(DATA / "people.csv")


def test_numeric_column(people):
    info = summarize_column(people["age"])
    assert info["type"] == "numeric"
    assert info["count"] == 4
    assert info["missing"] == 1
    assert info["missing_pct"] == 20.0
    assert info["unique"] == 3
    assert info["min"] == 25
    assert info["max"] == 41
    assert info["mean"] == 30.25
    assert info["median"] == 27.5
    assert info["std"] == pytest.approx(7.54, abs=0.01)


def test_text_column(people):
    info = summarize_column(people["name"])
    assert info["type"] == "text"
    assert info["missing"] == 0
    assert info["top"] == "Asha"
    assert info["top_count"] == 2


def test_single_value_has_no_std():
    assert summarize_column(pd.Series([5.0]))["std"] is None


def test_empty_column():
    info = summarize_column(pd.Series([None, None]))
    assert info["type"] == "empty"
    assert info["count"] == 0
    assert info["missing"] == 2
    assert info["missing_pct"] == 100.0


def test_dataset_summary(people):
    summary = summarize(people)
    assert summary["rows"] == 5
    assert summary["columns"] == 4
    assert summary["duplicate_rows"] == 1
    assert list(summary["column_info"]) == ["name", "age", "city", "salary"]
