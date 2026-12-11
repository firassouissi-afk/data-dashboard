# Data Dashboard

An interactive Streamlit dashboard for exploring a bundled sample sales CSV with region filters and charts.

## Features

- Filter sample records by region
- KPI totals and a daily sales chart
- Included CSV dataset

## Tech stack

Python 3.10+, Streamlit, and pandas.

## Installation

```console
python -m pip install -r requirements.txt
```

## Usage

```console
python -m streamlit run main.py
```

## How it works

The app loads the local CSV, applies the selected region filter, and renders totals and a date-grouped chart. It does not send data to a remote service.

## Project structure

```text
main.py
data/sample_sales.csv
tests/
```

## Running the tests

```console
python -m pytest
```

## Possible improvements

- Support uploaded datasets and more chart types
- Add date-range and product filters

## License (MIT)

See [LICENSE](LICENSE).
