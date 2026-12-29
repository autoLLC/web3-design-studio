# Rehearse costly failures before polishing the wallet flow

Use synthetic scenarios in an isolated environment. The [offline model](../scripts/wallet.mjs) illustrates state transitions for one immutable intent. The following exercises add the responsibilities of the host application, backend and verifier. A simulated result never belongs on a live proof surface.

## 1. Quote changed while the visitor read the terms

A visitor enters 25 units. The first quote indicates 49.8 expected and 49.3 minimum output. The provider returns a new route with 49.9 expected, 48.7 minimum and a changed fee payer. A brighter expected value would hide two material differences.

Freeze the reviewed version. Present the changed minimum and payer together, showing old and new values with asset identities. Explain that the old quote expired. Offer a refreshed review. Do not retain the earlier consent. If only the fee payer changed, the same rule applies. Recheck expiry, active signer, network, asset, route, recipients, fees and permission scope at the point of dispatch. If the actual request differs, invalidate and return to review.

**Exercise.** Delay a quote response, switch the source asset and restore the original asset. A matching symbol or pair is insufficient to accept the response. Verify the revision. Try confirming during the change with Enter and a pointer. Count wallet requests. An invalidated review must produce zero. After a separate valid review, two quick activations should produce one.

## 2. The wallet opens and the browser loses its state

Before invoking the wallet, persist a minimal opaque operation reference in an appropriate authorized context. Associate it with the authenticated owner, reviewed version, network and current phase on the server where applicable. Avoid putting secrets, signed payloads or account details into return URLs or logs. Keep the original attempt discoverable from history even if the visitor dismisses the status screen.

On return identify the original operation through a validated callback or a fresh authenticated lookup. Treat return parameters as untrusted hints. A route that says success does not establish settlement. If the account has changed, separate the new workspace from the previous attempt and verify access before displaying any details. Bind each callback to the right operation and consume it only as appropriate for the integration.

**Branch by evidence.**

- Explicit refusal with evidence that nothing was sent permits returning to an editable draft. Preserve the input and drop stale terms.
- A request reference without a transaction result means the application is still investigating. Offer a status lookup. Avoid an enabled repeat action.
- A transaction reference allows tracking on its original network. Show the exact confirmation stage. Keep confirmed and reconciled outcomes separate.
- If the network reports a failed transaction, inspect fee effects and partial consequences before describing the result. A failed operation can still incur costs. A verified terminal outcome may allow a fresh review.
- An expired quote after the wallet opened cannot prove that an earlier action never landed. Keep the unresolved attempt until the authoritative source resolves it. A timeout changes the user's message and available help, never the underlying facts.

**Exercise.** Interrupt immediately after wallet invocation, after broadcast but before response, and after confirmation but before account reconciliation. Reopen from history and in another tab. Replay an old callback. Count actual submissions independently from clicks. Verify one operation remains accessible and no automatic retry occurs. The offline model alone cannot prove persistence or server-side duplicate protection.

## 3. Approval succeeded and the follow-up action failed

Design separate entries for the spending permission and intended use. Show the approved asset, spender, limit, network and expiration or lack of expiration. After the second action fails, query the remaining permission. If access is still active, explain that plainly. Offer an inspection route and a separately reviewed revocation where supported. If the permission cannot be checked, say so. Never display “Everything reversed” simply because the final action failed.

**Exercise.** Review a limited approval, interrupt before execution and reopen on a different network. Check that the original permission remains associated with the original network. Simulate a rejected revocation. The prior allowance should remain visible until the verifier establishes a change. For a message-only sign-in flow, omit approval language and explain the origin, purpose and session consequences instead.

## 4. The receipt total disagrees with the account

A transfer screen shows a 100-unit send. The source lost 101 units and the destination gained 98. Do not assign the difference to “fees” by subtraction alone. Inspect actual assets, fee payer, intervening movements, account ownership and the observation boundary. A fee in a different asset belongs on a separate line. An unrelated balance movement within the same window can also distort the comparison.

Keep the source amount, observed recipient delta, separately evidenced costs and unresolved differences visible. Use neutral language such as “Transfer recorded. Destination amount still being checked.” Retain the record link and prohibit a duplicate send through the recovery action. Rehearse a late indexer, an unrelated transfer, a missing destination observation and a corrected snapshot. Confirm that the proof and history surfaces agree after reconciliation.
