import json
from pathlib import Path

import pandas as pd

from datalens.loader import load_csv
from datalens.quality import quality_data

DATA = Path(__file__).parent / "data"

SAMPLE = pd.DataFrame({"x": [10, 12, 12, 13, 12, 11, 14, 13, 15, 102, 12, 14]})


def test_quality_data_for_people():
    data = quality_data(load_csv(DATA / "people.csv"))
    assert data["missing"] == {
        "age": {"missing": 1, "missing_pct": 20.0},
        "salary": {"missing": 1, "missing_pct": 20.0},
    }
    assert data["duplicate_rows"] == {"count": 1, "indexes": [4]}
    assert data["outliers"] == {"age": [], "salary": []}


def test_outliers_are_listed_per_numeric_column():
    assert quality_data(SAMPLE)["outliers"] == {"x": [102]}


def test_text_columns_have_no_outlier_entry():
    df = pd.DataFrame({"city": ["a", "b", "a", "b", "a", "b"]})
    assert quality_data(df)["outliers"] == {}


def test_result_can_be_converted_to_json():
    json.dumps(quality_data(load_csv(DATA / "people.csv")))
