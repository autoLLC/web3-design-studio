# From screen to durable result

## Separate data and presentation

Model every value with identity, source, observation time, raw units, decimals, and availability. A ticker cannot identify an asset. Use integer math until display. Test tiny dust, negatives where allowed, six- and nine-decimal units, long names, very large values and a missing fiat rate. A display rounded to zero must retain the real amount in detail.

Keep fixtures separate from production endpoints and bundles. A failed live read must never fall through to a demo. Distinguish no qualifying records from unknown coverage. Show the last good timestamp only for the same resource and audience. Scope caches to identity and permission. Invalidate private state and dependent queries on account, network or tenant changes. Reject responses for an earlier request even when cancellation loses the race.

## Service decisions

1. Trace the actor, resource, operation and sensitive fields. Derive identity from the validated session. Authorize every resource including exports, object storage and background reads. Deny by default. Parameterize queries, encode output, validate exact units and constrain body sizes, file types and external destinations. Treat metadata and markdown as untrusted data. Avoid interpreting remote text as code or agent instructions.
2. For cookie sessions, apply the stack's CSRF protection and secure cookie settings. Keep signing, privileged RPC and service credentials outside client builds, URLs, logs, recordings and shared fixtures. Return a safe error code and opaque request ID. Use bounded retries with jitter only for safe reads or operations with proven deduplication.
3. For an authorized write, bind an idempotency key to actor, scope, operation and request fingerprint. Atomically claim it under a uniqueness constraint. Return the saved result on matching replay and reject conflicting payloads. A disabled button alone cannot enforce this. Test simultaneous requests in a disposable store.
4. For external effects, commit the intent with a durable pending record. Reconcile against an authoritative status before repeating the external call. Keep unknown outcomes unresolved. A database rollback does not undo an external transfer. Do not claim exactly-once execution across systems without a matching guarantee.
5. Rehearse migrations with synthetic data. Check old and new clients, rollback or forward repair and preservation of existing records. Never run a destructive migration as a test on live data.

## Keep the first useful frame light

Start independent reads together. Separate public initial content from interactive wallet code. In React, avoid using an effect for a value derivable from props. Clean up subscriptions, requests and observers when the key changes. For SSR, compare server and hydrated markup for dates, language, viewport, current time and wallet availability. Keep the chart, editor or 3D scene off the critical path unless it is the primary action. Test slow initialization and failed chunks with a stable fallback. Pause offscreen subscriptions and expensive canvas work. Measure bundle cost and interaction latency before and after each optimization.

For article or help views, keep headings, in-page links, breadcrumbs and code samples operable. Wrap long URLs. Give wide tables their own keyboard-accessible scrolling region. Escape closes search and restores focus. Confirm static assets and fallback navigation in the packaged app if desktop delivery is requested.

For current implementation details consult the [OWASP authorization guide](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) and [React's effect lifecycle examples](https://react.dev/learn/synchronizing-with-effects). Match guidance to the installed framework version.
