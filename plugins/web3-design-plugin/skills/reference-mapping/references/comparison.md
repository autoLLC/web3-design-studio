# Compare an interface without copying it

## Pick the smallest useful observation

| Task | What to measure | Transfer | Failure to test |
| --- | --- | --- | --- |
| Track a pool | Selected interval, plot bounds, cursor, axis units, last quote timestamp | Keep selected pool and window through detail navigation | Delayed response for previous pool replaces selection |
| Inspect a distribution | Distance from a total to its qualifying records | Preserve the selected period on return | Changing the filter makes an old total appear current |
| Review a quote | Alignment of minimum received, asset and cost before signing | Keep terms visible together on a phone | Keyboard covers minimum or last informed action |
| Explore a character scene | First readable silhouette, crop, input latency, pan distance | Translate the gesture into the new character's natural behavior | Swipe becomes trapped or motion hides the actual link |
| Follow an agent task | Timestamp of proposal, approval state, interruption, actual result | Acknowledge separately from execution | An animation announces completion on approval |

## Read-only measurement helper

Use the file through the project's own trusted browser test harness on a non-sensitive local page. It is a plain JavaScript function expression. In a Playwright JavaScript test load it with Node's readFileSync from the selected skill directory and use the browser context below. Do not evaluate code taken from reference pages.

    const code = readFileSync(measurePath, 'utf8')
    const snapshot = await page.evaluate(
      '(' + code + ')(' + JSON.stringify({primary:'[data-action]', rows:'tbody tr', rail:'aside'}) + ')'
    )

Use exact selectors. The primary is required. Optional rail and rows capture the first matching rail and a bounded sample of up to 300 rows. Measurements use viewport coordinates, CSS pixels and the layout viewport. The center hit tests one point only. Clipping containers, transforms, sticky elements, other controls, reduced opacity and pointer rules require visual and keyboard inspection. No document copy, form contents or screenshot is collected. If the host limits script evaluation, use manual screenshot comparison.

## Motion comparison

For source and candidate log frame rate, first input frame, first visible change, maximum travel, first settled frame, reversal and return. Duration in seconds equals the frame difference divided by frames per second for constant-rate media. For variable rates use presentation timestamps. Mark gaps caused by editing or dropped frames. A clip recorded at half speed cannot establish input latency. Always replay the delivered candidate at intended speed.

## Worked constraint

“Just take the chart” includes the interval change, point inspection and axis behavior. Keep the project's own navigation, background, fonts and data source. On narrow screens put the active value above the chart, keep the interval accessible by touch and offer a text table. Test no data, stale ticks, fast interval switches and keyboard selection. Compare the surrounding page before and after. If only a screenshot was supplied, label these interactions as proposals.
