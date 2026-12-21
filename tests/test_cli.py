from pathlib import Path

from datalens.cli import main

DATA = Path(__file__).parent / "data"


def test_summary_prints_a_report(capsys):
    assert main(["summary", str(DATA / "people.csv")]) == 0
    out = capsys.readouterr().out
    assert "Rows: 5" in out
    assert "Duplicate rows: 1" in out
    assert "salary" in out


def test_missing_file_returns_an_error(capsys):
    assert main(["summary", "nope.csv"]) == 1
    assert "error:" in capsys.readouterr().err


def test_empty_file_returns_an_error(tmp_path, capsys):
    empty = tmp_path / "empty.csv"
    empty.write_text("")
    assert main(["summary", str(empty)]) == 1
    assert "empty" in capsys.readouterr().err


def test_profile_prints_a_quality_report(capsys):
    assert main(["profile", str(DATA / "people.csv")]) == 0
    out = capsys.readouterr().out
    assert "Missing values" in out
    assert "Duplicate rows: 1" in out


def test_profile_reports_errors(capsys):
    assert main(["profile", "nope.csv"]) == 1
    assert "error:" in capsys.readouterr().err
