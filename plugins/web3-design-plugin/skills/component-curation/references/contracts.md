# Bind interface behavior to real state

## A record before a chart

For a market series use a key comprising network, asset identifier, pool, quote asset, interval and chosen period. A ticker cannot uniquely identify the feed. Return the active key with every response. Invalidate pending work on changes. Abort superseded requests where possible and ignore late completions even after abort. Compare observations against an explicit freshness policy. Never draw the previous asset under a new name.

| State | Present | Action |
| --- | --- | --- |
| First load | Space for plot and labels, compact progress indication | Allow navigation and a changed selection |
| Loaded, no events | Exact filter and covered period | Clear filters |
| Loaded, zero | Zero with unit and period | Inspect contributing records when available |
| Fresh | Latest verified sample, timestamp and scale | Inspect a point by pointer or keyboard |
| Refresh failed, same key | Stale warning and last good timestamp if permitted | Retry without erasing context |
| Failed, no matching data | Unavailable, reason if safe | Retry or navigate to independent evidence |

**Exact amounts.** Keep raw base units as decimal strings or arbitrary-precision integers. Apply the verified decimals only when formatting. Display a rounded label only where the full value remains reachable. Separate missing price from zero balance. Downsample only the visual series and retain source records for exact inspection. Avoid smoothing beyond real extrema.

**Timeline.** Key each event by network, transaction and instruction path. Sort with a stable tie breaker. Preserve scroll when prepending new events. Open the matching receipt and restore selected filters and focus on return. Announce a compact summary of updates rather than reading every changing tick.

**Progress.** Use the same asset and measurement period for numerator and target. For an unset or zero target show the verified count only. For over-target amounts keep the full value in text even if the drawn gauge saturates. Never animate progress from unverified data.

**Approval.** Display the precise object, destination, requested permission, cost, expiry and consequence. Give decline equal keyboard reach. Separate confirmation by the person from submission, network acceptance and final outcome. If status is ambiguous, perform a read-only status check before offering retry. A visual component never grants authority.

**Regression scenario.** Select series A, then B. Resolve B first. Resolve A after B, refresh B offline, then clear the feed. B stays selected throughout. A never paints. The stale state names the B timestamp. With no valid B data, no trace or zero balance appears. A test should independently assert selection, heading, displayed figure, timestamp and exact row link at each step.
