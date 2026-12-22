"""Combine every analysis into a single report."""

import json

from .correlations import describe_strength, format_correlations, top_correlations
from .quality import format_profile, quality_data
from .summary import format_summary, summarize


def build_report(df, name="data"):
    """Return summary, data quality and correlations as one text report."""
    parts = [
        f"DataLens report: {name}",
        "",
        "## Summary",
        "",
        format_summary(summarize(df)),
        "",
        "## Data quality",
        "",
        format_profile(df),
        "",
        "## Correlations",
        "",
        format_correlations(df),
    ]
    return "\n".join(parts) + "\n"


def build_data(df, name="data"):
    """Collect every result as plain Python data (dicts, lists, numbers, text)."""
    return {
        "name": name,
        "summary": summarize(df),
        "quality": quality_data(df),
        "correlations": [
            {"a": a, "b": b, "r": r, "strength": describe_strength(r)}
            for a, b, r in top_correlations(df)
        ],
    }


def build_json(df, name="data"):
    """Return the report data as pretty-printed JSON text."""
    return json.dumps(build_data(df, name), indent=2) + "\n"
