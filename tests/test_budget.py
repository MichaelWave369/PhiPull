import json
import unittest
from decimal import Decimal
from model.budget import CATALOG, summarize


class BudgetTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(CATALOG.read_text())

    def test_allowance_total(self):
        result = summarize(self.data)
        self.assertEqual(result["allowance_low"], Decimal(315))
        self.assertEqual(result["allowance_high"], Decimal(1025))

    def test_lab_price_separate(self):
        result = summarize(self.data)
        self.assertEqual(result["published_prices"], {"instrument": Decimal(1900)})
        self.assertIn("limiter", result["unknown_prices"])
        self.assertEqual(len(result["unknown_prices"]), 5)

    def test_reversed_range(self):
        self.data["planning_allowances"][0]["low"] = 1000
        with self.assertRaises(ValueError):
            summarize(self.data)

    def test_unknown_not_zero(self):
        self.data["candidates"][0]["price_usd"] = None
        result = summarize(self.data)
        self.assertNotIn("limiter", result["published_prices"])

    def test_duplicate_allowance(self):
        self.data["planning_allowances"].append(self.data["planning_allowances"][0])
        with self.assertRaises(ValueError):
            summarize(self.data)

    def test_invalid_price(self):
        self.data["candidates"][0]["price_usd"] = -1
        with self.assertRaises(ValueError):
            summarize(self.data)

    def test_approval_rejected(self):
        self.data["candidates"][0]["decision"] = "approved"
        with self.assertRaises(ValueError):
            summarize(self.data)
