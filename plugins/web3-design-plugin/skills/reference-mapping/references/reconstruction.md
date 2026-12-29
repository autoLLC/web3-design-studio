# Reconstruct a decision from a reference

Use when the request points to another page, a screenshot, a clip or a preferred earlier build. Keep a record of what the user picked. A reference can answer one question and be misleading about every other one.

## Pick the unit you can actually compare

- “Like the way this moves.” Track one object, its trigger and its neighbors. Obtain a resting frame, first change, peak displacement, settle and immediate reverse. A screen recording supplies timing within a frame interval. It cannot tell you the underlying easing function or whether an implementation runs on the GPU.
- “Use this layout.” Mark page regions on a screenshot without their content. Annotate reading order, persistent rails, first meaningful control, visible data, overlap, empty areas and section transitions. Remove the source branding and see whether the structure still solves this job. Never carry the source's pricing, logo, product claims or illustrative assets by default.
- “Just this chart.” Constrain the change to the plot, its legend and data interactions. Preserve the surrounding grid. Trace where each value comes from and how the selected time propagates. If time range affects other panels, call out the necessary integration boundary.
- “It looked better yesterday.” Match the named revision and state. Compare its rendered result to the current build before guessing what changed. A font fallback, different number of rows or missing artwork can explain a surprising amount.

## Make a comparable pair

Record viewport in CSS pixels, zoom, scrollbar, device scale if known, color scheme, account state, locale, selected item, data timestamp, animation phase and scroll anchor. For a screenshot of unknown density measure shares of the content frame. Do not infer CSS pixels from the entire file if there is browser chrome, letterboxing or a crop. A blurred crop supplies mass and contrast, rarely exact type.

Capture both at rest signed out, after the same selection, after scrolling one section and after dismissal. Include the back path after sorting or filtering. For a phone reference do a fresh capture. Narrowing a desktop image invents the mobile behavior. If the source is inaccessible, label inferred behavior and preserve the visible facts.

For browser measurements see the [measurement helper](../scripts/measure.js). Call measureLayout with CSS selectors for primary, rows and rail in a permitted inspection environment. A hidden duplicate can be the first match. Check primaryMatches and inspect the actual element. A center hit misses covered edges. The row count measures sampled boxes, ignores some ancestor clipping and misses unmounted virtual rows. Confirm with the screenshot, touch and keyboard.

## Worked comparison, illustrative measurements

A statement explorer at 1440 × 900 shows an account rail, a transfer list and the current detail. The reference devotes 264 px to the rail, 392 to detail, 48 to outer gutters and 32 to gaps. The list therefore has 704 px. It starts at y=188. At 48 px per item there is room for 14 complete rows above the fold. A 64 px sticky footer would reduce this to 13.

The candidate rail occupies 360 px and rows begin at 276 with 64 px pitch. Only nine fit without a footer. Shrinking text first would hurt legibility. Reclaim the 96 px by moving secondary account metadata into a disclosure. Combine the duplicate page and account headers. Reduce excess cell padding while retaining useful target height. Recheck the count with long counterparties and pending labels. Keep wrapping or an expansion for essential detail. A taller row is an acceptable difference if it preserves the complete warning.

At 375 px with 16 px margins the content width is 343 px. Treat 104 px amount, 12 px gap and 36 px asset as initial budgets. There are 191 px left for the name. If an enlarged amount consumes the name, move the amount to its own aligned line. Preserve the row key, selected filter and scroll anchor when the detail becomes a route. A direct link with no prior list should offer a labeled route back to the collection.

## Cropping and timing

For cover placement take the larger of frameWidth / imageWidth and frameHeight / imageHeight. Multiply both source dimensions by that scale. The difference between frame and scaled image on each axis is the available negative translation. To put source focal point f at desired frame point p, clamp p minus f times scale between that negative translation and zero. Divide by the negative translation for CSS object-position as a percentage. On an axis with no surplus, positioning cannot move the subject.

Example. A 1600 × 1000 source fills 360 × 450 at scale .45. The rendered image is 720 × 450. For a subject at source x=1120, the target x=180 needs a shift of −324 px, or 90% horizontal positioning. Recheck both edges of the entire subject, especially attached labels. If two required objects no longer fit, supply a separate composition or contain the art.

A 30 fps recording showing first movement at frame 12 and settle at 19 suggests about 233 ms between those samples. Measure the fraction of travel at frames 14 and 17, including overshoot. Compare both builds at equal elapsed time after input, then trigger a reversal before completion. Distinguish press feedback from the later network response. Variable frame-rate video needs actual presentation timestamps.

## Handoff

For each requested trait provide a matched pair, the measured difference, its practical cost and the chosen correction. Record tolerated differences with a reason. Verify a longer label, a slower response and an interrupted interaction. A convincing single still leaves all three unresolved.
