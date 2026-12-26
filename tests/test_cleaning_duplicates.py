import pandas as pd

from datalens.cleaning import drop_duplicate_rows


def test_removes_repeated_rows_and_keeps_the_first():
    df = pd.DataFrame({"a": [1, 2, 1, 3], "b": ["x", "y", "x", "z"]})
    cleaned, changes = drop_duplicate_rows(df)
    assert cleaned["a"].tolist() == [1, 2, 3]
    assert changes == [{
        "step": "drop_duplicates",
        "column": None,
        "detail": "removed 1 duplicate row(s)",
        "count": 1,
    }]


def test_index_is_renumbered():
    df = pd.DataFrame({"a": [1, 1, 2]})
    cleaned, _ = drop_duplicate_rows(df)
    assert cleaned.index.tolist() == [0, 1]


def test_no_duplicates_means_no_changes():
    cleaned, changes = drop_duplicate_rows(pd.DataFrame({"a": [1, 2, 3]}))
    assert len(cleaned) == 3
    assert changes == []


def test_the_original_is_not_modified():
    df = pd.DataFrame({"a": [1, 1, 2]})
    drop_duplicate_rows(df)
    assert len(df) == 3
