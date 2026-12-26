from pathlib import Path

import pandas as pd
import pytest

from datalens.cli import main

DATA = Path(__file__).parent / "data"


def copy_messy(tmp_path):
    source = tmp_path / "in.csv"
    source.write_text((DATA / "messy.csv").read_text())
    return source


def test_clean_writes_a_cleaned_file_and_prints_the_log(tmp_path, capsys):
    out = tmp_path / "clean.csv"
    assert main(["clean", str(DATA / "messy.csv"), "-o", str(out)]) == 0
    printed = capsys.readouterr().out
    assert "Changes (7):" in printed
    assert f"Cleaned file written to {out}" in printed
    cleaned = pd.read_csv(out)
    assert list(cleaned.columns) == ["full_name", "age", "city", "monthly_salary"]
    assert len(cleaned) == 3


def test_the_input_file_is_never_modified(tmp_path):
    source = copy_messy(tmp_path)
    before = source.read_text()
    assert main(["clean", str(source), "-o", str(tmp_path / "out.csv")]) == 0
    assert source.read_text() == before


def test_cleaning_into_the_input_file_is_refused(tmp_path, capsys):
    source = copy_messy(tmp_path)
    before = source.read_text()
    assert main(["clean", str(source), "-o", str(source), "--force"]) == 1
    assert "different file from the input" in capsys.readouterr().err
    assert source.read_text() == before


def test_an_existing_output_needs_force(tmp_path, capsys):
    out = tmp_path / "out.csv"
    out.write_text("keep me")
    assert main(["clean", str(DATA / "messy.csv"), "-o", str(out)]) == 1
    assert "already exists" in capsys.readouterr().err
    assert out.read_text() == "keep me"


def test_force_overwrites_the_output(tmp_path):
    out = tmp_path / "out.csv"
    out.write_text("old")
    assert main(["clean", str(DATA / "messy.csv"), "-o", str(out), "--force"]) == 0
    assert "full_name" in out.read_text()


def test_steps_can_be_chosen(tmp_path):
    out = tmp_path / "out.csv"
    assert main(["clean", str(DATA / "messy.csv"), "-o", str(out),
                 "--steps", "trim,duplicates"]) == 0
    assert list(pd.read_csv(out).columns)[0] == " Full Name "


def test_unknown_steps_are_an_error(tmp_path, capsys):
    out = tmp_path / "out.csv"
    assert main(["clean", str(DATA / "messy.csv"), "-o", str(out),
                 "--steps", "polish"]) == 1
    assert "unknown cleaning step" in capsys.readouterr().err
    assert not out.exists()


def test_an_output_file_is_required():
    with pytest.raises(SystemExit):
        main(["clean", str(DATA / "messy.csv")])
