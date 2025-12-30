# Stock Price Analytics & Indicators

Small data project that computes technical indicators on historical stock prices.

## Tech Stack
- Python
- Pandas
- CSV files

## What it does
- Reads daily stock prices from `data/raw/stock_daily_prices.csv`
- Sorts data by symbol and date
- Calculates:
  - Daily return percentage
  - 20-day moving average
  - 50-day moving average
  - 20-day rolling volatility
- Saves enriched dataset to `data/processed/stock_with_indicators.csv`, ready for Tableau/Power BI dashboards.

## How to run

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python src/compute_indicators.py
