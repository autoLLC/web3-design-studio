"""Run with python -B scripts/test_receipts.py from the skill folder."""
import copy
import json
from pathlib import Path
import random
import unittest
from receipts import summarize, unique_keys, units

EXAMPLE = json.loads((Path(__file__).resolve().parents[1] / "fixtures" /
                      "receipts.json").read_text(encoding="utf-8"))


class ReceiptTests(unittest.TestCase):
    def setUp(self):
        self.data = copy.deepcopy(EXAMPLE)
        self.events = self.data["events"]

    def test_instructions_count_once(self):
        result = summarize(self.data)
        self.assertEqual([e["path"] for e in result["included"]], ["2.0", "2.1"])
        self.assertEqual((result["raw"], result["display"]), ("1500000", "1.50"))
        self.assertEqual(result["excluded"], dict(duplicate=1, error=1, asset=1,
                         beneficiary=1, status=1, network=1, program=1, round=1))

    def test_order(self):
        expected = summarize(self.data)
        for seed in range(20):
            random.Random(seed).shuffle(self.events)
            self.assertEqual(summarize(self.data), expected)

    def test_mutation(self):
        self.events[2]["raw"] = "750000"
        self.assertEqual(summarize(self.data)["display"], "2.00")

    def test_unsigned(self):
        self.events[2]["raw"] = "18446744073709551615"
        self.assertEqual(summarize(self.data)["raw"], "18446744073710801615")
        self.assertEqual(units(1, 6), "0.000001")
        self.assertEqual(units(23, 0), "23")
        for bad in ["18446744073709551616", "-1", "01", "2.5", 7, True, "1e4", "١٢"]:
            self.events[2]["raw"] = bad
            with self.assertRaises(ValueError):
                summarize(self.data)

    def test_no_rows(self):
        self.data["events"] = []
        self.assertEqual(summarize(self.data)["display"], "0.00")
        self.data["events"] = None
        result = summarize(self.data)
        self.assertIsNone(result["raw"])
        self.assertEqual(result["state"], "unavailable")

    def test_wrong_filter(self):
        self.data["target"]["beneficiary"] = "nobody"
        self.assertEqual(summarize(self.data)["raw"], "0")

    def test_invalid(self):
        for field, value in [("path", "2.01"), ("error", False), ("decimals", True),
                             ("raw", "2"), ("status", "paid")]:
            data = copy.deepcopy(EXAMPLE)
            data["events"][0][field] = value
            with self.assertRaises(ValueError):
                summarize(data)
        del self.events[1]["error"]
        with self.assertRaises(ValueError):
            summarize(self.data)
        with self.assertRaises(ValueError):
            json.loads('{"k":1,"k":2}', object_pairs_hook=unique_keys)


if __name__ == "__main__":
    unittest.main()
