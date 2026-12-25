import pytest

from datalens.cli import main


@pytest.mark.parametrize("content", [
    "name,age\n",              # only a header, no rows
    "name,age\nAsha,25\n",     # a single row
    "a,b\n,\n,\n",             # every value missing
])
@pytest.mark.parametrize("fmt", ["text", "json", "html"])
def test_report_survives_degenerate_files(tmp_path, capsys, content, fmt):
    csv_file = tmp_path / "data.csv"
    csv_file.write_text(content)
    assert main(["report", str(csv_file), "--format", fmt]) == 0
    assert capsys.readouterr().out.strip()


def test_header_only_file_reports_zero_rows(tmp_path, capsys):
    csv_file = tmp_path / "data.csv"
    csv_file.write_text("name,age\n")
    assert main(["summary", str(csv_file)]) == 0
    assert "Rows: 0" in capsys.readouterr().out
