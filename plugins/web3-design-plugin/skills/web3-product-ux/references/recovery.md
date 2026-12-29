# Wallet review and recovery

## Review packet

Show the human outcome before technical detail. Put the account and network, precise asset identity, input, destination, expected change, binding limits, network and application costs, fee payer, expiry and irreversible consequences together. Expand to full identifiers and the exact program or spender. For a delegation also show allowance, duration, who can exercise it, revocation path and whether revocation itself costs a fee. Offer the narrowest practical scope.

Keep approval and execution visibly separate where the protocol requires both. Explain message signing independently, including origin, purpose and expiry. Never render a browser imitation of the wallet's own security interface. Verify the actual request still matches the review. Unexpected permissions, recipients or simulation errors invalidate it.

| Event | Visible response | Next action |
|---|---|---|
| No wallet or blocked connection | Keep public data visible | Show supported access options on request |
| Wrong account, network or changed asset | Identify the mismatch | Invalidate quote and authorization before starting a fresh review |
| Amount exceeds available balance | Show spendable units and required costs | Preserve input, recalculate max after fees and reserve |
| Quote expired or simulation failed | Explain what changed | Refresh or revise the draft, never reuse stale consent |
| Declined before submission | Confirm no submission occurred only when known | Return to draft without reopening wallet |
| Signed or broadcast outcome unknown | Keep operation identity and time visible | Look up original status, block repeated submission |
| Submitted or confirmed | Show the actual confidence level | Continue status checks and offer receipt link |
| Explicit execution failure | Distinguish rejected action from any cost incurred | Inspect error, confirm outcome and prepare new review if appropriate |
| Finalized and reconciled | Show verified amount, owner and source | Open receipt, announce once, preserve history |

## Interruption test

Begin review A. Change the account before signing. A previous quote should do nothing. Begin review B and double tap confirm. Exactly one request may leave the client. Simulate losing the response, then restart. Recover by operation ID independently of the current wallet. Keep B bound to its original account. Ignore old notifications for A. Reconcile B before offering a retry.

The [offline model](../scripts/wallet.mjs) exercises event ordering. A real service needs durable intent IDs, atomic deduplication, authorization checks, a validated source of status and independent receipt reconciliation. The model's event flags are trusted fixtures only. A user-controlled browser event cannot settle a payment.
