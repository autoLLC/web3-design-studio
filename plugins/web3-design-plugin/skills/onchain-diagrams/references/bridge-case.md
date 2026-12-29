# Draw a bridge without implying arrival

The question is whether a visitor can tell who can intervene if an origin transaction settles but the destination has not credited the recipient. Begin with a state diagram or actor sequence. A single proportionally weighted arrow is misleading across different asset identities or unknown exchange terms.

## Model events and guards

| From | Observation and guard | To | Visible action |
|---|---|---|---|
| Review | Origin submission acknowledged for this intent | Origin pending | Track original ID |
| Origin pending | Required source finality and checked debit | Awaiting relay | View source evidence |
| Origin pending | Status unavailable | Investigating origin | Refresh status |
| Investigating origin | Matching source settlement resolved | Awaiting relay | Preserve original tracking ID |
| Awaiting relay | Verified message accepted by the destination mechanism | Destination pending | Inspect message identity |
| Destination pending | Final destination receipt, correct asset, recipient and net credit | Delivered | Open both receipts |
| Destination pending | Unresolved status or conflicting account change | Investigating destination | Preserve evidence and seek review |
| Investigating destination | Reconciled recipient credit | Delivered | Show corrected observation time |

Draw failure or refund paths only when supported by the actual mechanism. A timeout may change what the interface displays without changing the chain state. An operator contact is a support action and must never look like an automated refund.

## Compose the static figure

Group the origin states above the relay boundary and destination states below it. Put the evidence for each boundary next to the transition that uses it. Show the visitor, origin verifier, relay and destination verifier as separate roles when the reader needs responsibility more than state detail. Keep the complete state table adjacent to the graphic. On narrow layouts replace crossed return arrows with numbered continuation labels and readable branch text.

Consider a fictional quote for 100 units of A and an estimate of 96 units of B. Show the verified source debit in A and the quote in B on distinct lines. Only after verifying the destination credit should the received amount appear. If it is 95 B, identify the documented reason for any difference and flag an unresolved discrepancy. Never calculate an alleged fee by subtracting amounts of different assets. Preserve any native transaction costs separately.

For animation, begin from a complete static model. Reveal the source observation, pause at the guard and show the destination only for an example with verified arrival. Reduced motion and a still export must preserve the unresolved branch. Keep a legend for observed, intended and unknown edges using wording or line patterns in addition to color.

## Try to disprove the figure

Cover the destination receipt and ask whether the remaining figure appears to promise arrival. Replace the destination with a same-symbol asset and confirm that the delivered edge becomes unavailable. Inspect arrowheads and text at export size, then read the adjacent transcript without the graphic. It must communicate the same conditions and explain where to check next. This illustrative machine omits protocol-specific time locks, disputes, refunds and partial fills. Add only those supported by the approved mechanism.
