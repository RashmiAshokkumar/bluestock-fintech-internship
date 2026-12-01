#!/usr/bin/env python3
"""Week 2, Task 2: call a public API, inspect the JSON response, convert it to CSV.

API: Yahoo Finance chart endpoint (public, no API key).
     GET https://query1.finance.yahoo.com/v8/finance/chart/PAYTM.NS?range=6mo&interval=1d

Three ways to run it:
    python fetch_paytm_prices.py                      # live call to the API
    python fetch_paytm_prices.py --input saved.json   # JSON you saved from Postman or Bruno
    python fetch_paytm_prices.py --sample             # offline test with SYNTHETIC data (not real prices)

Output: a CSV with one row per trading day plus two derived columns
(daily_return_pct and ma_7, a 7-day moving average of the close).
"""
import argparse
import json
import sys
from pathlib import Path

import pandas as pd
import requests

URL = "https://query1.finance.yahoo.com/v8/finance/chart/{symbol}"
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; bluestock-week2-assignment)"}
HERE = Path(__file__).resolve().parent


def fetch(symbol: str, range_: str, interval: str) -> dict:
    """HTTP GET with query parameters; returns the parsed JSON body."""
    resp = requests.get(
        URL.format(symbol=symbol),
        params={"range": range_, "interval": interval},
        headers=HEADERS,
        timeout=20,
    )
    resp.raise_for_status()  # raises on 4xx / 5xx so errors are not silent
    return resp.json()


def describe(obj, path="response", depth=0, max_depth=4):
    """Print the shape of the JSON (keys, types, list lengths) so it can be inspected."""
    pad = "  " * depth
    if isinstance(obj, dict):
        print(f"{pad}{path}: object with {len(obj)} keys")
        if depth < max_depth:
            for key, value in obj.items():
                describe(value, key, depth + 1, max_depth)
    elif isinstance(obj, list):
        print(f"{pad}{path}: list of {len(obj)} items")
        if obj and depth < max_depth:
            describe(obj[0], f"{path}[0]", depth + 1, max_depth)
    else:
        print(f"{pad}{path}: {type(obj).__name__} = {obj!r}")


def to_frame(payload: dict) -> pd.DataFrame:
    """Flatten the nested chart JSON into a tidy table."""
    chart = payload.get("chart", {})
    if chart.get("error"):
        raise ValueError(f"API returned an error: {chart['error']}")
    results = chart.get("result")
    if not results:
        raise ValueError("No data in response (check the symbol, range and interval).")

    result = results[0]
    meta = result.get("meta", {})
    quote = result["indicators"]["quote"][0]
    adjclose = result["indicators"].get("adjclose", [{}])[0].get("adjclose")

    df = pd.DataFrame(
        {
            "timestamp": result["timestamp"],
            "open": quote["open"],
            "high": quote["high"],
            "low": quote["low"],
            "close": quote["close"],
            "adj_close": adjclose if adjclose is not None else quote["close"],
            "volume": quote["volume"],
        }
    )
    # Holidays and halted sessions come back as null: drop them.
    df = df.dropna(subset=["close"]).reset_index(drop=True)

    # Unix seconds (UTC) -> calendar date in Indian time.
    df["date"] = (
        pd.to_datetime(df["timestamp"], unit="s", utc=True)
        .dt.tz_convert("Asia/Kolkata")
        .dt.date
    )
    df["symbol"] = meta.get("symbol", "")
    df["currency"] = meta.get("currency", "")
    df["volume"] = df["volume"].astype("int64")

    # Derived columns for analysis.
    df["daily_return_pct"] = (df["close"].pct_change() * 100).round(2)
    df["ma_7"] = df["close"].rolling(7).mean().round(2)
    for col in ("open", "high", "low", "close", "adj_close"):
        df[col] = df[col].round(2)

    columns = ["date", "symbol", "currency", "open", "high", "low", "close",
               "adj_close", "volume", "daily_return_pct", "ma_7"]
    return df[columns]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--symbol", default="PAYTM.NS", help="Yahoo symbol (NSE: PAYTM.NS, BSE: 543396.BO)")
    parser.add_argument("--range", dest="range_", default="6mo", help="1mo, 3mo, 6mo, 1y ...")
    parser.add_argument("--interval", default="1d", help="1d, 1wk ...")
    parser.add_argument("--input", help="Read JSON saved from Postman/Bruno instead of calling the API")
    parser.add_argument("--sample", action="store_true", help="Use sample_response.json (synthetic test data)")
    parser.add_argument("--out", default=str(HERE / "output" / "paytm_prices.csv"))
    parser.add_argument("--save-json", default=str(HERE / "output" / "paytm_raw_response.json"))
    args = parser.parse_args()

    if args.sample:
        payload = json.loads((HERE / "sample_response.json").read_text())
        print("NOTE: using SYNTHETIC sample data. Do not submit this CSV as real market data.\n")
    elif args.input:
        payload = json.loads(Path(args.input).read_text())
    else:
        try:
            payload = fetch(args.symbol, args.range_, args.interval)
        except requests.RequestException as exc:
            print(f"Request failed: {exc}", file=sys.stderr)
            print("Tip: send the same GET in Postman/Bruno, save the body as JSON, "
                  "then run with --input saved.json", file=sys.stderr)
            return 1
        Path(args.save_json).parent.mkdir(parents=True, exist_ok=True)
        Path(args.save_json).write_text(json.dumps(payload, indent=2))
        print(f"Saved raw response to {args.save_json}\n")

    print("JSON structure:")
    describe(payload)

    df = to_frame(payload)
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(out, index=False)

    print(f"\nWrote {len(df)} rows to {out}")
    print(df.head().to_string(index=False))
    print(f"\nPeriod: {df['date'].min()} to {df['date'].max()} | "
          f"Close range: {df['close'].min()} to {df['close'].max()} | "
          f"Average daily volume: {int(df['volume'].mean()):,}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
