# Choose the control by its contract

Use when a design mixes kits, a reference shows only the resting state, or a custom widget seems necessary. Begin with a sentence about the value, command, navigation or disclosure the visitor expects. Name who owns that value across refresh, dismissal and Back. The visible shape of a pill says very little about its semantics.

## Selection tree

| Need | Smallest useful implementation | Reject when |
| --- | --- | --- |
| Visit a different resource | Link with a real destination and a distinct accessible name | The interaction changes only local state or performs a write |
| Execute a command | Button with an explicit type and a visible result | The destination should support open in new tab or copy link |
| Choose one of three time ranges | Labeled radio group styled as a segment | Each choice opens a separately navigable page |
| Choose one asset from a short list | Labeled select or tested listbox | Search, metadata and account filtering require a tested combobox |
| Reveal additional evidence | Details and summary or a button with expansion state | The user must resolve an interruption before continuing |
| Review consequential terms | Dedicated review page or modal dialog with a visible title | The user needs to interact with the underlying page to compare records |
| Toggle several independent filters | Checkboxes with explicit labels and an optional Apply step | The options are mutually exclusive |
| Show commands for one record | Small disclosure containing ordinary buttons or a tested menu primitive | A custom menu lacks its expected navigation and dismissal behavior |

Use tabs for switching between associated panels. If changing selection starts an expensive fetch, allow arrow navigation and activate with Enter or Space. Check selected and focused states independently. Do not add tab semantics to decorative segmented links.

## Evaluate two implementations in the destination app

Try the existing primitive first. Compare a candidate with the same content, longest labels, typography and focus style. Inspect generated DOM, key handling, portal placement, hydration, dependency tree, load cost and the license of copied code and icons. Prefer a small adapter if the underlying behavior is correct. A wrapper that intercepts every key or locates internal elements by class name is a maintenance warning.

Define roles for canvas, raised surface, divider, foreground, secondary text, selection, focus, warning, error and success. Map colors to those roles once at the kit boundary. Check both appearance modes and forced colors. Use the existing icon family, consistent optical size and paired text where the icon could imply multiple actions. Never rely on hue to differentiate “currently selected” from “can submit.”

## Regression matrix

- Type A then AB. Deliver AB first, then A. Only AB may be selected. Switch network while the list is open and verify the active option clears.
- Choose an entry, change a single character and submit. The old account must be absent from the proposed intent.
- Open from a drawer, dismiss suggestions with Escape, then dismiss the drawer separately. Return focus to its launcher or a logical successor if the original row disappeared.
- Select with keyboard alone. Repeat with touch and a screen reader on an available device. Record which were emulated or unavailable.
- Render a 40-character label next to two recipients sharing abbreviated first and last characters. The user must be able to distinguish the complete values before committing.

Document the chosen primitive, intentionally unsupported cases, copied assets and notices, and one regression that would justify replacing the component.
