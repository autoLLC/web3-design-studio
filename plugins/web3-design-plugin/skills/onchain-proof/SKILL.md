---
name: onchain-proof
description: "Design accurate labels, receipts, asset histories and settlement displays for Web3 interfaces. Check the evidence behind displayed states when requested."
---

# Make a claim inspectable

For a new website or full redesign, apply the [required website direction](../web3-design-director/SKILL.md) before using this specialty. For a focused request stay within that request.

**Before displaying a total**, validate every identity field including precision, even when the input looks normalized. Require a nonempty canonical transaction and instruction path. Group by network, transaction and path. Collapse exact duplicates only. If the same key carries different facts at the same observation boundary, show the result as unresolved and reconcile against the authoritative source. Never let row order decide which observation wins. Test a missing path and a conflicting duplicate against the rendered interface as well as the parser.

Work read-only with authorized public or explicitly supplied data. Do not connect a wallet, sign, move assets, use secrets or ask for recovery material. Keep audit-only work read-only. No trusted provider available means evidence missing. A demo cannot fill the gap.

## Define the test before looking at totals

1. Write the proposed sentence in ordinary language. Name the network, program or contract, mint, units, beneficiary, period, inclusion rule, expected instruction and required finality. Separate token accounts from their beneficial owners. Check the exact deployment against the project's first-party evidence. A ticker or logo is ambiguous.
2. Choose the evidence boundary. **Proposed → configured → accrued → collected → allocated → submitted → settled → net received** are separate facts. A swap and a burn each require another check. Keep operator discretion visible. Use [claims and accounting](references/ledger.md) for distribution, Pump, market and lock cases.
3. Resolve one event completely before aggregation. Verify success, decoded action, instruction path, actor permissions and reconciled account changes. For Solana use [transaction review](references/solana.md). For other chains use their canonical receipts, asset semantics and finality policy. Stop at the strongest supported statement when data is incomplete.
4. Normalize amounts in integer base units. Keep decimal precision and token identity beside every value. Deduplicate event paths across sources. Never add upstream collections to downstream payments. Preserve multiple independent instructions in one transaction.
5. Let a signed-out visitor open a total, see which records qualify and why, inspect the exact receipt and return to the same selection. Include source, units, as-of time and finality. Put estimates and pending actions outside the settled total. Distinguish zero eligible records, unavailable data, partial coverage, stale snapshots and failed execution.
6. Test a positive case and an intentional failure from record through rendering. Switch mint while the previous response is delayed. Exercise missing sources, duplicate observations, unknown owners, same-ticker collisions, wrong destinations and account changes. Report evidence gaps without upgrading a status.

## Protect the claim

Verify the market, program, asset and observation time. A curve and its later pool can have different addresses and different data windows. Keep observations separate. Trace displayed amounts back to qualifying transfers and reconcile totals in base units. A configured fee, accrued liability, distribution and amount received are different states. Resolve conflicts before showing a total. Keep an unknown value distinct from zero. The optional [aggregation helper](scripts/receipts.py) accepts a user-supplied normalized test batch and cannot establish provenance.
