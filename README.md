# DataLens

Explore and profile CSV files from the command line: summary statistics,
data quality checks, correlations, and reports in text, JSON or HTML.

## Install

    git clone https://github.com/OsaN7/datalens.git
    cd datalens
    python3 -m venv .venv && source .venv/bin/activate
    pip install -e .

## Commands

| Command | What it does |
|---------|--------------|
| `datalens summary FILE` | Rows, columns, duplicates, and per-column type and statistics |
| `datalens profile FILE` | Missing values, duplicate rows and outliers (IQR rule) |
| `datalens correlations FILE --threshold 0.7` | Numeric column pairs that move together |
| `datalens report FILE --format html -o report.html` | Everything in one report (`text`, `json` or `html`) |

Try it on the example data:

    datalens correlations examples/study.csv
    datalens report examples/study.csv --format html --output report.html

## Cleaning

    datalens clean messy.csv -o clean.csv --steps names,trim,duplicates

Writes a cleaned copy and prints a log of every change. The original file is
never modified, and an existing output file is not overwritten without `--force`.

| Step | What it does |
|------|--------------|
| `names` | Lower-case column names with underscores (`Monthly Salary ($)` becomes `monthly_salary`) |
| `trim` | Remove leading and trailing spaces from text values |
| `duplicates` | Remove repeated rows (after trimming, so `"Asha "` and `"Asha"` match) |

## Cleaning

    datalens clean messy.csv -o clean.csv --steps names,trim,duplicates

Writes a cleaned copy and prints a log of every change. The original file is
never modified, and an existing output file is not overwritten without `--force`.

| Step | What it does |
|------|--------------|
| `names` | Lower-case column names with underscores (`Monthly Salary ($)` becomes `monthly_salary`) |
| `trim` | Remove leading and trailing spaces from text values |
| `duplicates` | Remove repeated rows (after trimming, so `"Asha "` and `"Asha"` match) |

## Development

    pip install -e . pytest pytest-cov
    pytest --cov=datalens

## Roadmap

- [x] Loading, type detection, summaries
- [x] Data quality checks and correlations
- [x] Text, JSON and HTML reports
- [ ] Cleaning: duplicates, missing values, type fixes
- [ ] Charts
- [ ] Simple models
- [ ] Web interface

Built as a learning project with an AI tutor (Claude).
