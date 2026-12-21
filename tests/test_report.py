from pathlib import Path

from datalens.loader import load_csv
from datalens.report import build_report

DATA = Path(__file__).parent / "data"


def report():
    return build_report(load_csv(DATA / "people.csv"), name="people.csv")


def test_report_starts_with_a_title():
    assert report().splitlines()[0] == "DataLens report: people.csv"


def test_report_has_every_section():
    text = report()
    for heading in ("## Summary", "## Data quality", "## Correlations"):
        assert heading in text


def test_report_contains_content_from_each_section():
    text = report()
    assert "Rows: 5" in text
    assert "Missing values" in text
    assert "age ~ salary" in text


def test_report_ends_with_a_newline():
    assert report().endswith("\n")
