from pathlib import Path

import pandas as pd
import pytest

from datalens.correlations import correlation_matrix, top_correlations
from datalens.loader import load_csv

DATA = Path(__file__).parent / "data"


@pytest.fixture
def sample():
    return pd.DataFrame({
        "a": [1, 2, 3, 4, 5],
        "b": [2, 4, 6, 8, 10],   # always 2 x a: r = +1
        "c": [5, 4, 3, 2, 1],    # runs opposite to a: r = -1
        "d": [2, 1, 2, 1, 2],    # unrelated to a, b and c: r = 0
        "label": ["x", "y", "z", "w", "v"],
    })


def test_matrix_covers_numeric_columns_only(sample):
    assert list(correlation_matrix(sample).columns) == ["a", "b", "c", "d"]


def test_matrix_diagonal_is_one(sample):
    matrix = correlation_matrix(sample)
    for name in matrix.columns:
        assert matrix.loc[name, name] == pytest.approx(1.0)


def test_matrix_is_symmetric(sample):
    matrix = correlation_matrix(sample)
    assert matrix.loc["a", "c"] == pytest.approx(matrix.loc["c", "a"])


def test_perfect_positive_and_negative(sample):
    matrix = correlation_matrix(sample)
    assert matrix.loc["a", "b"] == pytest.approx(1.0)
    assert matrix.loc["a", "c"] == pytest.approx(-1.0)


def test_unrelated_columns_have_zero_correlation(sample):
    assert correlation_matrix(sample).loc["a", "d"] == pytest.approx(0.0, abs=1e-9)


def test_needs_two_numeric_columns():
    df = pd.DataFrame({"a": [1, 2, 3], "label": ["x", "y", "z"]})
    assert correlation_matrix(df).empty


def test_top_correlations_lists_each_pair_once(sample):
    assert top_correlations(sample, threshold=0.9) == [
        ("a", "b", 1.0),
        ("a", "c", -1.0),
        ("b", "c", -1.0),
    ]


def test_threshold_zero_lists_every_pair(sample):
    assert len(top_correlations(sample, threshold=0)) == 6


def test_constant_columns_are_skipped():
    df = pd.DataFrame({"a": [1, 2, 3], "k": [5, 5, 5]})
    assert top_correlations(df) == []


def test_threshold_must_be_between_zero_and_one(sample):
    with pytest.raises(ValueError, match="threshold"):
        top_correlations(sample, threshold=1.5)


def test_people_age_and_salary():
    df = load_csv(DATA / "people.csv")
    assert top_correlations(df) == [("age", "salary", 1.0)]
