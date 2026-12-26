"""Command-line interface for DataLens."""

import argparse
import sys
from pathlib import Path

from . import __version__
from .cleaning import STEPS, clean, format_changes
from .correlations import format_correlations
from .htmlreport import build_html
from .loader import load_csv
from .quality import format_profile
from .report import build_json, build_report
from .summary import format_summary, summarize

BUILDERS = {"text": build_report, "json": build_json, "html": build_html}


def build_parser():
    parser = argparse.ArgumentParser(
        prog="datalens", description="Explore, clean and model CSV data"
    )
    parser.add_argument(
        "--version", action="version", version=f"%(prog)s {__version__}"
    )
    sub = parser.add_subparsers(dest="command", required=True)

    summary = sub.add_parser("summary", help="show a summary of a CSV file")
    summary.add_argument("file", help="path to the CSV file")

    profile = sub.add_parser(
        "profile", help="check a CSV file for missing values, duplicates and outliers"
    )
    profile.add_argument("file", help="path to the CSV file")

    corr = sub.add_parser(
        "correlations", help="show which numeric columns move together"
    )
    corr.add_argument("file", help="path to the CSV file")
    corr.add_argument(
        "--threshold", type=float, default=0.5,
        help="smallest |r| to show, between 0 and 1 (default 0.5)",
    )

    report = sub.add_parser(
        "report", help="summary, data quality and correlations in one report"
    )
    report.add_argument("file", help="path to the CSV file")
    report.add_argument(
        "-f", "--format", choices=sorted(BUILDERS), default="text",
        help="output format (default text)",
    )
    report.add_argument("-o", "--output", help="write the report to this file")
    clean_cmd = sub.add_parser(
        "clean", help="write a cleaned copy of a CSV file (the original is never changed)"
    )
    clean_cmd.add_argument("file", help="path to the CSV file")
    clean_cmd.add_argument(
        "-o", "--output", required=True, help="where to write the cleaned CSV"
    )
    clean_cmd.add_argument(
        "--steps", default=",".join(STEPS),
        help="comma-separated cleaning steps (available: " + ", ".join(STEPS) + ")",
    )
    clean_cmd.add_argument(
        "--force", action="store_true", help="overwrite the output file if it exists"
    )
    return parser


def run(args, df):
    """Run one command and return the text to print."""
    if args.command == "summary":
        return format_summary(summarize(df))
    if args.command == "profile":
        return format_profile(df)
    if args.command == "correlations":
        return format_correlations(df, args.threshold)
    if args.command == "clean":
        return run_clean(args, df)

    text = BUILDERS[args.format](df, Path(args.file).name)
    if args.output:
        Path(args.output).write_text(text)
        return f"Report written to {args.output}"
    return text.rstrip("\n")


def run_clean(args, df):
    """Write a cleaned copy of the data and describe what changed."""
    source, target = Path(args.file).resolve(), Path(args.output).resolve()
    if source == target:
        raise ValueError("the output must be a different file from the input")
    if target.exists() and not args.force:
        raise ValueError(f"{args.output} already exists (use --force to overwrite)")
    steps = [s.strip() for s in args.steps.split(",") if s.strip()]
    cleaned, changes = clean(df, steps)
    cleaned.to_csv(target, index=False)
    return f"{format_changes(changes)}\n\nCleaned file written to {args.output}"


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        df = load_csv(args.file)
        print(run(args, df))
    except (OSError, ValueError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    return 0
