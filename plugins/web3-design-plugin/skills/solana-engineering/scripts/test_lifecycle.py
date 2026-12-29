"""Synthetic read/recovery model. No SDK, network, wallet, persistence or signing."""
import unittest
from itertools import permutations


class Screen:
    def __init__(self):
        self.epoch = 0
        self.value = self.selection = None
        self.tracking = {}

    def select(self, account):
        self.epoch += 1
        self.selection, self.value = account, None
        return account, self.epoch

    def read(self, token, raw):
        if token == (self.selection, self.epoch):
            self.value = raw

    def review(self, intent):
        scope = self.selection, intent
        if scope in self.tracking:
            return False
        self.tracking[scope] = "awaiting"
        return True

    def observe(self, account, intent, observation):
        key = account, intent
        before = self.tracking.get(key)
        if before in (None, "settled", "failed"):
            return
        if observation == "net-reconciled-final":
            self.tracking[key] = "settled"
        elif observation == "verified-failure":
            self.tracking[key] = "failed"
        elif observation == "confirmed":
            self.tracking[key] = "confirmed"
        elif before != "confirmed":
            self.tracking[key] = "unresolved"


class Lifecycle(unittest.TestCase):
    def test_same_account_after_switch(self):
        for order in permutations(range(3)):
            app = Screen()
            reads = [app.select(a) for a in ("A", "B", "A")]
            for i in order:
                app.read(reads[i], str(i))
                self.assertIn(app.value, (None, "2"))
            self.assertEqual(app.value, "2")

    def test_duplicate_callback_and_delayed_status(self):
        app = Screen()
        app.select("A")
        self.assertTrue(app.review("one"))
        for event in ("timeout", "callback", "confirmed", "timeout"):
            app.observe("A", "one", event)
            self.assertFalse(app.review("one"))
        self.assertEqual(app.tracking["A", "one"], "confirmed")
        app.select("B")
        app.observe("A", "one", "net-reconciled-final")
        app.observe("A", "one", "callback")
        self.assertEqual(app.tracking["A", "one"], "settled")
        self.assertNotIn(("B", "one"), app.tracking)
        self.assertIsNone(app.value)

    def test_unknown_is_not_failure(self):
        app = Screen()
        app.select("A")
        app.review("one")
        app.observe("A", "one", "expired-local-clock")
        self.assertEqual(app.tracking["A", "one"], "unresolved")
        app.observe("A", "one", "verified-failure")
        self.assertEqual(app.tracking["A", "one"], "failed")
        self.assertFalse(app.review("one"))


if __name__ == "__main__":
    unittest.main()
