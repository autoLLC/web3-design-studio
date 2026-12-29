# Reconcile a published round from both ends

Start with the exact public claim. “The fund collected 900 units” and “participants received 900 units” require different evidence. Trace the source forward and the destination backward independently. Require compatible asset, period, program, instruction path and account authority before joining them. Use the partial statement supported by both.

## Worked ledger with a carry

All amounts below are fictional integer base units of one asset. Opening carry is 100. A verified incoming collection adds 900. The vault pays an authorized expense of 40 and moves 800 into a distributor it controls. The vault ends at 160. The distributor begins empty and records two settled debits, 300 and 200. Beneficiaries receive 297 and 198 because five units are withheld. A proposed third payment of 300 has no settled receipt.

| Check | Equation | What it establishes |
|---|---|---|
| Vault | 100 + 900 = 40 + 800 + 160 | The 800 moved between accounts |
| Distributor | 800 = 300 + 200 + 300 | The last 300 remains in inventory |
| Recipients | 500 = 297 + 198 + 5 | Verified net delivery is 495 |
| Combined scope | 1,000 = 40 + 495 + 5 + 460 | Internal forwarding cancels |

Do not count the unresolved 300 twice as inventory and payment. Do not add network fees denominated in a second asset to this equation. For the next round carry only the amount the policy actually releases. If 300 remains reserved, disclose it separately from freely allocable funds.

## Work backward from the receipt

1. Freeze the proposed round boundary, eligibility rule, snapshot identity and rounding policy. For each beneficiary resolve the qualifying owner at the event, including a changed or subsequently closed token account. Distinguish payout addresses from intermediaries.
2. Confirm finality and execution, then identify the exact instruction and its net account effects. Keep transfer withholding separate from operational expense. Match an outgoing leg to its corresponding incoming observation. Two observers of the same instruction do not make two receipts.
3. Reconcile the complete account set including opening and closing balances. A perfectly balanced ledger can conceal payment to the wrong owner. Rotate one destination in the fixture while preserving every amount. The accounting should balance while the eligibility check rejects the payment.
4. Reconcile partial rounds per row. If the final transaction becomes available, update its row once and recompute balances at the new boundary. Never combine a later receipt with an earlier balance snapshot. For unresolved history, show verified subtotal and coverage, without a complete percentage.

## UI acceptance

Render “495 received across two verified payments” with the unit, source, cutoff and access to the two receipts. Display “300 awaiting verification” separately. Withhold a progress denominator unless the allocation basis and gross versus net treatment are documented. Open the incomplete row on a narrow signed-out screen. It must expose the missing observation and safe refresh without inviting another payment.

The [round regression](../scripts/test_round.py) checks this controlled arithmetic and beneficiary exception. It assumes matched records, one transfer per recipient and no asset conversion. Real distributions also require historical transaction verification.
