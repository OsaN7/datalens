import pandas as pd
import pytest

from datalens.coltypes import detect_type


def s(values):
    return pd.Series(values)


@pytest.mark.parametrize("values", [[1, 2, 3], [1.5, None, 3.0], [0, 1, 0, 1]])
def test_numbers_are_numeric(values):
    assert detect_type(s(values)) == "numeric"


@pytest.mark.parametrize("values", [
    [True, False, True],
    ["yes", "No", "YES"],
    ["true", "false", "true"],
])
def test_booleans(values):
    assert detect_type(s(values)) == "boolean"


def test_iso_date_strings_are_datetime():
    assert detect_type(s(["2026-01-05", "2026-02-10", "2026-03-15"])) == "datetime"


def test_date_and_time_strings_are_datetime():
    assert detect_type(s(["2026-01-05 10:30:00", "2026-01-06 08:00:00"])) == "datetime"


def test_datetime_dtype_is_datetime():
    assert detect_type(pd.Series(pd.to_datetime(["2026-01-05", "2026-02-10"]))) == "datetime"


def test_text_that_only_looks_like_a_date_is_not_datetime():
    assert detect_type(s(["2026-13", "hello", "x"])) == "text"


@pytest.mark.parametrize("values", [[None, None], [float("nan")] * 3])
def test_all_missing_is_empty(values):
    assert detect_type(s(values)) == "empty"


def test_repeated_labels_are_categorical():
    assert detect_type(s(["red", "blue", "red", "blue", "red", "blue"] * 3)) == "categorical"


def test_mostly_unique_strings_are_text():
    assert detect_type(s(["Asha", "Bikash", "Chandra", "Dev"])) == "text"


def test_many_different_values_are_text():
    assert detect_type(s([f"value{i}" for i in range(30)] * 2)) == "text"


def test_missing_values_are_ignored():
    assert detect_type(s(["a", "b", "a", "b", None] * 4)) == "categorical"
