"""Read a normalized local CSV. No remote reads or writes."""
from collections import Counter
import argparse
import csv
import json
from pathlib import Path
import re
import sys

FIELDS = "network mint transaction path address elapsed_ms side status relationship amount_raw".split()
FIXTURE = Path(__file__).resolve().parents[1] / "fixtures" / "buyers.csv"


def require(ok, field):
    if not ok:
        raise ValueError("Invalid " + field)


def parse(stream):
    reader = csv.DictReader(stream, strict=True)
    require(reader.fieldnames == FIELDS, "header")
    return list(reader)


def analyze(rows, end_ms, min_raw):
    require(type(end_ms) is int and end_ms > 300000, "end_ms")
    require(type(min_raw) is int and min_raw > 0, "min_raw")
    seen, owners, first = {}, {}, {}
    omitted = Counter()
    identity = None
    for i, row in enumerate(rows, 2):
        require(set(row) == set(FIELDS) and all(type(v) is str for v in row.values()), f"row {i}")
        for field in ("network", "mint", "transaction", "address"):
            require(re.fullmatch("[A-Za-z0-9_-]{1,128}", row[field]), field)
        require(re.fullmatch(r"(0|[1-9][0-9]{0,5})(\.(0|[1-9][0-9]{0,5}))?", row["path"]), "path")
        pair = row["network"], row["mint"]
        if identity is None:
            identity = pair
        require(identity == pair, "mixed asset or network")
        for field in ("elapsed_ms", "amount_raw"):
            require(re.fullmatch("0|[1-9][0-9]{0,39}", row[field]), field)
        t, amount = int(row["elapsed_ms"]), int(row["amount_raw"])
        require(row["side"] in ("buy", "sell"), "side")
        require(row["status"] in ("failed", "pending", "confirmed", "finalized"), "status")
        user, rel = row["address"], row["relationship"]
        require(rel in ("linked", "unknown", "outside"), "relationship")
        require(owners.setdefault(user, rel) == rel, "conflicting relationship")
        event = row["transaction"], row["path"]
        if event in seen:
            require(seen[event] == row, "conflicting event")
            omitted["duplicate"] += 1
            continue
        seen[event] = row
        if t >= end_ms:
            omitted["outside_window"] += 1
        elif row["status"] != "finalized":
            omitted["unsettled"] += 1
        elif row["side"] != "buy":
            omitted["sell"] += 1
        elif rel != "outside":
            omitted[rel] += 1
        elif amount < min_raw:
            omitted["below_minimum"] += 1
        else:
            first[user] = min(first.get(user, t), t)
    if identity is None:
        return {"state": "no observations", "count": None}
    edges = [0, 6000, 30000, 300000, end_ms]
    return {"state": "sample", "network": identity[0], "mint": identity[1],
            "metric": "first observed qualifying outside buyer addresses",
            "minimum_raw": str(min_raw), "count": len(first), "excluded": dict(sorted(omitted.items())),
            "windows": [{"from_ms": a, "until_ms_exclusive": b,
                         "addresses": sum(a <= t < b for t in first.values())}
                        for a, b in zip(edges, edges[1:])]}


def main():
    arg = argparse.ArgumentParser(description=__doc__)
    arg.add_argument("file", nargs="?", type=Path, default=FIXTURE)
    arg.add_argument("--end-ms", type=int, required=True)
    arg.add_argument("--min-raw", type=int, default=1)
    options = arg.parse_args()
    try:
        with options.file.open(encoding="utf-8-sig", newline="") as stream:
            result = analyze(parse(stream), options.end_ms, options.min_raw)
    except (OSError, csv.Error, ValueError) as exc:
        print("Input unavailable or invalid. Check the schema and conflicts. " +
              type(exc).__name__, file=sys.stderr)
        return 2
    if options.file.resolve() == FIXTURE.resolve():
        result["label"] = "DEMO ONLY"
    print(json.dumps(result, indent=2))
    return 0 if result["state"] == "sample" else 3


if __name__ == "__main__":
    sys.exit(main())
