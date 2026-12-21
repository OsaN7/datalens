import pandas as pd
import pytest

from datalens.correlations import describe_strength, format_correlations


@pytest.mark.parametrize("r,expected", [
    (1.0, "strong positive"),
    (-0.85, "strong negative"),
    (0.6, "moderate positive"),
    (-0.5, "moderate negative"),
    (0.35, "weak positive"),
    (0.1, "negligible"),
    (-0.2, "negligible"),
])
def test_describe_strength(r, expected):
    assert describe_strength(r) == expected


@pytest.fixture
def sample():
    return pd.DataFrame({
        "a": [1, 2, 3, 4, 5],
        "b": [2, 4, 6, 8, 10],
        "c": [5, 4, 3, 2, 1],
    })


def test_report_names_the_threshold(sample):
    assert format_correlations(sample, 0.9).splitlines()[0] == "Pairs with |r| >= 0.9"


def test_report_lists_pairs_with_strength(sample):
    lines = format_correlations(sample, 0.9).splitlines()
    assert "  a ~ b  +1.000  strong positive" in lines
    assert "  a ~ c  -1.000  strong negative" in lines


def test_report_says_when_nothing_is_correlated():
    df = pd.DataFrame({"a": [1, 2, 3, 4], "d": [2, 1, 2, 1]})
    assert "  none" in format_correlations(df)


def test_report_needs_two_numeric_columns():
    df = pd.DataFrame({"a": [1, 2, 3], "label": ["x", "y", "z"]})
    assert "need at least two numeric columns" in format_correlations(df)
