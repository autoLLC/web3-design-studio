# Private build contract

Use the relevant rows for one behavior. Fill actual paths and commands from the repository. Avoid adding a new planning file where a handoff already exists.

| Decision | Fill in |
|---|---|
| Visitor and context | Device, entry route, what they know, last thing they need to trust |
| Frozen scope | Approved interface, unchanged flows, allowed external effects |
| First success | Observable change, source and destination |
| Failure | Trigger, user message, retained input and recovery |
| State | Stable identity fields, units, freshness, auth and source of truth |
| Proof | Before, after, failure, return and actual regression test |
| Rollback | Smallest reversible change, migration implications, data preservation |

## Coordinate without duplicate writers

Assign one active writer per path including shared contracts, generated files, dependency manifests and lockfiles. Agree on inputs and outputs first. If working alone, take the same passes and call it a self-review. Use independent reviewers only where available and permitted.

| Pass | Work | Evidence |
|---|---|---|
| Read-only planning | Trace UI through persistence and external effects. Establish payload schema, permission and test fixture. | Smallest change plus a plausible counterexample |
| Integration lead | Shared contract, change order and overlapping assets | Explicit per-file ownership |
| Client | Real controls, focus and responsive states | Successful gesture, interruption and retry |
| Service | Request validation, resource-level permission, persistence, provider adapter | Wrong tenant, stale revision, duplicate and timeout cases |
| Test runner | Run exact commands on combined revision without repairing code | First actionable failure, untested branches and output location |
| Visual review | Compare matching frames and working motion to brief | Largest mismatch with route and size |
| Evidence review | Recalculate one claim from raw input | Amount, status and destination, or named uncertainty |
| Integration | Resolve failures, repeat affected checks and inspect the final diff | Local delivery and rollback note |
