import json
from pathlib import Path

import pytest

from datalens.cli import main

DATA = Path(__file__).parent / "data"


def test_report_as_json(capsys):
    assert main(["report", str(DATA / "people.csv"), "--format", "json"]) == 0
    data = json.loads(capsys.readouterr().out)
    assert data["name"] == "people.csv"
    assert data["summary"]["rows"] == 5
    assert data["quality"]["duplicate_rows"]["count"] == 1


def test_report_as_html_file(tmp_path, capsys):
    out_file = tmp_path / "report.html"
    argv = ["report", str(DATA / "people.csv"), "--format", "html", "--output", str(out_file)]
    assert main(argv) == 0
    assert "Report written to" in capsys.readouterr().out
    assert out_file.read_text().startswith("<!DOCTYPE html>")


def test_text_is_still_the_default(capsys):
    assert main(["report", str(DATA / "people.csv")]) == 0
    assert "## Summary" in capsys.readouterr().out


def test_unknown_format_is_rejected():
    with pytest.raises(SystemExit):
        main(["report", str(DATA / "people.csv"), "--format", "pdf"])
