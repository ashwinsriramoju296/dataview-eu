import unittest

from eu_upgrade.kpi_frames import format_kpi, period_total, with_delta


class TestKpiFrames(unittest.TestCase):
    def test_first_row_has_no_delta(self):
        rows = with_delta([{"value": 10}])
        self.assertIsNone(rows[0]["delta"])
        self.assertIsNone(rows[0]["pct"])

    def test_delta_and_pct(self):
        rows = with_delta([{"value": 100}, {"value": 125}])
        self.assertEqual(rows[1]["delta"], 25)
        self.assertEqual(rows[1]["pct"], 25.0)

    def test_zero_previous_gives_none(self):
        rows = with_delta([{"value": 0}, {"value": 5}])
        self.assertIsNone(rows[1]["pct"])

    def test_period_total(self):
        self.assertEqual(period_total([{"value": 2}, {"value": 3}]), 5)

    def test_format_kpi(self):
        self.assertEqual(format_kpi(1234.5), "1,234.50 EUR")

    def test_format_kpi_none(self):
        self.assertEqual(format_kpi(None), "n/a")


if __name__ == "__main__":
    unittest.main()
