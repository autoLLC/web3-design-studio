"""Offline consistency check for one synthetic legacy transaction. No RPC or signing."""
import json
import re
import unittest
from pathlib import Path


def require(condition):
    if not condition:
        raise ValueError("unresolved")


def amount(obj):
    raw = obj["amount"]
    require(type(obj["decimals"]) is int and obj["decimals"] == 6)
    require(isinstance(raw, str) and re.fullmatch(r"0|[1-9][0-9]{0,19}", raw))
    require(int(raw) < 2**64)
    return int(raw)


def reconcile(sample):
    require(sample["label"] == "DEMO ONLY")
    tx, status = sample["result"], sample["status"]
    require(tx["version"] == "legacy" and tx["slot"] == status["slot"] == 88)
    require(status["confirmationStatus"] == "finalized" and status["err"] is None)
    meta = tx["meta"]
    require(meta["err"] is None and tx["transaction"]["signatures"] == ["sample"])
    msg = tx["transaction"]["message"]
    names = ["payer", "vault", "recipient", "asset", "token", "router"]
    require([k["pubkey"] for k in msg["accountKeys"]] == names)
    require(all(k["signer"] is (i == 0) for i, k in enumerate(msg["accountKeys"])))
    require(msg["instructions"] == [{"programId": "router", "accounts": names[:-1]}])
    group, = meta["innerInstructions"]
    require(group["index"] == 0 and type(group["index"]) is int)
    action, = group["instructions"]
    require(action["programId"] == "token" and action["parsed"]["type"] == "transferChecked")
    info = action["parsed"]["info"]
    require([info[f] for f in ("authority", "source", "destination", "mint")] == names[:4])
    sent = amount(info["tokenAmount"])
    require(sent > 0)
    fee = meta["fee"]
    require(type(fee) is int and fee > 0)
    before, after = meta["preBalances"], meta["postBalances"]
    require(len(before) == len(after) == len(names))
    require(all(type(n) is int and 0 <= n < 2**64 for n in before + after))
    require([a-b for a, b in zip(before, after)] == [fee, 0, 0, 0, 0, 0])

    def balances(rows):
        result = {}
        for row in rows:
            i = row["accountIndex"]
            require(type(i) is int and i in (1, 2) and i not in result)
            require(row["owner"] == {1: "payer", 2: "payee"}[i])
            require(row["programId"] == "token" and row["mint"] == "asset")
            result[i] = amount(row["uiTokenAmount"])
        require(len(result) == 2)
        return result

    pre, post = balances(meta["preTokenBalances"]), balances(meta["postTokenBalances"])
    require(pre[1] - post[1] == sent == post[2] - pre[2])
    return {"label": "DEMO ONLY", "path": "0.0", "raw": str(sent), "feeLamports": fee}


class Transfer(unittest.TestCase):
    def setUp(self):
        path = Path(__file__).resolve().parents[1] / "fixtures" / "transfer.json"
        self.sample = json.loads(path.read_text(encoding="utf-8"))

    def test_reordered_balances_and_large_amount(self):
        self.assertEqual(reconcile(self.sample), {"label": "DEMO ONLY", "path": "0.0",
                         "raw": "9007199254740993", "feeLamports": 5000})

    def test_reject_inconsistent_evidence(self):
        meta = "result.meta."
        dest = meta + "postTokenBalances.0."
        inner = meta + "innerInstructions.0."
        for path, value in [
            ("status.confirmationStatus", "confirmed"), ("result.version", 1),
            ("result.transaction.message.accountKeys.0.signer", False),
            (meta+"err", "failed"), (meta+"fee", 1), (dest+"owner", "other"),
            (dest+"mint", "other"), (dest+"accountIndex", 1),
            (dest+"uiTokenAmount.amount", "9007199254740996"),
            (inner+"index", 1), (inner+"instructions.0.programId", "unknown"),
            (inner+"instructions.0.parsed.info.destination", "vault"),
            (meta+"innerInstructions", []), (meta+"preTokenBalances", [])]:
            with self.subTest(path=path):
                obj = json.loads(json.dumps(self.sample))
                current = obj
                *keys, field = path.split(".")
                for key in keys:
                    current = current[int(key) if key.isdigit() else key]
                current[field] = value
                with self.assertRaises(ValueError):
                    reconcile(obj)


if __name__ == "__main__":
    unittest.main()
