from pathlib import Path

import pytest

from datalens.cleaning import clean, format_changes
from datalens.loader import load_csv

DATA = Path(__file__).parent / "data"


@pytest.fixture
def messy():
    return load_csv(DATA / "messy.csv")


def test_full_clean(messy):
    cleaned, _ = clean(messy)
    assert list(cleaned.columns) == ["full_name", "age", "city", "monthly_salary"]
    assert cleaned["full_name"].tolist() == ["Asha", "Bikash", "Chandra"]
    assert cleaned["city"].tolist() == ["Pokhara", "Kathmandu", "Lalitpur"]


def test_changes_are_logged_in_order(messy):
    _, changes = clean(messy)
    assert [c["step"] for c in changes] == (
        ["rename_columns"] * 4 + ["trim_whitespace"] * 2 + ["drop_duplicates"]
    )


def test_only_the_chosen_steps_run(messy):
    cleaned, _ = clean(messy, ["trim"])
    assert list(cleaned.columns)[0] == " Full Name "
    assert cleaned.iloc[0, 0] == "Asha"
    assert len(cleaned) == 5   # duplicates were not asked for


def test_steps_always_run_in_a_safe_order(messy):
    cleaned, _ = clean(messy, ["duplicates", "trim"])
    assert len(cleaned) == 3   # trim still ran first, so the duplicates matched


def test_unknown_steps_are_rejected(messy):
    with pytest.raises(ValueError, match="unknown cleaning step"):
        clean(messy, ["trim", "polish"])


def test_the_original_table_is_not_modified(messy):
    clean(messy)
    assert len(messy) == 5
    assert list(messy.columns)[0] == " Full Name "


def test_changes_can_be_formatted(messy):
    _, changes = clean(messy)
    lines = format_changes(changes).splitlines()
    assert lines[0] == "Changes (7):"
    assert "  - removed 2 duplicate row(s)" in lines
    assert "  - trimmed 2 value(s) in 'city'" in lines


def test_a_clean_table_reports_no_changes():
    assert format_changes([]) == "No changes needed."
