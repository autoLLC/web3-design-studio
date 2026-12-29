"""One synthetic round. Unit and destination checks on pre-matched rows only."""
import unittest


def reconcile(rows, closing):
    expected = {"first": 300, "second": 200, "third": 300}
    if type(closing) is not int or closing < 0:
        raise ValueError("inventory")
    paid = withheld = 0
    seen = set()
    for beneficiary, credit, fee in rows:
        if beneficiary in seen or beneficiary not in expected:
            raise ValueError("recipient")
        if any(type(n) is not int or n < 0 for n in (credit, fee)):
            raise ValueError("units")
        if credit + fee != expected[beneficiary]:
            raise ValueError("allocation")
        seen.add(beneficiary)
        paid += credit
        withheld += fee
    if paid + withheld + closing != 800:
        raise ValueError("inventory")
    return paid, withheld, sorted(set(expected) - seen)


class Round(unittest.TestCase):
    rows = [("first", 297, 3), ("second", 198, 2)]

    def test_partial_then_complete(self):
        self.assertEqual(reconcile(self.rows, 300), (495, 5, ["third"]))
        self.assertEqual(reconcile(self.rows + [("third", 300, 0)], 0), (795, 5, []))

    def test_balanced_wrong_recipient(self):
        with self.assertRaisesRegex(ValueError, "recipient"):
            reconcile([("other", 297, 3), ("second", 198, 2)], 300)

    def test_replayed_or_unbalanced(self):
        for rows, ending in [(self.rows * 2, 0), (self.rows, 299),
                             ([("first", 301, -1)], 500)]:
            with self.assertRaises(ValueError):
                reconcile(rows, ending)


if __name__ == "__main__":
    unittest.main()
