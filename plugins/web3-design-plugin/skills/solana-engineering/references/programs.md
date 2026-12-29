# Program and asset checklist

## Model the transition

Write the old state, valid authority, instruction, precise preconditions, intended state delta and recovery for each action. Define uniqueness per operation. For a one-time distribution, identify the active snapshot, eligible beneficiary, raw allocation, vault balance, destination owner and prior settlement marker. Success requires exactly one debit, one attributable net credit with any costs accounted for, and a marker preventing repeat execution. Test the same intent twice.

| Boundary | Verify |
|---|---|
| Account decoding | [Program owner](https://solana.com/docs/core/accounts), initialized state, length, discriminator, schema version and allowed authority |
| Derived accounts | Canonical [PDA](https://solana.com/docs/core/pda) seeds, bump and program ID. Include operation scope where required |
| Signer and permissions | Signer required for the role, minimum writable set, valid state transition and authorization independent of UI |
| Cross-program call | Expected executable program, exact account relationships, [CPI](https://solana.com/docs/core/cpi) privileges, narrowly scoped signer seeds, re-read modified state |
| Monetary state | Checked arithmetic, overflow bounds, decimals, net credit, dust, minimums and conservation per mint |
| Lifecycle | Initialization, replay protection, authority rotation, close and reopen behavior, rent destination, upgrade control |
| Throughput | Avoid shared writable bottlenecks. Measure contention and compute cost before sharding |

For Anchor inspect [account constraints](https://www.anchor-lang.com/docs/references/account-constraints) for signer, owner, addresses, relationships, seeds, mint and token authority. Add explicit checks for business rules, remaining accounts and invalid aliasing. For lower-level programs such as Pinocchio, account for each check manually. Generate typed clients from the verified ABI or IDL, record the source revision, regenerate in isolation and compare addresses, discriminators, argument order and optional accounts. A generated client cannot verify an unrelated deployment.

## Tokens

Inspect the mint's owning program before deriving token accounts. Distinguish original SPL Token from Token-2022. Read the applicable [extensions](https://solana.com/docs/tokens/extensions) on mint and accounts. Transfer fees, hooks, delegates, freezing, non-transferability and other restrictions can change what can be sent or received. Unsupported rules should disable the affected operation. A logo, metadata pointer or revoked mint authority alone establishes no safety guarantee.

For a new asset define decimals, supply policy, mint and freeze authority, metadata control, transfer restrictions, rent requirements and governance before generating code. For confidential or regulated assets, use maintained protocol tooling, specialist review and a separate requirements process. Opaque balances are unknown to public readers.

## Pump integrations

Verify current program IDs, client packages, IDLs, pool derivation and fee mode from [Pump public documentation](https://github.com/pump-fun/pump-public-docs). Check the actual fields for this deployment. Keep bonding curve and pool adapters distinct. Show completion and migration pending until the correct pool is verified. Resolve base and quote before calculating price. Handle updates arriving from an obsolete curve after migration.

Distinguish creator collection, shared creator fees, platform-paid holder rewards and operator-managed payouts. Do not build a claim instruction from a generic "rewards" label. Use onchain-proof for public language and settled totals.
