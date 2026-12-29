# Count first observed outside buyer addresses

Run from this skill directory with Python 3.9+ using the standard library. No network. The [fictional CSV](../fixtures/buyers.csv) contains no real account identifiers.

```sh
python -B scripts/cohorts.py --end-ms 600000
python -B scripts/test_cohorts.py
```

For an approved normalized local export, supply a CSV path plus an exclusive cutoff in elapsed milliseconds greater than 300000. Set `--min-raw` in acquired token base units if a declared dust filter is appropriate. Keep this threshold identical for comparisons of the same asset. Across mints normalize economic thresholds upstream.

Use the exact header and order from the fixture. One market buy or sell per row after collapsing internal route legs. One network and mint per file. Normalize identifiers consistently, preserve case and map the actual owner to a private stable alias. Group aliases only with explicit evidence. For a routed order choose one canonical transaction and top-level instruction index or outer.inner path. Reconcile conflicting observations before running. Event IDs with differing data stop the calculation.

- `elapsed_ms` is a nonnegative integer relative to a single verified creation instant. Use comparable time precision. Exclude prelaunch rows and record missing timestamps. Never guess timestamps from row order.
- `side` is buy or sell. `status` is finalized, confirmed, pending or failed. Only finalized buys count. `relationship` is outside, linked or unknown, held consistent per owner across the snapshot. Set unknown when attribution is incomplete. `amount_raw` is an unsigned integer. No price conversion is performed.
- Every eligible address enters once at its earliest qualifying event. Bins in seconds are [0,6), [6,30), [30,300), [300,end). Counts are per bin. Exclusions count rows by first failed rule. Later qualifying buys by an existing address do not increase address counts.
- The sample yields one address in each bin. A header-only file produces no count and exit 3. Invalid inputs produce exit 2. Zero eligible addresses in a nonempty sample is distinct from an unavailable sample.

The script cannot establish outsider status, completeness, chronology before the sample, independent people or demand. Report the venues, time bounds, filters, denominator, source gaps and an alternative explanation beside any result.
