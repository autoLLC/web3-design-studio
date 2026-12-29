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

## Cropping and timing

For cover placement take the larger of frameWidth / imageWidth and frameHeight / imageHeight. Multiply both source dimensions by that scale. The difference between frame and scaled image on each axis is the available negative translation. To put source focal point f at desired frame point p, clamp p minus f times scale between that negative translation and zero. Divide by the negative translation for CSS object-position as a percentage. On an axis with no surplus, positioning cannot move the subject.

A 30 fps recording showing first movement at frame 12 and settle at 19 suggests about 233 ms between those samples. Measure the fraction of travel at frames 14 and 17, including overshoot. Compare both builds at equal elapsed time after input, then trigger a reversal before completion. Distinguish press feedback from the later network response. Variable frame-rate video needs actual presentation timestamps.

## Handoff

For each requested trait provide a matched pair, the measured difference, its practical cost and the chosen correction. Record tolerated differences with a reason. Verify a longer label, a slower response and an interrupted interaction. A convincing single still leaves all three unresolved.
