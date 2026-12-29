# A deliberately imperfect batch

[Open the ten fictional records](../fixtures/receipts.json). The synthetic asset INK-A uses six decimals. Keep **DEMO ONLY** in the total, detail, screenshots and exports. This exercise tests display aggregation after normalization. It does not read RPC data, decode instructions, authenticate records or reconcile real balances.

Run `python -B scripts/receipts.py` from the skill folder or supply a path to an edited local copy. The strict schema accepts only the shown keys, simple identifiers, canonical nonnegative instruction indices, unsigned base-unit strings and 0–18 demo decimals. Each row represents one transfer's net amount. Upstream work must already have resolved identity and owner. Conflicting observations of the same path invalidate the batch.

| Input change | Expected output |
|---|---|
| Original | Paths 2.0 and 2.1 of example-01. 1,250,000 + 250,000 gives 1.50 INK |
| Reverse rows | Same result, with the same exclusions |
| Change the 2.1 raw value to "750000" | 2.00 INK |
| Change target to an absent beneficiary | 0.00 INK with the empty explanation |
| Replace events with null | Unavailable, no numeric amount, exit 3 |
| Change only one copy of duplicate 2.0 | Invalid batch, exit 2 |

Connect a separate fixture adapter only in a local test build. Test that two rows are individually inspectable even though they share a transaction. Never fabricate an explorer URL for this sample. The [test script](../scripts/test_receipts.py) checks the math. Verify rendering and navigation separately.
