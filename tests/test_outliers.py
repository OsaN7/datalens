from pathlib import Path

import pandas as pd
import pytest

from datalens.loader import load_csv
from datalens.quality import find_outliers, outlier_bounds

DATA = Path(__file__).parent / "data"

# sorted: 10 11 12 12 12 12 13 13 14 14 15 102 -> Q1 = 12, Q3 = 14, IQR = 2
SAMPLE = pd.Series([10, 12, 12, 13, 12, 11, 14, 13, 15, 102, 12, 14])


def test_bounds_use_the_iqr_rule():
    assert outlier_bounds(SAMPLE) == (9.0, 17.0)


def test_a_larger_multiplier_widens_the_bounds():
    assert outlier_bounds(SAMPLE, k=3) == (6.0, 20.0)


def test_too_few_values_have_no_bounds():
    assert outlier_bounds(pd.Series([1, 2, 3])) is None


def test_missing_values_are_ignored_in_the_bounds():
    padded = pd.concat([SAMPLE, pd.Series([None, None])], ignore_index=True)
    assert outlier_bounds(padded) == (9.0, 17.0)


def test_find_outliers_returns_the_extreme_values():
    found = find_outliers(SAMPLE)
    assert found.tolist() == [102]
    assert found.index.tolist() == [9]


def test_a_smaller_multiplier_finds_more():
    assert find_outliers(SAMPLE, k=0.5).tolist() == [10, 102]


def test_constant_column_has_no_outliers():
    assert find_outliers(pd.Series([5, 5, 5, 5, 5])).empty


def test_too_few_values_have_no_outliers():
    assert find_outliers(pd.Series([1, 2, 300])).empty


def test_people_columns_have_no_outliers():
    df = load_csv(DATA / "people.csv")
    assert find_outliers(df["age"]).empty
    assert find_outliers(df["salary"]).empty


def test_text_columns_are_rejected():
    with pytest.raises(ValueError, match="numeric"):
        find_outliers(pd.Series(["a", "b", "c", "d"]))
