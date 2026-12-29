# From data source to interface

## Resolve capability before writing a call

Read the [frontend guide](https://solana.com/docs/frontend), the project's locked client types and the exact program IDL. Inventory supported message versions across compiler, signer, wallet, RPC provider and decoder. Do not infer support from the SDK alone. Keep chain-specific provider logic out of view components. An optional documentation connector is useful for current signatures. It is never a runtime dependency of this skill.

- Build one typed adapter for fixtures and another for public reads. Reject fixture mode in live builds. Avoid storing secret API credentials in browser bundles. Proxy privileged provider access through a server with authenticated authorization, bounded queries, allowlisted networks and no arbitrary outbound URLs.
- Use [Wallet Standard](https://github.com/wallet-standard/wallet-standard) feature discovery where supported. Handle install, unavailable, rejected, disconnected, changed account and unsupported capabilities. Clean up subscriptions on teardown. A connected account alone grants no server rights. For sign-in, validate the domain-bound challenge, origin, purpose, chain, nonce, expiry and single use with a maintained verification library.
- Resolve the cluster from trusted configuration. For balances use [getTokenAccountsByOwner](https://solana.com/docs/rpc/http/gettokenaccountsbyowner) with the appropriate mint or program filter and validate returned accounts. An owner can have multiple token accounts. Validate the actual token program, mint, authority, decimals, delegate, frozen status and relevant extensions before deriving a spendable total.
- Preserve integers through parsing, transport and storage. A JSON number decoded as an unsafe JavaScript number cannot be repaired by converting it afterward. Use a lossless decoder or string fields, integer math and decimal strings at the JSON boundary. For six decimals, input 0.000123 means 123 raw units. Reject excess precision, negative values and ambiguous separators before review. Document rounding and residual handling.

## Example view model

```ts
type Selection = {
  network: string
  account: string
  mint: string
  tokenProgram: string
  commitment: 'confirmed' | 'finalized'
}
type Reading = {
  selection: Selection
  raw: string
  decimals: number
  slot: string
  observedAtMs: number
  source: string
}
type State =
  | { kind: 'loading' }
  | { kind: 'ready', value: Reading }
  | { kind: 'stale', prior: Reading, reason: string }
  | { kind: 'unavailable', reason: string }
```

Key caches by the complete selection and query options, including pool, quote, interval and recipient when relevant. On change, increment a generation counter, invalidate dependent intents, remove previous live listeners and abort superseded reads. On completion, compare generation and selection before committing. Within a selection ignore older slots unless handling an explicit chain rollback. Match finality before comparing. Never present another account's cached value as the new user's stale snapshot.

For streaming reads capture an initial snapshot, buffer updates around the boundary and reconcile missed ranges on reconnect. A subscription alone does not guarantee complete history. Reduce polling when hidden. Use bounded retry with jitter for safe reads, respect provider throttling and preserve an as-of time. Define freshness per datum. If a historical search is incomplete, label the window partial and suppress claims requiring complete history.
