"""Render the analysis as a self-contained HTML page."""

from html import escape

from .report import build_data
from .summary import column_details

CSS = """
body{font-family:system-ui,sans-serif;max-width:960px;margin:2rem auto;padding:0 1rem;color:#222;background:#fff}
h1{margin-bottom:.2rem}
h2{margin-top:2rem;border-bottom:2px solid #eee;padding-bottom:.3rem}
.cards{display:flex;gap:1rem;flex-wrap:wrap}
.card{background:#f5f7fa;border-radius:8px;padding:.8rem 1.2rem}
.card b{display:block;font-size:1.6rem}
table{border-collapse:collapse;width:100%;margin:.8rem 0}
th,td{text-align:left;padding:.4rem .6rem;border-bottom:1px solid #e5e5e5;font-size:.9rem}
th{background:#f5f7fa}
.muted{color:#777}
@media (prefers-color-scheme:dark){
body{background:#16181c;color:#e6e6e6}
.card,th{background:#22262c}
th,td,h2{border-color:#333}
.muted{color:#999}
}
"""


def _table(headers, rows):
    head = "".join(f"<th>{escape(str(h))}</th>" for h in headers)
    body = "".join(
        "<tr>" + "".join(f"<td>{escape(str(cell))}</td>" for cell in row) + "</tr>"
        for row in rows
    )
    return f"<table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>"


def _table_or_note(headers, rows, note):
    if rows:
        return _table(headers, rows)
    return f'<p class="muted">{escape(note)}</p>'


def _card(label, value):
    return f'<div class="card"><b>{escape(str(value))}</b>{escape(label)}</div>'


def build_html(df, name="data"):
    """Return a complete HTML page with the summary, quality checks and correlations."""
    data = build_data(df, name)
    summary, quality = data["summary"], data["quality"]
    title = f"DataLens report: {name}"

    column_rows = [
        [col, info["type"], info["count"], info["missing"], info["unique"],
         column_details(info)]
        for col, info in summary["column_info"].items()
    ]
    missing_rows = [
        [col, info["missing"], f"{info['missing_pct']}%"]
        for col, info in quality["missing"].items()
    ]
    outlier_rows = [
        [col, len(values), ", ".join(str(v) for v in values)]
        for col, values in quality["outliers"].items()
        if values
    ]
    correlation_rows = [
        [c["a"], c["b"], f"{c['r']:+.3f}", c["strength"]] for c in data["correlations"]
    ]

    dups = quality["duplicate_rows"]
    duplicate_text = f"{dups['count']} duplicate row(s)"
    if dups["indexes"]:
        duplicate_text += " at row indexes " + ", ".join(str(i) for i in dups["indexes"])

    lines = [
        "<!DOCTYPE html>",
        '<html lang="en">',
        "<head>",
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        f"<title>{escape(title)}</title>",
        f"<style>{CSS}</style>",
        "</head>",
        "<body>",
        f"<h1>{escape(title)}</h1>",
        "<h2>Summary</h2>",
        '<div class="cards">',
        _card("rows", summary["rows"]),
        _card("columns", summary["columns"]),
        _card("duplicate rows", summary["duplicate_rows"]),
        "</div>",
        _table(["Column", "Type", "Count", "Missing", "Unique", "Details"], column_rows),
        "<h2>Data quality</h2>",
        "<h3>Missing values</h3>",
        _table_or_note(["Column", "Missing", "Share"], missing_rows, "No missing values."),
        "<h3>Duplicates</h3>",
        f"<p>{escape(duplicate_text)}</p>",
        "<h3>Outliers (IQR rule)</h3>",
        _table_or_note(["Column", "Count", "Values"], outlier_rows, "No outliers found."),
        "<h2>Correlations</h2>",
        _table_or_note(["Column A", "Column B", "r", "Strength"],
                       correlation_rows, "No correlated pairs."),
        "</body>",
        "</html>",
    ]
    return "\n".join(lines) + "\n"
