import pandas as pd

from datalens.htmlreport import build_html


def sample():
    return pd.DataFrame({
        "a": [1, 2, 3, 4, 5],
        "b": [2, 4, 6, 8, 10],
        "city": ["x", "y", "x", "y", "x"],
    })


def test_page_is_a_complete_document():
    page = build_html(sample(), "demo.csv")
    assert page.startswith("<!DOCTYPE html>")
    assert "<title>DataLens report: demo.csv</title>" in page
    assert page.endswith("</html>\n")


def test_every_section_is_present():
    page = build_html(sample())
    for heading in ("<h2>Summary</h2>", "<h2>Data quality</h2>", "<h2>Correlations</h2>"):
        assert heading in page


def test_columns_appear_in_the_summary_table():
    page = build_html(sample())
    for name in ("a", "b", "city"):
        assert f"<td>{name}</td>" in page


def test_correlated_pairs_are_listed():
    assert "<td>strong positive</td>" in build_html(sample())


def test_a_note_replaces_empty_tables():
    page = build_html(pd.DataFrame({"x": [1, 2, 3, 4, 5, 6]}))
    assert "No missing values." in page
    assert "No outliers found." in page
    assert "No correlated pairs." in page


def test_data_is_escaped():
    df = pd.DataFrame({"<i>col</i>": ["<script>alert(1)</script>"] * 3 + ["a", "b", "c"]})
    page = build_html(df, "<x>.csv")
    assert "<script>" not in page
    assert "<i>col</i>" not in page
    assert "&lt;script&gt;alert(1)&lt;/script&gt;" in page
    assert "&lt;x&gt;.csv" in page
