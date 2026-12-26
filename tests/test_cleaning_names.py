import pandas as pd
import pytest

from datalens.cleaning import clean_column_name, standardize_column_names


@pytest.mark.parametrize("raw,expected", [
    (" Full Name ", "full_name"),
    ("Monthly Salary ($)", "monthly_salary"),
    ("already_ok", "already_ok"),
    ("Zip-Code", "zip_code"),
    ("CamelCase", "camelcase"),
    ("$$$", ""),
])
def test_clean_column_name(raw, expected):
    assert clean_column_name(raw) == expected


def test_renames_columns_and_reports_each_one():
    df = pd.DataFrame({" Full Name ": [1], "Age": [2], "ok": [3]})
    cleaned, changes = standardize_column_names(df)
    assert list(cleaned.columns) == ["full_name", "age", "ok"]
    assert [c["detail"] for c in changes] == [
        "renamed ' Full Name ' to 'full_name'",
        "renamed 'Age' to 'age'",
    ]


def test_clashing_names_get_numbers():
    df = pd.DataFrame([[1, 2, 3]], columns=["A", "a", "a_2"])
    cleaned, _ = standardize_column_names(df)
    assert list(cleaned.columns) == ["a", "a_2", "a_2_2"]


def test_unusable_names_become_numbered_columns():
    df = pd.DataFrame([[1, 2]], columns=["!!!", "ok"])
    cleaned, _ = standardize_column_names(df)
    assert list(cleaned.columns) == ["column_1", "ok"]


def test_good_names_mean_no_changes():
    cleaned, changes = standardize_column_names(pd.DataFrame({"a": [1], "b_c": [2]}))
    assert list(cleaned.columns) == ["a", "b_c"]
    assert changes == []


def test_the_original_is_not_modified():
    df = pd.DataFrame({"Age": [1]})
    standardize_column_names(df)
    assert list(df.columns) == ["Age"]
