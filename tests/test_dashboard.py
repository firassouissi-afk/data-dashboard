"""Tests for sales data loading and filtering."""

from main import filter_region, load_rows


def test_load_sample_and_filter_by_region():
    """Bundled data loads and region filtering returns only matching rows."""
    rows = load_rows()
    assert len(rows) == 6
    assert {row["region"] for row in filter_region(rows, "North")} == {"North"}


def test_all_filter_preserves_rows():
    """The All option returns the original records."""
    rows = load_rows()
    assert filter_region(rows, "All") == rows
