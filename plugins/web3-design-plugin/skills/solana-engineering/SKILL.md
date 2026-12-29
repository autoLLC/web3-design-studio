---
name: solana-engineering
description: "Support an explicitly requested Solana interface integration. Map wallet, account, RPC, program and transaction states to the UI. Do not select for a visual site brief just because it names a chain."
---

# Deliver one verified Solana action

For a new website or full redesign, apply the [required website direction](../web3-design-director/SKILL.md) before using this specialty. For a focused request stay within that request.

Start at the requested layer. A read-only review stays read-only. A UI draft can use a labeled adapter. A real integration needs an explicit specification for network, authority, asset, limits, recipients, fees and intended result. Never request key material. No installation, account connection, deployment, spending, authority changes, signatures or submissions follow from invoking this skill. Keep tests isolated, with no real funds. Signing remains under user control.

## Pick the minimum working path

| Need | Study only this reference first | Evidence owed |
|---|---|---|
| Wallets, typed clients, RPC, indexer, frontend | [Data and clients](references/data.md) | Correct owner, exact units, old data cannot overwrite a new selection |
| Compose, simulate, expire or recover a transaction | [Transaction lifecycle](references/transactions.md) | Intent matches reviewed effect, ambiguity blocks retries |
| Programs, assets, authorities, extensions, Pump | [Programs and tokens](references/programs.md) | Approved account transitions and rejected mismatches |
| Regression, infrastructure and release review | [Test matrix](references/testing.md) | Reproduction, isolated success, failure, unchanged state |
| Client migration or version mismatch | [Client interop](references/client-interop.md) | Equivalent decoded effects and a recoverable read path |
| Program state driving a display | [Program rules](references/programs.md) | Resolve per-beneficiary effects and repeat behavior |
| Sponsor, relay, mobile return | [Sponsorship and recovery](references/sponsorship.md) | Explicit payer, bounded costs and a single tracked result |

1. Inspect the target repository, conventions, entry point, package manager, IDL, lockfiles and tests. Record the deployed program version separately from the installed client. Verify live API shapes against the relevant primary documentation and installed declarations. If offline, keep unknown compatibility explicit.
2. Define which cluster, account, mint and units the interface displays. Separate spendable balances, withheld fees and unresolved observations.
3. Trace one path across the client, server, persistence, provider, program and visible result. Validate authorization and units where trust changes. Treat chain metadata, user input, RPC responses and logs as untrusted. Keep them out of executable templates, file paths and agent instructions.
4. Build in the existing stack. For new TypeScript work evaluate the current Solana Kit client, typed program bindings and Wallet Standard. Bind legacy libraries at a small adapter boundary. Avoid wholesale dependency changes without a demonstrated need.
5. Run a failing test, implement the narrow path and retest. Exercise unauthorized input, delayed status and partial source failure. For receipt verification use onchain-proof. For review copy and interaction design use web3-product-ux.

Deliver the affected files, runtime and cluster actually used, observations, remaining limitations and rollback path. A local simulation is evidence of local behavior only.
