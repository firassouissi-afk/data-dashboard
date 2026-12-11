"""Explore the included sales data using Streamlit."""

from __future__ import annotations

import csv
from pathlib import Path

DATA_FILE = Path(__file__).with_name("data") / "sample_sales.csv"


def load_rows(path: Path = DATA_FILE) -> list[dict[str, str]]:
    """Load CSV rows as dictionaries."""
    with path.open(newline="", encoding="utf-8") as source:
        return list(csv.DictReader(source))


def filter_region(rows: list[dict[str, str]], region: str) -> list[dict[str, str]]:
    """Return all rows for a region, or all rows when region is `All`."""
    if region == "All":
        return rows
    return [row for row in rows if row["region"] == region]


def main() -> None:
    """Render the interactive dashboard."""
    import pandas as pd
    import streamlit as st

    st.title("Sample Sales Dashboard")
    rows = load_rows()
    regions = ["All"] + sorted({row["region"] for row in rows})
    selected = st.selectbox("Region", regions)
    filtered = filter_region(rows, selected)
    frame = pd.DataFrame(filtered)
    frame["revenue"] = pd.to_numeric(frame["revenue"])
    frame["units"] = pd.to_numeric(frame["units"])
    st.metric("Revenue", f"${frame['revenue'].sum():,.2f}")
    st.metric("Units sold", int(frame["units"].sum()))
    st.bar_chart(frame.groupby("date")["revenue"].sum())
    st.dataframe(frame, use_container_width=True)


if __name__ == "__main__":
    main()
