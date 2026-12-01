"""Offline test of the JSON -> CSV conversion using the synthetic fixture. Run: python -m unittest discover tests"""
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from fetch_paytm_prices import to_frame  # noqa: E402

FIXTURE = Path(__file__).resolve().parents[1] / "sample_response.json"


class ToFrameTest(unittest.TestCase):
    def setUp(self):
        self.df = to_frame(json.loads(FIXTURE.read_text()))

    def test_null_session_is_dropped(self):
        self.assertEqual(len(self.df), 11)  # 12 rows in, 1 null row dropped

    def test_columns(self):
        self.assertEqual(list(self.df.columns), ["date", "symbol", "currency", "open", "high", "low", "close",
                                                 "adj_close", "volume", "daily_return_pct", "ma_7"])

    def test_dates_are_indian_trading_days(self):
        self.assertEqual(str(self.df["date"].iloc[0]), "2026-01-05")

    def test_daily_return(self):
        first, second = self.df["close"].iloc[0], self.df["close"].iloc[1]
        self.assertAlmostEqual(self.df["daily_return_pct"].iloc[1], round((second / first - 1) * 100, 2), places=2)

    def test_moving_average_needs_seven_points(self):
        self.assertTrue(self.df["ma_7"].iloc[:6].isna().all())
        self.assertFalse(self.df["ma_7"].iloc[6:].isna().any())

    def test_api_error_is_reported(self):
        with self.assertRaises(ValueError):
            to_frame({"chart": {"result": None, "error": {"code": "Not Found"}}})


if __name__ == "__main__":
    unittest.main()
