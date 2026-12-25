

import unittest
from pathlib import Path
from data_cleaning import clean_sales_data

BASE_DIR = Path(__file__).resolve().parent.parent


class TestSalesData(unittest.TestCase):

    def setUp(self):
        file_path = BASE_DIR / "input" / "sales.csv"
        self.valid, self.invalid = clean_sales_data(file_path)

    def test_total_records(self):
        self.assertEqual(len(self.valid) + len(self.invalid), 25)

    def test_valid_records(self):
        self.assertEqual(len(self.valid), 16)

    def test_invalid_records(self):
        self.assertEqual(len(self.invalid), 9)

    def test_total_revenue(self):
        revenue = sum(row["Revenue"] for row in self.valid)
        self.assertAlmostEqual(revenue, 418390)

    def test_positive_revenue(self):
        for row in self.valid:
            self.assertGreater(row["Revenue"], 0)


if __name__ == "__main__":
    unittest.main()