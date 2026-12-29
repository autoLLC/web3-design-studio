# One distribution round in an isolated harness

The exercise is a fictional program with an immutable allocation, a dedicated vault and one receipt marker per beneficiary. It uses a single token program, an ordinary asset and no transfer extensions. All identities are local fixtures. When a real design supports fees, delegates, multiple claims or changed authorities, write a separate transition for each permission and effect.

## Decide what a repeat means

The uniqueness key combines the program, round and beneficiary. The round stores its asset, token program, vault and permitted allocation. Verify the canonical derived accounts from the reviewed schema using the installed framework. Check the program owning each state account, the token program owning token accounts, and the authority controlling their balances as separate facts. Validate the expected signer for the business rule. A permissionless delivery may allow anyone to pay the network fee, but the caller still cannot choose an arbitrary recipient or amount.

Begin with 1,200 raw units in the vault, 14 in the recipient account, a fixed allocation of 125 and no marker. Require an active round and matching allocation, exact source and destination, a permitted authority and compatible mint precision. Verify the token transfer through the appropriate checked instruction. Persist the marker and round accounting within the same atomic business transition. After success expect 1,075 in the vault, 139 at the recipient, 125 newly distributed and one permanent receipt for that scope. A separate network fee is an independent native-asset movement.

## Build the smallest meaningful test

- In the project's instruction harness, create only the accounts needed for this transition. Use captured synthetic state layouts and an explicit clock. Read raw state before and after. In an Anchor project validate the account constraints and handler together. For lower-level programs exercise explicit data parsing and every distinct authorization branch. Match instruction bytes with the actual generated client.
- Run a second delivery with the same business identity and a different transport ID. Expect either the defined already-complete result or a business rejection with no second debit. Test a second legitimate beneficiary to catch an overly broad global lock. Race two requests in the isolated integration runner and count committed effects.
- Change one fixture property at a time. Use a wrong owner, stale round, frozen destination, unexpected program, missing signer, incompatible layout and insufficient vault balance. Compare business state to the original snapshot. Distinguish runtime fees from program accounting. Check a downstream transfer rejection after the program has performed preliminary work.
- Test closing and reopening a round against the stated retention rule. Removing the only settlement marker can make an old entitlement appear unused. Keep a durable record or terminal state. Exercise migration with an existing settled round before enabling a new schema.

## Escalate only for the missing fidelity

Use an in-process harness such as LiteSVM for repeated state transitions, or a focused instruction runner such as Mollusk when fixtures can model the environment. For multi-program execution and generated-client integration, use the project's local runtime with remote fetching disabled. Verify fixture provenance, cluster and wallet isolation before exercising any test. If a runtime cannot model a required feature, report that specific gap.

A successful emitted event alone can accompany an unverified recipient or a failed enclosing transaction. Decode the transaction outcome and reconcile the marker and deltas. Supply expected and observed state, the earliest mismatch, runtime coverage and unsupported extensions. This playbook does not implement or certify a deployed program.
