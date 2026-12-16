from pathlib import Path

import pandas as pd
import pytest

from datalens.loader import load_csv

DATA = Path(__file__).parent / "data"


def test_load_csv_returns_a_dataframe():
    df = load_csv(DATA / "people.csv")
    assert isinstance(df, pd.DataFrame)


def test_load_csv_reads_all_rows_and_columns():
    df = load_csv(DATA / "people.csv")
    assert df.shape == (5, 4)
    assert list(df.columns) == ["name", "age", "city", "salary"]


def test_missing_values_become_nan():
    df = load_csv(DATA / "people.csv")
    assert df["age"].isna().sum() == 1
    assert df["salary"].isna().sum() == 1


def test_missing_file_raises_a_clear_error(tmp_path):
    with pytest.raises(FileNotFoundError, match="nope.csv"):
        load_csv(tmp_path / "nope.csv")


def test_empty_file_raises_a_value_error(tmp_path):
    empty = tmp_path / "empty.csv"
    empty.write_text("")
    with pytest.raises(ValueError, match="empty"):
        load_csv(empty)
