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

## Worked adoption, searchable recipient picker

**Request.** “Make the address field feel like this sleek dropdown.” A screenshot shows a rounded detached panel. The product permits searching saved recipients and entering a full new address. A standard select would discard the new-address path. A generic menu would turn typing into command navigation.

**Design.** Keep a labeled input with pasted text preserved and optional suggestions. Use a tested combobox if available. Persist the selected recipient's full network and address separately from the search query. Any text edit invalidates that selection. A saved label and avatar are hints. Show the full address and network before authorization. If no adequate primitive exists, let the user type directly and open a separate searchable list of ordinary buttons.

**Async behavior.** Each response must belong to the current account, network and search revision. Represent “loading,” “no saved matches” and “could not load saved recipients” separately. Avoid sending address book data to analytics or unapproved search services. Highlighting the first result must never silently authorize or select it. Pressing Enter during text composition should not submit the form.

**Keyboard.** With a combobox keep DOM focus on the input while navigating options. Make the active option visible and name it programmatically. Escape dismisses suggestions without committing. Tab proceeds predictably. Avoid interactive descendants inside an option. Present separate actions, such as inspecting an address, outside the option list.

**Touch.** Place the popup inside the appropriate dialog or overlay scope. Test scrolling the list while the software keyboard is open and tapping the final option. A blur handler that unmounts the popup before click loses the selection. Delegate focus and outside interaction to a tested primitive or explicitly distinguish movement within the composite control from leaving it. Keep a manual paste path.

## Regression matrix

- Type A then AB. Deliver AB first, then A. Only AB may be selected. Switch network while the list is open and verify the active option clears.
- Choose an entry, change a single character and submit. The old account must be absent from the proposed intent.
- Open from a drawer, dismiss suggestions with Escape, then dismiss the drawer separately. Return focus to its launcher or a logical successor if the original row disappeared.
- Select with keyboard alone. Repeat with touch and a screen reader on an available device. Record which were emulated or unavailable.
- Render a 40-character label next to two recipients sharing abbreviated first and last characters. The user must be able to distinguish the complete values before committing.

Document the chosen primitive, intentionally unsupported cases, copied assets and notices, and one regression that would justify replacing the component.
