from pathlib import Path

from datalens.coltypes import detect_types
from datalens.loader import load_csv

DATA = Path(__file__).parent / "data"


def test_detect_types_on_people_csv():
    df = load_csv(DATA / "people.csv")
    assert detect_types(df) == {
        "name": "text",
        "age": "numeric",
        "city": "categorical",
        "salary": "numeric",
    }
