# Isolated test ladder

1. **Pure logic.** Test parsing and display round trips at zero, one base unit, maximum supported integer, just over the bound and excessive precision. Include gross and net transfer amounts, asset identity, invalid metadata and missing price. Use a mock wallet and local fixture transport.
2. **Instruction harness.** For existing programs use the established runner, e.g. [LiteSVM](https://www.anchor-lang.com/docs/testing/litesvm) or Mollusk. Isolate ephemeral test identities. Assert pre- and post-account owners, lamports, token amounts, state bytes and events. A rejected action must not alter business state. Account separately for any runtime fee.
3. **Integration.** Use an offline local environment configured with controlled records, e.g. the project's local validator or isolated Surfpool setup. Verify endpoint, cluster and test identities. Disable unintended remote reads. Test multiple instructions, matching generated client, CPI handling, clock or slot advancement, concurrent attempts, resource limits and recovery. Keep private account history out of fixtures.
4. **Service.** Deny cross-tenant requests, unauthorized mutation and mismatched intent reuse. Race two clients using one ID. Interrupt immediately before and after submission. Reopen storage and recover the original result. Exercise provider limits, missing history, changed owner, new mint, delayed notifications and out-of-order pages.
5. **UI.** A disconnected visitor can reach public proof. An account switch clears the old balance. A stale provider cannot unlock review. A failed action leaves a recoverable draft. A delayed confirmation updates exactly one record without duplicate celebration.

| Symptom | First isolating check |
|---|---|
| Decoding fails after upgrade | Compare generated schema, message version, provider support and loaded account resolution |
| Simulation and preflight disagree | Compare packet, commitment, account slot, fee payer, resource limits and expiration |
| Balance differs from explorer | Match cluster, token program, owner, raw units, extensions, finality and time window |
| Duplicated history | Check event identity across pagination, subscriptions, backfills and wrapper calls |
| Unexpected empty view | Separate permission denial, malformed data, unsupported account and genuinely empty response |

Run repository formatting, type checks, focused tests, full regression and production build as applicable. Report exact environment and skipped checks. Local evidence cannot certify mainnet state, wallet compatibility or program safety.
