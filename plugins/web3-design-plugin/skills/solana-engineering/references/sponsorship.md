# Sponsored transactions and uncertain outcomes

Separate the user's authorization, fee payer's permission, provider relay and chain result. An application may cover network fees while the user still spends a token or funds account creation. Describe each cost in its own unit and identify who bears it. A subsidized transaction can still have a material user cost.

## Write the sponsorship contract first

Define the exact network, operation family, program and instructions, permitted accounts, destination rule, maximum user debit, minimum output where relevant, permitted fee payer, subsidy ceiling, lifetime and replay scope. Build a reviewed digest or immutable record through the application's established libraries. Show the same resolved effects to the visitor. Check that an optional compute adjustment, account creation or extra instruction is inside that contract. Reject unresolved lookups and unsupported instructions before requesting any signer action.

Keep server-side signing behind the maintained provider integration. Hold only a constrained reference to an approved signing policy in the server environment. Do not relay arbitrary client bytes to a signing provider. Bind quota and permission to a verified actor and independently resolved operation. Reject a request whose recipient, program, fee payer or amount changed after the review. If a sponsor declines, offer an explanation. Switching costs to the user is a different transaction that requires explicit review.

## Worked failure

A visitor reviews one delivery. The mock relay accepts the packet but the response disappears before the browser records the result. The visitor returns from a mobile handoff twice. A second sponsored send would consume another subsidy and might duplicate the effect.

1. Before leaving the app, preserve a minimal durable operation record with its review identity, scope, lifetime and any known public tracking ID. Never persist secret material or raw authorization tokens in the browser.
2. When the handoff returns, verify it corresponds to the pending operation. Resume status lookup. A missing reply keeps the operation unresolved. A cancellation known to precede any submission may return to editing.
3. Reconcile the original identity against the authoritative history and service record. A provider receipt proves provider acceptance at most. A confirmed transaction may still lack the finality or net credit required by this product. Keep conflicting or partial observations visible.
4. Reconcile the sponsor's booked cost independently. A failed transaction can consume fees. An unused reservation may be released only according to the established accounting rule. Releasing a quota reservation does not establish transaction failure.

## Exercise the boundaries

Use fake provider and wallet adapters. Confirm there is exactly one relay call when the callback repeats, the tab refreshes, the network selection changes or history lookup times out. Reopen tracking without showing one user's records to another. Fail the simulation and check that no signer is contacted. Inject an unexpected cost and require a fresh visible review.

When the application uses a durable lifetime instead of a recent blockhash, derive expiry from that specific mechanism. A local countdown or an unavailable history response cannot prove non-execution. Preserve ambiguity for a manual review when no supported reconciliation path exists. This exercise neither provisions a sponsor nor authorizes spending.
