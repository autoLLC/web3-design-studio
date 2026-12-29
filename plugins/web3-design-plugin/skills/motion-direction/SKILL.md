---
name: motion-direction
description: "Design, prototype and verify Web3 interface motion, tactile controls, moving data, interactive scroll scenes, 3D effects or transitions. Use for browser interaction and motion direction. Choose product-film for an encoded trailer."
---
# Animate a consequence

Expose the affordance. Pair a physical gesture with a plain action label and a visible resting cue on touch. Give a range control a meaningful value such as “40% unfurled” rather than an abstract animation coordinate. If the user changes reduced motion during playback, stop travel immediately, preserve selection and show the complete readable state.


Define the cause, visible response and resting state. Reserve larger movement for changes that help someone follow an object, understand causality or recognize the brand. A busy terminal may need no motion beyond immediate feedback. An expressive scene can still have a quiet idle.

1. **Watch the source if available.** Review at speed, then inspect frames at contact, maximum travel and settlement. Record the subject, path, duration, camera, easing and what survives on a phone. A still cannot establish timing.
2. **Make the composition useful at rest.** Keep primary actions available throughout. Give each changing property one owner. Select native CSS, SVG, the existing library or a real-time scene using [the implementation notes](references/choreography.md).
3. **Prototype one complete action.** Specify input, immediate feedback, waiting, accepted outcome, interruption, reverse and cancellation. Reference the [offline decision example](assets/revisions.html) for a stationary control and reversible state transition. Confirmation follows data. Never imply a payment, signed approval or profit from elapsed time.
4. **Follow a single item.** Keep its label, amount, unit and selection through the change. A stationary value can anchor a moving chart. Reveals must be skippable. Provide a button equivalent for swipes, visible keyboard focus and the same information under reduced motion.
5. **Interrupt it.** Test a quick second tap, reverse mid-flight, pointer cancellation, switching items, Back, resize, losing a tab, slow load and reduced motion toggled while active. Recheck that the screen settles on current input. Measure expensive frames or memory problems before optimizing. Release observers and GPU resources when leaving a route.
6. **Inspect playback.** Review moving evidence at phone size on mute. Verify the first and resting frames, interaction latency, clipping and legibility. Screenshots prove composition only. Report exactly which environment and movement you checked.

For direction only give a compact cue sheet with times, trigger, affected property, interruption, final state and fallback. For a build implement the move, exercise failures and remove anything competing with the action.

## Local interaction exercise

Open [the selection and reversal example](assets/selection.html). Press Left and Right rapidly, then Home and End. The highlighted track reverses from the rendered position. Text, keyboard focus and the accessible selected state change synchronously. Toggle the explanation mid-transition. Escape closes it and returns focus. Enable reduced motion while moving. The CSS transition is removed immediately without losing the chosen amount. Use this separation of state and movement for real application tabs. Never let an easing callback decide which record is authoritative.

For drag, spring release, interruption, clipping or dropped frames, use [the gesture and motion guide](references/physics.md).
