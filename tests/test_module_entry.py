import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).parent.parent


def test_python_dash_m_runs_the_cli():
    result = subprocess.run(
        [sys.executable, "-m", "datalens", "summary", "tests/data/people.csv"],
        cwd=ROOT, capture_output=True, text=True,
    )
    assert result.returncode == 0
    assert "Rows: 5" in result.stdout
