# Turn ordered trades into an inspectable PanelUI chart

**Brief.** “Put a live candlestick chart next to the pool total.” First determine what the upstream feed actually contains. OHLC requires an ordered set of prices or authoritative precomputed candles. A periodic last-price sample cannot recover unobserved highs or lows. For a sampled feed, use the [line component](components/live-line-chart.md) with accurate sample labels. For a current balance alone, show a number with a timestamp.

## Build the boundary outside React

Read the [offline adapter](../scripts/series.mjs) and [its tests](../scripts/series.test.mjs). Run with Node 18 or later from the skill directory.

~~~sh
node --test scripts/series.test.mjs
~~~

The example takes a snapshot of closed periods. It has no network dependency or knowledge of chain finality. Upstream must verify eligibility, coverage and feed identity. One key identifies the network, base asset, quote asset, pool, unit scales and source policy. Keep time range, period and request generation in the query identity as well. A symbol alone is ambiguous.

- Supply start, end, period, asOf, now and maxAge in integer milliseconds on a consistent clock. Use UTC epoch-aligned periods, inclusive start and exclusive end. Here asOf means coverage through a particular time. A recently received response can contain an old snapshot. Keep last trade time separately if useful.
- Each trade includes key, stable unique id, time, order within the timestamp, price in integer quote ticks and size in integer base units. Both numeric quantities arrive as nonnegative decimal strings. Use a source with deterministic ordering. If ordering is unavailable, disclose that opening and closing values cannot be established.
- Exact duplicates collapse. Conflicting events or ambiguous order fail the snapshot. Amendments and reorganizations require rebuilding from validated history. Do not silently take whichever event arrived last.
- Exact slots retain BigInt quantities. Convert those quantities to strings explicitly before JSON serialization. The optional plot uses safe integer price ticks only. It intentionally withholds a chart for any missing bucket or unsafe narrowing. Even safe integers deserve visual inspection when the range is extremely narrow relative to the values.

## Render one snapshot

After verifying the host's installed import path, adapt this fragment to the [candlestick contract](components/candlestick-chart.md). The example uses a project alias for copied components. Follow the [setup](setup.md) and keep the [included notice](../LICENSE). The adapter runs without React. The component itself requires the host's PanelUI dependencies.

~~~tsx
import { CandlestickChart } from "@/components/panelui/candlestick-chart"

// In a component with the current validated snapshot and a separate exact table
<figure>
  <figcaption>
    {pairLabel} · {intervalLabel} · price in ticks · volume in base units
    {result.stale && " · Stale snapshot"}
  </figcaption>
  {result.plot ? (
    <CandlestickChart data={result.plot} xDataKey="date">
      <CandlestickChart.Grid />
      <CandlestickChart.Candles />
      <CandlestickChart.YAxis />
      <CandlestickChart.XAxis />
      <CandlestickChart.Tooltip />
    </CandlestickChart>
  ) : (
    <p>{result.gap ? "Some intervals have no observations." :
      "Prices exceed the chart's exact range."} See the table below.</p>
  )}
</figure>
~~~

Place an actual table after the figure. Give it a caption naming the units, observation time, feed and time zone. Rows should contain interval, open, high, low, close, volume and count. A missing slot gets an explicit empty label. Distinguish proven inactivity from missing coverage upstream. Supply a plain-language latest change for visitors who skip the plot. If using formatted currency on one axis, verify that the tooltip, header, legend and table use matching scales. A two-decimal formatter can make a volatile tiny asset appear flat.

## Recover from updates

A visitor pins the 12:04 candle, pauses and changes the interval from one to five minutes. Keep the selection by absolute time only if the same feed is still active. Locate the containing interval and show its new start and end. On a different pool, discard the old selection. Pause freezes both header and series, exposes the frozen time and counts buffered updates. Bound the queue and refresh a complete snapshot on resume after an overflow.

A switch from feed A to B and back to A defeats key-only checking. Increase a generation counter on every change. Compare generation and query identity before accepting fulfillment, rejection or loading completion. Cancel superseded requests and subscriptions on cleanup. Exercise the sequence with the first A completing last. The final chart, header and accessible table must all describe the second A.

Inspect a flat series, a single bucket, a missing middle bucket, a late correction, repeated trades and stale coverage. Test pointer pinning, arrow navigation, dismissal, a paused update and a phone interaction while scrolling. The adapter tests only the data boundary. A passing test gives no evidence about the host rendering.
