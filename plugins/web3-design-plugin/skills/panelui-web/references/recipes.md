# Data-first recipes

## Try the price inspector

Open [the example](../examples/price-inspector.html) locally. The 30-minute view contains 31 synthetic samples including both endpoints. Tap halfway to select 12:15 UTC at $24.29. Arrow left selects $24.70. Escape restores $25.92. Switch to 10 minutes for 11 observations. Stale simulates an eight-minute delay against a two-minute freshness limit and retains the sample times. Unavailable removes all readings. Snapshot restores the series.

The browser file is a vanilla behavior reference. To adapt it for a React project, preserve the [MIT notice](../LICENSE) for copied PanelUI code and follow [setup](setup.md).

1. Replace the fixture with validated samples identified by market and timestamp. For this fixed history use the [line chart guide](components/line-chart.md). For an incoming feed use the [LiveLineChart source](../assets/components/panelui/live-line-chart/index.tsx) with its two sibling modules. Supply epoch milliseconds in `time`, a bounded display number in `value` and seconds in `window`. Provide a pause control. Keep original unit strings by sample ID.
2. Connect `onActivePointChange` to the selection, using the latest accepted point on `null`. Render the exact amount in [Kpi.Value](../assets/components/panelui/kpi.tsx). Calculate the percentage against the first accepted sample only when its value is positive. Read the selected timestamp alongside the amount.
3. Pass the low, high and selected value as `min`, `max` and `value` to [RangeMeter](../assets/components/panelui/range-meter.tsx). Omit `onValueChange` for a read-only meter. Show a single price for a flat range. Keep the full table available to verify the visual selection.
4. Derive freshness independently from the cursor. Use the timestamp of the newest accepted observation and the actual feed cadence. Show missing observations explicitly and suppress unavailable values. Test the keyboard, touch and stale transitions above against the real integration.

## A price that can stop moving

A selector identifies network, market address, base and quote asset and time interval. Use a stable serialized tuple for the subscription key. Carry a generation counter so an old response cannot overwrite a new selection. Retain trades by source ID, sort by event time with a stable tie-breaker, then derive open, high, low, close and volume per nonempty bucket. Never manufacture a trade to close a gap. Quote the time basis next to the interval. Show the source and last accepted time even when the feed fails.

On a 375 px screen reserve a fixed line for price and movement. Put the interval switch below the title, the chart between its time and price axes and a compact table below. A tap or arrow key moves inspection to one sample. Escape returns to latest. Announce a single selected value on intentional input. Reserve animated movement for the price only while the user is watching. Hide the live indicator when suspended, stale or delayed.

Check by swapping assets while a delayed first response is still in flight. Stop the source, advance past the configured freshness boundary, reconnect with repeated and out-of-order trades. Confirm no changed asset label above old points, stale indicator remains visible and volume is unchanged by duplicates.

## One total that opens its evidence

Return an object like `{kind:"ready", raw:"1500000", decimals:6, unit:"INK", accepted:["a:1","a:2"], observedAt:"…"}` only after eligibility checks. This example is fictional. Use `{kind:"unavailable",reason:"timeout"}` separately. Format raw units with integer division and zero-padded remainders. Sum before rounding. For very large values use stable tabular text and a selectable exact amount rather than a rolling component. Preserve minus signs and the decimal separator. An amount can round below display precision. Show the actual value on demand.

Put a real button labeled “Inspect 2 transfers” next to the figure. The sheet title retains the round, unit and status. For every record include the count decision and an accessible exact-source action. Preserve filter, sort, scroll, focus and item identity on return. Verify that one duplicate does not inflate the total and two distinct instructions in one transaction survive. A failed read keeps the last verified time or shows unavailable. Never display zero solely because a request failed.

## Review a quote

Use text plus the appropriate numeric keyboard. Keep the raw string while editing, reject excess fractional digits explicitly, and make max account for spendable funds and fees. The read-only preview names the outgoing asset, expected and minimum output, recipient, network, slippage limit, expiry, quote source, permissions and costs. A refresh that changes terms requires review. Refusal preserves input. An ambiguous submission needs reconciliation before another attempt. Do not sign in visual tests.

## Source and styling

Local guide snapshot 0.21.0 and 13 registry snapshots are independent references. Inspect the target's actual peer requirements before choosing a source. With a copy, follow its imports and CSS variables, including the alias used by Timeline for Slider. With a package, prefer the public component import documented in its guide. In a React Server Component import named parts where the library exposes a client boundary. Place event handlers and subscriptions inside the smallest client component. Define meaning for neutral, primary, information, success, caution and destructive colors, then check light and dark themes. Keep accessible labels and formatted text separate from chart coordinates.
