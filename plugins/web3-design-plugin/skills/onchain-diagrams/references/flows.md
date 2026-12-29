# Four patterns to adapt

## One denominator, one period

Record opening funds and verified inflows. Deduct expenses and transfers exactly once. Account for ending balances. In a Sankey, link widths represent the same number of base units per pixel throughout. If a small stream is hard to see, give it a callout or detail table instead of an inaccurate minimum width. Show residual rounding as its own destination.

Example in fictional units. Available 120 = sent 90 + operating costs 5 + carry 25. Sent 90 = net to recipients 88 + withheld 2. The equivalent final breakdown is 88 + 2 + 5 + 25. Never display 120 plus the 90 intermediate transfer as total activity. See the [worked illustration](../assets/allocation.html).

Use a separate diagram for conversion. A swap of asset A for asset B breaks the single-asset scale. End the first flow at the exchange and start the next at the confirmed receipt. Label quantities, quote time, costs and actual outcome independently. A later burn requires separate evidence.

## A wallet sequence

1. Visitor inspects a quote and minimum output.
2. Service returns an expiring intent. A changed limit sends the visitor back to review.
3. Wallet shows the actual request. Refusal known to precede broadcast returns to editing.
4. Network receives a submitted transaction. If status is unknown, inspect the original ID.
5. Read service reconciles the beneficiary's net credit at the required finality.
6. Visitor opens a receipt or sees the specific unresolved step.

Show the failure branch adjacent to the actor capable of resolving it. A service request arrow should not double as a value-transfer arrow.

## State machine for a round

Make transitions explicit as event, precondition and visible result. A snapshot becoming immutable can open eligibility review. A subsequent operator submission changes status to pending. A partial settlement keeps unpaid rows visible. A confirmed payment increments its row once. An unresolved receipt remains under review until checked. Only reconciled totals close the round. Draw a return to a later round only when the carry rule actually exists.

## Responsibility map

Give visitor, wallet, operator, contract and verifier separate lanes as needed. Label who sets rules, who can intervene, which steps need a person and which evidence is public. Use text alongside line style to distinguish intention from observed action. For bridges, keep origin settlement, relay and destination receipt in separate lanes. An origin confirmation cannot certify arrival.
