from pathlib import Path

import pandas as pd

from datalens.loader import load_csv
from datalens.quality import duplicate_rows

DATA = Path(__file__).parent / "data"


def test_duplicate_rows_in_people():
    dups = duplicate_rows(load_csv(DATA / "people.csv"))
    assert list(dups.index) == [4]
    assert dups.iloc[0]["name"] == "Asha"


def test_no_duplicates():
    assert duplicate_rows(pd.DataFrame({"a": [1, 2, 3]})).empty
