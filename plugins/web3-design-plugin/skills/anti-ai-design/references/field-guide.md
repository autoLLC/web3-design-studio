# Design diagnosis by task

Use this as a differential diagnosis. Pick the row closest to the observed defect. Capture the old view with its real copy and compare at the same size, zoom and state. Judge a change by what became easier to recognize, do or verify. A familiar technique alone is never a failing grade.

## First impression

| Signal | Test and intervention | Keep the original when |
|---|---|---|
| An interchangeable hero | Cover the title. Replace the background motif with a recognizable working output, material or source artifact. Check whether the first action still fits the phone. | An intentional abstract image encodes the actual mechanism. |
| Every section is labeled twice | Read small labels aloud before each heading. Remove one that repeats the heading. | The label locates a real chapter, time or scope. |
| Equal tiles imply equal decisions | Rank tasks by usage and consequence. Give the most useful task the widest surface. | Users actually compare parallel plans or assets. |
| All the copy is a benefit claim | Substitute a concrete verb, object and visible consequence. Verify each claim independently. | A line carries the joke and the action remains self-evident. |
| Generic glow, texture or procedural grid | Turn off all backdrop layers. Restore one only if it clarifies depth, place or identity. | The texture is a legible part of the subject itself. |
| Unrelated decorative 3D | Freeze the scene. Test whether changing viewpoint explains a property or causes useful feedback. | The artwork is the object visitors came to examine. |

## Type, spacing and color

| Signal | Test and intervention | Counterexample |
|---|---|---|
| Floating alignment | Draw vertical guides through headings, values and controls. Align by optical edge and correct icon whitespace. | An illustrated object can break the grid without moving the reading edge. |
| Uniform gaps | Compare the distance inside a group with the gap between groups. Try 8 and 20 CSS pixels, then check grouping with borders hidden. | Dense comparison tables benefit from a regular row rhythm. |
| Narrow labels or clipped numbers | Exercise a negative value, long unit, missing fiat value and localized decimals. Use tabular figures and upper-bound examples. | A display headline need not use tabular numbers. |
| Monospace everywhere | Set prose and action labels in the reading face. Reserve code styling for identifiers or values requiring stable alignment. | A terminal can justify mono when punctuation and alignment matter. |
| Tracking used to force wrapping | Remove tightening, adjust the measure first, check one-line and two-line headings with fallbacks. | Large optical display type may need deliberate pair adjustments. |
| Same radius on every container | Remove decorative nesting. Match an inner corner to the outer radius minus its inset when concentric. | Circular avatars and chips encode shape independently. |
| Gradient words disappear on mobile | Inspect every stop against its actual background. Choose a solid fallback. | Brand lettering can carry a gradient that remains legible throughout. |
| Status palette competes with buttons | Remove chroma. Identify actions, focus and warnings in grayscale. Restore semantic color with text or icons. | Error states may deliberately command more attention. |
| Repeated badges imply urgency | Require an observed event and source time for each live or urgency indicator. | A real expiring quote has a measurable deadline. |

## Behavior and credibility

| Signal | Corrective experiment | Failure to retest |
|---|---|---|
| Staggered entrances delay reading | Render the final content immediately. Keep secondary motion off the critical path. | A deep link lands on an invisible section. |
| Press moves the target | Animate a child inside a fixed button. Release while moving out of bounds. | A second tap hits another action. |
| Copy always shows success | Wait for actual clipboard completion. Offer text selection on refusal. | A truncated address gets copied. |
| Blank state displays revenue | Distinguish never loaded, last valid, no matching rows and service failure. | Changing accounts reveals a prior user's numbers. |
| Every chart has the same curve | Swap the asset and interval. Compare coordinates and the exact point readings against the new source. | Delayed samples from the old pool remain visible. |
| Tooltips carry essential terms | Place the cost and permission in the reading order. Keep explanations available through focus and touch. | Escape closes the whole form or traps focus. |
| Animated success before evidence | Render submission and finality separately. Enable celebration only on the new verified transition. | Refresh repeats the celebration or a stale response changes the wrong item. |
| Every section is full height | Scroll at one normal swipe per beat. Shorten empty pauses and keep native navigation. | The user cannot reach a control while the scene settles. |
| Unproven trust claims | Remove unsupported partner logos, wallet counts and guarantees. Link one decision-critical fact to evidence. | A source proves configuration while the interface says paid. |

## Documentation and README review

- Start with the outcome and the shortest supported setup for each host. Make the archive, the folder after extraction and the command's working directory unambiguous. Do a clean-room walk-through of one path.
- Replace adjective-heavy descriptions with one realistic prompt and observable result. State what requires external data, a browser, a runtime, or a separately authorized account. Distinguish a screenshot from a working integration.
- Avoid decorative status icons and generated feature grids. Keep a compatibility table only for actual differences. Include version, license, verification method, failure recovery and how to remove or update a copy.
- Check anchors, disambiguate similar names, provide alternative text, wrap URLs, and keep scrolling code regions operable at phone width. Test with a missing link, unavailable command and a fresh session. Remove private author details from screenshots, sample paths and command output while keeping required attributions.

## Worked correction · a withdrawal preview

**Observed example.** A narrow sheet shows three green cards headed Balance, Available and Rewards. Below a 56 px animated number, the action says “Continue.” A fee appears only on hover. There are 60 available units and 40 locked. The visitor is previewing 15 units with a separate 1-unit fee.

**Scope.** Keep the existing identity and fee policy. Replace three equal cards with one amount field and a two-column breakdown. Left-align labels. Right-align stable numbers, units and the decimal baseline. At 360 px try 20 px side margins, 8 px between related rows and 24 px before the next decision. Put “Preview withdrawal” on the control and “Cancel” beside the result.

**Expected view.** Receive 15, fee 1, total debit 16, available afterward 44, locked 40. State that no transaction occurred. Input 60 fails because the fee would exceed available funds. Rejection preserves the original text, cancellation returns focus and a changed fee invalidates the old preview.

**Try to break it.** Use keyboard only, double-tap preview, change scale, go offline and return. Compare the two states at 360 and 1280 px. A cleaner layout that obscures the fee or changes the result fails. The numbers here are an illustrative exercise only.
