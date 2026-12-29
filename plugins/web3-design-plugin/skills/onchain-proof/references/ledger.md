# Reconcile the right asset at the right boundary

A configuration describes what should happen. Record its active slot or time range and the authority able to change it. For each claim keep a row with source, rule version, actor, observed event, asset, raw amount, counterparty, finality and caveat.

| Claim | Sufficient direction for investigation | Typical false positive |
|---|---|---|
| Split configured | Active decoded settings, exact recipients, shares and authority | A proposal |
| Fees accrued | Attributable entitlement in a defined interval | Trading volume times a guessed rate |
| Collected | Successful collection action and net inflow to the fee owner | A dashboard balance |
| Distributed | Distinct settled debits and intended recipients | A transfer into an operator wallet |
| Received | Actual net credit to the intended owner's correct asset | A gross send or intermediary deposit |
| Purchased | Exact input spent, asset received, route and costs | Funds reserved for future buying |
| Burned | Successful burn action and reconciled token supply reduction | Treasury or inaccessible-looking address |
| Locked | Correct lock account, held amount, denominator, release schedule and authorities | A transfer to an account named lock |

## A conservation check

Freeze eligibility, rule version, denominator and time boundary per distribution. Store each disbursement once. Track partial settlements and rejected or unclaimed rows. A new configuration cannot rewrite the history of an older round. For charity or sponsorship, independently establish beneficiary identity and avoid implying endorsement.

## Pump and market checks

Open the [current public program documentation](https://github.com/pump-fun/pump-public-docs) and applicable IDLs before identifying a mode. Distinguish ordinary creator fees, fee sharing, native holder rewards and a separately operated distribution. A native platform-paid mode should describe eligibility and observed receipts. Only present a claim control for a verified user-callable action with a working review path.

Read the actual curve state. Show curve complete, migration pending and verified pool separately. Check the correct pool derivation, program, base and quote mints and liquidity before linking. Never infer migration from a price threshold. Keep token locks separate from locked liquidity positions.

Attach network, mint, pool, quote, sampling window, observation time and source to each chart. Liquidity, market capitalization, fully diluted value, trade volume, fee income and net proceeds measure different things. If circulating supply is unknown, leave that derived metric unavailable. Never bridge a missing price interval with fabricated ticks.
