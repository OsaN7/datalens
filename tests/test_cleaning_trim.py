import pandas as pd

from datalens.cleaning import trim_whitespace


def test_trims_text_and_reports_how_many():
    df = pd.DataFrame({"name": [" Asha", "Bikash ", "Dev"], "age": [1, 2, 3]})
    cleaned, changes = trim_whitespace(df)
    assert cleaned["name"].tolist() == ["Asha", "Bikash", "Dev"]
    assert changes == [{
        "step": "trim_whitespace",
        "column": "name",
        "detail": "trimmed 2 value(s) in 'name'",
        "count": 2,
    }]


def test_numbers_and_missing_values_are_left_alone():
    df = pd.DataFrame({"name": [" a", None, "b"], "n": [1.5, None, 3.0]})
    cleaned, _ = trim_whitespace(df)
    assert cleaned["name"].iloc[0] == "a"
    assert cleaned["name"].isna().iloc[1]
    assert cleaned["n"].equals(df["n"])


def test_mixed_columns_keep_their_non_text_values():
    df = pd.DataFrame({"x": ["a ", 1, None]})
    cleaned, _ = trim_whitespace(df)
    assert cleaned["x"].iloc[0] == "a"
    assert cleaned["x"].iloc[1] == 1


def test_clean_text_means_no_changes():
    cleaned, changes = trim_whitespace(pd.DataFrame({"name": ["a", "b"]}))
    assert cleaned["name"].tolist() == ["a", "b"]
    assert changes == []


def test_the_original_is_not_modified():
    df = pd.DataFrame({"name": [" a "]})
    trim_whitespace(df)
    assert df["name"].tolist() == [" a "]
