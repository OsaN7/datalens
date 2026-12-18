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
