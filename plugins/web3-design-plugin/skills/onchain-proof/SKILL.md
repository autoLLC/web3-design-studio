---
name: onchain-proof
description: "Verify on-chain claims, payouts, burns, fees, rewards, locks, balances and receipts. Trace raw public evidence to what the interface can honestly display. Use for audits, protocol status, stale-data handling or demo receipt tests."
---

# Make a claim inspectable

**Before displaying a total**, validate every identity field including precision, even when the input looks normalized. Require a nonempty canonical transaction and instruction path. Group by network, transaction and path. Collapse exact duplicates only. If the same key carries different facts at the same observation boundary, show the result as unresolved and reconcile against the authoritative source. Never let row order decide which observation wins. Test a missing path and a conflicting duplicate against the rendered interface as well as the parser.


Work read-only with authorized public or explicitly supplied data. Do not connect a wallet, sign, move assets, use secrets or ask for recovery material. Keep audit-only work read-only. No trusted provider available means evidence missing. A demo cannot fill the gap.

## Define the test before looking at totals

1. Write the proposed sentence in ordinary language. Name the network, program or contract, mint, units, beneficiary, period, inclusion rule, expected instruction and required finality. Separate token accounts from their beneficial owners. Check the exact deployment against the project's first-party evidence. A ticker or logo is ambiguous.
2. Choose the evidence boundary. **Proposed → configured → accrued → collected → allocated → submitted → settled → net received** are separate facts. A swap and a burn each require another check. Keep operator discretion visible. Use [claims and accounting](references/ledger.md) for distribution, Pump, market and lock cases.
3. Resolve one event completely before aggregation. Verify success, decoded action, instruction path, actor permissions and reconciled account changes. For Solana use [transaction review](references/solana.md). For other chains use their canonical receipts, asset semantics and finality policy. Stop at the strongest supported statement when data is incomplete.
4. Normalize amounts in integer base units. Keep decimal precision and token identity beside every value. Deduplicate event paths across sources. Never add upstream collections to downstream payments. Preserve multiple independent instructions in one transaction.
5. Let a signed-out visitor open a total, see which records qualify and why, inspect the exact receipt and return to the same selection. Include source, units, as-of time and finality. Put estimates and pending actions outside the settled total. Distinguish zero eligible records, unavailable data, partial coverage, stale snapshots and failed execution.
6. Test a positive case and an intentional failure from record through rendering. Switch mint while the previous response is delayed. Exercise missing sources, duplicate observations, unknown owners, same-ticker collisions, wrong destinations and account changes. Report evidence gaps without upgrading a status.

## Practice offline

For disputed distributions, follow [the worked round](references/round-case.md) and run `python -B scripts/test_round.py` here. For a migrating curve, incorrect pool, address action or reward mode use [the market case](references/market-case.md).

Use [the exercise](references/exercise.md) to test signed-out history and integer totals. From this skill directory run:

```sh
python -B scripts/receipts.py
python -B scripts/test_receipts.py
```

These standard-library Python 3.9+ scripts work only on synthetic normalized input. They cannot authenticate a transaction. Do not ship training rows to a live screen. For implementation details use solana-engineering. For a flow illustration use onchain-diagrams.

Before trusting normalized events, run [the transfer regression](scripts/test_transfer.py) with `python -B scripts/test_transfer.py`. It cross-checks [one synthetic parsed response](fixtures/transfer.json) with a fixed signer, an inner checked transfer at path 0.0, reordered balance rows and an independent native fee. It tests amounts beyond JavaScript's safe integer range. Treat mismatches and malformed input as unresolved. This narrowly scoped exercise assumes one legacy transaction, one fee payer and no token extensions. It cannot establish network provenance, validate signatures, decode arbitrary programs or verify a live payment.
