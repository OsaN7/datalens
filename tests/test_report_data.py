import json

import pandas as pd

from datalens.report import build_data, build_json


def sample():
    return pd.DataFrame({
        "a": [1, 2, 3, 4, 5],
        "b": [2, 4, 6, 8, 10],
        "city": ["x", "y", "x", "y", "x"],
    })


def test_data_has_every_section():
    data = build_data(sample(), "demo.csv")
    assert set(data) == {"name", "summary", "quality", "correlations"}
    assert data["name"] == "demo.csv"


def test_summary_is_included():
    assert build_data(sample())["summary"]["rows"] == 5


def test_correlations_are_dictionaries_with_a_label():
    assert build_data(sample())["correlations"] == [
        {"a": "a", "b": "b", "r": 1.0, "strength": "strong positive"}
    ]


def test_json_round_trips():
    df = sample()
    assert json.loads(build_json(df, "demo.csv")) == build_data(df, "demo.csv")


def test_json_never_contains_nan():
    df = pd.DataFrame({"a": [1, None, 3, 4], "b": [1, 2, 3, None]})
    assert "NaN" not in build_json(df)


def test_json_ends_with_a_newline():
    assert build_json(sample()).endswith("\n")
