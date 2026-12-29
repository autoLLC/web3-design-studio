---
name: onchain-diagrams
description: "Explain a Web3 mechanism, fee split, swap, payout, staking cycle, bridge, approval or wallet lifecycle with an accurate diagram. Choose a process, sequence, state machine, swimlane or measured flow and reconcile all quantities."
---

# Draw the claim, then the picture

For a new website or full redesign, apply the [required website direction](../web3-design-director/SKILL.md) before using this specialty. For a focused request stay within that request.

Ask what one question the graphic must answer. An explanation of a proposed policy should be labeled as proposed. An account of funds received needs verified evidence. Preserve the user's approved terminology and scope. A diagram requires no wallet.

## Decision table

For bridges, separate the source transfer, relay and destination settlement. Show unknown observation, retry and failure paths. A completed source step cannot stand in for destination arrival.

| Question | Form | Critical distinction |
|---|---|---|
| Where does each unit end up? | Sankey or proportional ledger | One asset and time basis, reconciled costs and remainder |
| What happens next? | Process | Unweighted links when amounts are missing |
| Who has to act? | Swimlanes | Explicit operator steps and points of intervention |
| What does the wallet sign? | Sequence | User intent, wallet, service, program and evidence |
| When is a retry safe? | State machine | Guard, action, failure and unresolved branches |
| What feeds the next round? | Loop only if a real state variable returns | Label the variable, condition, timing and authority |

1. List actors, asset identifiers, event IDs, stage, time boundary, action and evidence for each edge. Label automation only if enforced by the protocol. Use onchain-proof for a disputed claim.
2. Use [flow checks](references/flows.md) before drawing. When available, invoke diagram-design for the chosen type's layout, brand setup, connector and export checks. Without it, use the standalone patterns below.
3. Start with a static complete figure. Give every actor a readable name, every transfer a direction and every material amount a unit. Route arrows around labels. Reserve a second accent for exception or pending states. If a novice cannot follow the primary path, split into a summary and a detail diagram.
4. Add a short text summary, exact values or an ordered transcript, source links and as-of time where applicable. Keep examples visibly fictional. Use a single-column alternate layout where narrow labels would collide. For animated diagrams, show the full information at rest and under reduced motion. A reveal may explain order but cannot imply settlement.
5. Compare the final export with source records. Check labels, endpoints, branch conditions, conserved amounts, rounding, contrast, focus and reading order on narrow and wide screens. Include any unverified assumption in the caption.

Provide a textual equivalent for each quantitative diagram. Reconcile the exact units before encoding width.
