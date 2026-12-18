from pathlib import Path

from datalens.loader import load_csv
from datalens.summary import format_summary, summarize

DATA = Path(__file__).parent / "data"


def report():
    return format_summary(summarize(load_csv(DATA / "people.csv")))


def test_report_has_a_header_line():
    first = report().splitlines()[0]
    assert "Rows: 5" in first
    assert "Columns: 4" in first
    assert "Duplicate rows: 1" in first


def test_report_has_one_line_per_column():
    lines = report().splitlines()
    names = [line.split()[0] for line in lines[4:]]
    assert names == ["name", "age", "city", "salary"]


def test_numeric_details_are_shown():
    age_line = next(l for l in report().splitlines() if l.startswith("age"))
    assert "mean 30.25" in age_line
    assert "median 27.5" in age_line


def test_text_details_are_shown():
    name_line = next(l for l in report().splitlines() if l.startswith("name"))
    assert "top: Asha (2)" in name_line
