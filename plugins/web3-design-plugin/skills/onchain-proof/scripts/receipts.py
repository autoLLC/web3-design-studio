"""Offline normalization exercise. No network, transaction decoding or signature checks."""
import json
import re
import sys
from pathlib import Path

LABEL = "DEMO ONLY"
FIELDS = ("network", "asset", "program", "beneficiary", "round", "decimals")
COLUMNS = set(FIELDS) | {"tx", "path", "status", "error", "raw"}
ID = re.compile(r"[A-Za-z0-9_-]{1,96}")
PATH = re.compile(r"(?:0|[1-9][0-9]{0,5})(?:\.(?:0|[1-9][0-9]{0,5}))?")


def check(ok, what):
    if not ok:
        raise ValueError("Invalid " + what)


def scope(row):
    for field in FIELDS[:-1]:
        check(isinstance(row[field], str) and ID.fullmatch(row[field]), field)
    n = row["decimals"]
    check(type(n) is int and 0 <= n <= 18, "demo decimals")


def units(amount, decimals):
    if not decimals:
        return str(amount)
    whole, fraction = divmod(amount, 10 ** decimals)
    tail = str(fraction).zfill(decimals).rstrip("0")
    return f"{whole}.{tail.ljust(min(decimals, 2), '0')}"


def unique_keys(pairs):
    result = dict(pairs)
    check(len(pairs) == len(result), "duplicate JSON key")
    return result


def summarize(batch):
    check(type(batch) is dict and set(batch) == {"label", "target", "events"}
          and batch["label"] == LABEL, "demo batch")
    target, rows = batch["target"], batch["events"]
    check(type(target) is dict and set(target) == set(FIELDS), "target")
    scope(target)
    if rows is None:
        return {"label": LABEL, "state": "unavailable", "raw": None, "display": None}
    check(type(rows) is list, "events")
    seen, excluded, eligible = {}, {}, []
    total = 0
    for row in rows:
        check(type(row) is dict and set(row) == COLUMNS, "event shape")
        scope(row)
        check(isinstance(row["tx"], str) and ID.fullmatch(row["tx"]), "tx")
        check(isinstance(row["path"], str) and PATH.fullmatch(row["path"]), "instruction path")
        check(row["status"] in ("finalized", "confirmed", "processed", "failed"), "status")
        err = row["error"]
        check(err is None or (isinstance(err, str) and 0 < len(err) <= 100), "error")
        raw = row["raw"]
        check(isinstance(raw, str) and re.fullmatch(r"(?:0|[1-9][0-9]{0,19})", raw)
              and int(raw) < 2**64, "unsigned base units")
        key = row["network"], row["tx"], row["path"]
        if key in seen:
            check(row == seen[key], "conflicting observations of one instruction")
            reason = "duplicate"
        else:
            seen[key] = row
            reason = next((field for field in FIELDS if row[field] != target[field]), None)
            if not reason and (err is not None or row["status"] != "finalized"):
                reason = "error" if err is not None else "status"
            if not reason and raw == "0":
                reason = "no transfer"
        if reason:
            excluded[reason] = excluded.get(reason, 0) + 1
        else:
            total += int(raw)
            eligible.append({"tx": row["tx"], "path": row["path"], "raw": raw})
    return {"label": LABEL, "state": "available", "target": target, "raw": str(total),
            "display": units(total, target["decimals"]), "excluded": dict(sorted(excluded.items())),
            "included": sorted(eligible, key=lambda e: (e["tx"], e["path"]))}


def main():
    if len(sys.argv) > 2:
        print("Usage: python -B scripts/receipts.py [batch.json]", file=sys.stderr)
        return 2
    src = (Path(sys.argv[1]) if len(sys.argv) == 2 else
           Path(__file__).resolve().parents[1] / "fixtures" / "receipts.json")
    try:
        result = summarize(json.loads(src.read_text(encoding="utf-8"), object_pairs_hook=unique_keys))
    except (ValueError, OSError, RecursionError) as e:
        print(json.dumps({"label": LABEL, "state": "invalid", "error": type(e).__name__}))
        return 2
    print(json.dumps(result, indent=2))
    return 0 if result["state"] == "available" else 3


if __name__ == "__main__":
    sys.exit(main())
