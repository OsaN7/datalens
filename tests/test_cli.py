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


def test_correlations_command(capsys):
    assert main(["correlations", str(DATA / "people.csv")]) == 0
    assert "age ~ salary" in capsys.readouterr().out


def test_correlations_rejects_a_bad_threshold(capsys):
    assert main(["correlations", str(DATA / "people.csv"), "--threshold", "2"]) == 1
    assert "threshold" in capsys.readouterr().err


def test_report_prints_to_the_screen(capsys):
    assert main(["report", str(DATA / "people.csv")]) == 0
    out = capsys.readouterr().out
    assert "DataLens report: people.csv" in out
    assert "## Correlations" in out


def test_report_can_be_written_to_a_file(tmp_path, capsys):
    out_file = tmp_path / "report.txt"
    assert main(["report", str(DATA / "people.csv"), "--output", str(out_file)]) == 0
    assert "Report written to" in capsys.readouterr().out
    assert "## Summary" in out_file.read_text()


def test_report_to_a_missing_folder_is_an_error(tmp_path, capsys):
    out_file = tmp_path / "nope" / "report.txt"
    assert main(["report", str(DATA / "people.csv"), "--output", str(out_file)]) == 1
    assert "error:" in capsys.readouterr().err
