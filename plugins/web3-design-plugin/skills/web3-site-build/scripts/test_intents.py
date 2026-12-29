"""Offline write-boundary exercise. No requests, credentials, signing or external effects."""
import sqlite3
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
from pathlib import Path
from threading import Barrier


def reserve(db, session, resource, key, units):
    # Immutable mock session supplied by the test harness, never by the request body.
    tenant, actor, allowed = session
    if resource not in allowed:
        raise PermissionError("denied")
    if type(units) is not int or not 0 < units < 2**63:
        raise ValueError("invalid units")
    identity = tenant, actor, "reserve", key
    with closing(sqlite3.connect(db)) as con, con:
        added = con.execute("""
          INSERT INTO intents VALUES (?,?,?,?,?,?,'pending')
          ON CONFLICT(tenant,actor,operation,request) DO NOTHING
        """, (*identity, resource, units)).rowcount
        stored, amount, state = con.execute("""
          SELECT resource,units,state FROM intents
          WHERE tenant=? AND actor=? AND operation=? AND request=?
        """, identity).fetchone()
        if (stored, amount) != (resource, units):
            raise ValueError("conflicting intent")
        return bool(added), state


class Intents(unittest.TestCase):
    session = ("east", "reader", ("one", "two"))

    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.db = Path(folder.name) / "demo.db"
        with closing(sqlite3.connect(self.db)) as con, con:
            con.execute("""CREATE TABLE intents(
                tenant TEXT NOT NULL, actor TEXT NOT NULL, operation TEXT NOT NULL,
                request TEXT NOT NULL, resource TEXT NOT NULL, units INTEGER NOT NULL,
                state TEXT NOT NULL, PRIMARY KEY(tenant,actor,operation,request))""")

    def test_race_and_recovery(self):
        gate = Barrier(2, timeout=5)

        def submit():
            gate.wait()
            return reserve(self.db, self.session, "one", "same", 12)

        with ThreadPoolExecutor(max_workers=2) as pool:
            jobs = [pool.submit(submit) for _ in range(2)]
            self.assertCountEqual([job.result() for job in jobs],
                                  [(True, "pending"), (False, "pending")])
        # Simulated worker transitions. A retry cannot decide its own outcome.
        for prior, observed in [("pending", "unknown"), ("unknown", "settled")]:
            with closing(sqlite3.connect(self.db)) as con, con:
                count = con.execute("""UPDATE intents SET state=? WHERE tenant='east'
                    AND actor='reader' AND operation='reserve' AND request='same'
                    AND state=?""", (observed, prior)).rowcount
                self.assertEqual(count, 1)
            self.assertEqual(reserve(self.db, self.session, "one", "same", 12),
                             (False, observed))

    def test_scope_and_conflicts(self):
        for tenant, actor in [("east", "reader"), ("west", "reader"), ("east", "other")]:
            self.assertEqual(reserve(self.db, (tenant, actor, ("one",)), "one", "key", 5),
                             (True, "pending"))
        with self.assertRaises(PermissionError):
            reserve(self.db, ("east", "reader", ()), "one", "key", 5)
        for resource, units in [("two", 5), ("one", 6), ("one", True), ("one", 0)]:
            with self.assertRaises(ValueError):
                reserve(self.db, self.session, resource, "key", units)


if __name__ == "__main__":
    unittest.main()
