import os
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_PATH = BASE_DIR / "data" / "raw" / "stock_daily_prices.csv"
OUTPUT_PATH = BASE_DIR / "data" / "processed" / "stock_with_indicators.csv"


def main():
    if not RAW_PATH.exists():
        raise FileNotFoundError(f"Input file not found: {RAW_PATH}")

    print(f"Reading data from: {RAW_PATH}")
    df = pd.read_csv(RAW_PATH)

    # Rename columns from the pipeline format to the format we use here
    rename_map = {
        "price_date": "date",
        "open_price": "open",
        "high_price": "high",
        "low_price": "low",
        "close_price": "close",
    }
    df = df.rename(columns=rename_map)

    # Now check that we have the expected columns
    expected_cols = {"symbol", "date", "open", "high", "low", "close", "volume"}
    missing = expected_cols - set(df.columns)
    if missing:
        raise ValueError(f"Missing expected columns: {missing}")

    # Convert date to datetime
    df["date"] = pd.to_datetime(df["date"])

    # Sort by symbol + date
    df = df.sort_values(["symbol", "date"])

    # Group by symbol to compute rolling indicators per stock
    def add_indicators(group: pd.DataFrame) -> pd.DataFrame:
        group = group.copy()
        group["return_pct"] = group["close"].pct_change() * 100
        group["ma_20"] = group["close"].rolling(window=20, min_periods=1).mean()
        group["ma_50"] = group["close"].rolling(window=50, min_periods=1).mean()
        group["volatility_20"] = group["return_pct"].rolling(window=20, min_periods=1).std()
        return group

    df_with_ind = df.groupby("symbol", group_keys=False).apply(add_indicators)

    # Make sure output directory exists
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

    print(f"Saving processed data with indicators to: {OUTPUT_PATH}")
    df_with_ind.to_csv(OUTPUT_PATH, index=False)

    print("Done. Sample rows:")
    print(df_with_ind.tail(10))


if __name__ == "__main__":
    main()
