import random
import unittest
from cohorts import FIXTURE, analyze, parse


class WindowTests(unittest.TestCase):
    def setUp(self):
        with FIXTURE.open(encoding="utf-8", newline="") as stream:
            self.rows = parse(stream)

    def test_counters(self):
        result = analyze(self.rows, 600000, 1)
        self.assertEqual(result["count"], 4)
        self.assertEqual([w["addresses"] for w in result["windows"]], [1, 1, 1, 1])
        self.assertEqual(result["excluded"], dict(duplicate=1, linked=1, unknown=1,
                                                 outside_window=1, unsettled=1, sell=1))
        for i in range(10):
            random.Random(i).shuffle(self.rows)
            self.assertEqual(analyze(self.rows, 600000, 1), result)

    def test_edges(self):
        for ms, index in [(0, 0), (5999, 0), (6000, 1), (29999, 1), (30000, 2),
                          (299999, 2), (300000, 3), (599999, 3)]:
            result = analyze([dict(self.rows[0], elapsed_ms=str(ms))], 600000, 1)
            self.assertEqual(result["windows"][index]["addresses"], 1)
        self.assertEqual(analyze(self.rows, 600001, 1)["count"], 5)

    def test_dust_and_empty(self):
        self.assertEqual(analyze([], 600000, 1)["count"], None)
        self.assertEqual(analyze(self.rows, 600000, 31)["count"], 0)
        self.assertEqual(analyze(self.rows, 600000, 11)["windows"][3]["addresses"], 2)

    def test_rejects(self):
        for key, value in [("relationship","linked"), ("mint","other"), ("network","test"),
                           ("side","sell"), ("status","ok"), ("amount_raw","-1"),
                           ("elapsed_ms","1.0"), ("path","01")]:
            with self.assertRaises(ValueError):
                analyze(self.rows + [dict(self.rows[0], **{key:value})], 600000, 1)
        with self.assertRaises(ValueError):
            analyze(self.rows, 300000, 1)
        with self.assertRaises(ValueError):
            analyze(self.rows, 600000, 0)


if __name__ == "__main__":
    unittest.main()
