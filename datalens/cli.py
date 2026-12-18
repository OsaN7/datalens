"""Command-line interface for DataLens."""

import argparse
import sys

from .loader import load_csv
from .summary import format_summary, summarize


def build_parser():
    parser = argparse.ArgumentParser(
        prog="datalens", description="Explore, clean and model CSV data"
    )
    sub = parser.add_subparsers(dest="command", required=True)

    summary = sub.add_parser("summary", help="show a summary of a CSV file")
    summary.add_argument("file", help="path to the CSV file")
    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        df = load_csv(args.file)
    except (OSError, ValueError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1

    print(format_summary(summarize(df)))
    return 0
