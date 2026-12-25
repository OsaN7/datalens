# DataLens

Explore, clean and model CSV data from the command line.

## Status

Day 1: CSV loader with tests.

Built as a learning project with an AI tutor (Claude).

Day 2: column type detection (numeric, boolean, datetime, categorical, text).

## Usage

    python -m datalens summary data.csv

Prints the number of rows and columns, duplicate rows, and for every column:
its detected type, missing values, unique values and key statistics.

Day 3: summary statistics and the summary command.

    python -m datalens profile data.csv

Reports missing values per column, duplicate rows, and numeric outliers
(values more than 1.5 x IQR outside the middle half of the data).

Day 4: data quality profile (missing values, duplicates, outliers).

    python -m datalens correlations data.csv --threshold 0.7
    python -m datalens report data.csv --output report.txt

`correlations` lists pairs of numeric columns with |r| above the threshold
(Pearson correlation, from -1 to +1). `report` combines the summary, the data
quality profile and the correlations in one file.

Day 5: correlations and a combined report.

    python -m datalens report data.csv --format json
    python -m datalens report data.csv --format html --output report.html

`report` can print plain text (default), JSON for other programs to read, or a
self-contained HTML page you can open in a browser. All values from the CSV are
escaped, so a file cannot inject markup into the page.

Day 6: JSON and HTML reports.

    python -m datalens report data.csv --format json
    python -m datalens report data.csv --format html --output report.html

`report` can print plain text (default), JSON for other programs to read, or a
self-contained HTML page you can open in a browser. All values from the CSV are
escaped, so a file cannot inject markup into the page.

Day 6: JSON and HTML reports.
