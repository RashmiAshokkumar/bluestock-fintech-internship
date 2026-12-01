# Task: API Data Extraction (JSON to CSV)

Call a public API, inspect the JSON response, and convert it to a CSV for analysis. Company used throughout Week 2: Paytm (NSE: PAYTM).

**API:** Yahoo Finance chart endpoint, public and keyless.
`GET https://query1.finance.yahoo.com/v8/finance/chart/PAYTM.NS?range=6mo&interval=1d`

| Part | Value |
|---|---|
| Method | GET (reads data; POST would send data to create something) |
| Query parameters | `range` (how far back), `interval` (candle size) |
| Authentication | None for this endpoint. Many APIs need a key sent in a header or query parameter. |
| Response format | JSON: `chart.result[0]` holds `meta`, `timestamp`, and `indicators.quote[0]` (open, high, low, close, volume) |

## Steps

1. **Call it in Bruno or Postman.** New GET request with the URL above. Add `range=6mo` and `interval=1d` as query parameters and a `User-Agent: Mozilla/5.0` header. Send it, expect `200 OK`, and save a screenshot of the request and response to `screenshots/`.
2. **Save the body.** Copy the JSON response to `output/paytm_raw_response.json`.
3. **Convert it.**
   ```
   pip install -r requirements.txt
   python fetch_paytm_prices.py --input output/paytm_raw_response.json
   ```
   Or let the script make the call itself: `python fetch_paytm_prices.py`.
4. **Check the result.** `output/paytm_prices.csv` has one row per trading day with open, high, low, close, adjusted close, volume, `daily_return_pct` and `ma_7` (7-day moving average of the close). Screenshot it into `screenshots/`.
5. **Fill in the observations below** from your real file.

## What the script does

- Prints the structure of the JSON so you can see how it is nested.
- Flattens parallel arrays (`timestamp`, `open`, `high`, ...) into a table.
- Drops sessions where the API returns null (holidays, halts).
- Converts Unix timestamps to Indian dates.
- Adds daily return and a 7-day moving average.

## Offline test

`python -m unittest discover tests` checks the conversion against `sample_response.json`. That file is **synthetic**: invented numbers in the same format, used only for testing. Never submit the CSV from `--sample` as real data.

## Observations (fill in from your real CSV)

- Period covered: 2026-06-01 to 2026-12-01
- Highest and lowest close: 1939.9 on 2026-11-13 and 1023.1 on 2026-06-11
- Largest one-day move and the date: 9.88 % on 2026-08-10
- Average daily volume: 3915633
