# Direct movement from the interaction outward

Start with the static states and identify the one relationship the visitor needs to track. Motion can show origin, continuity, consequence or a shift of attention. If a transition obscures the current amount, delays a decision or appears to simulate network progress, simplify it.

## Select a model

- **Direct manipulation.** Apply displacement from the latest pointer position while the user holds the object. Avoid tweening every move. Transform coordinates into the control's local space. Recalculate bounds after resize. Record a stable offset so grabbing an edge does not pull the center under the finger.
- **Discrete state.** Use a short ease-out when a button adds a check or a menu appears. Start around 100–160 ms for small feedback and 180–260 ms for movement between adjacent panels. Test against the speed of a practiced user. The control responds immediately even when the animation is skipped.
- **Inertial release.** Carry velocity into a bounded spring when release speed changes the physical expectation. Avoid overshoot on values with a literal limit, a fee meter or a commitment control.
- **Scene transition.** Preserve one shared anchor across cuts. Move the camera or the subject first. When both travel, make their relative motion easy to read. Check silhouettes at the midpoint and the final pose.
- **External state.** Tie completion to the received result. Use an indeterminate cue if duration is unknown. A checkmark belongs to the actual completed operation. A successful copy and a settled transaction have different evidence.

## Worked gesture, pull a history panel down

The panel has expanded and collapsed positions separated by 320 CSS pixels in the test viewport. Measure the real distance from the current layout. Give the drag handle a button equivalent. Keep native vertical scrolling inside the record list. Scope gesture ownership to the handle. Preserve pinch zoom, and avoid global event cancellation.

1. On primary pointer down, capture the pointer, store its id, the current rendered translation and the initial coordinate. Stop previous motion from that position. Ignore unrelated pointers.
2. On move, clamp the visual position to the permitted range. Batch writes in a single animation frame. Use recent event samples with timestamps to estimate velocity in pixels per second. A long stationary pause should make the release velocity approximately zero.
3. On release, project roughly 120 ms ahead and compare to the midpoint. At 130 px and +400 px/s the prediction is 178 px, enough to collapse. At the same coordinate with zero velocity, return to expanded. Clamp implausible velocities and test short movements that should act as a tap. These thresholds are adjustable for this exercise.
4. On cancellation or unexpected capture loss, restore the last committed position. Clean up exactly once. A normal release may itself cause lost capture. Do not let the cleanup handler reverse a valid release.
5. Commit semantic state once the destination is selected. If the destination hides focused content, move focus to the handle before removing the content from navigation. A keyboard activation must reach both states without a drag. A hidden panel must stop receiving pointer and keyboard input.

## Tune and interrupt a spring

For a unit mass and displacement x from the target, acceleration is −k x − c v. With stiffness k=400 and damping c=40 the system is critically damped. Reducing c to 28 gives a damping ratio of .7 and some overshoot. Keep units consistent. A library may use a different parameterization. Check its actual behavior before translating values.

If implementing a simple bounded model, integrate velocity before position in small substeps, for example at most 1/120 second. Derive elapsed time from animation timestamps. Stop when displacement and velocity are both negligible and snap to the exact destination. After a long hidden-tab interval, reconcile to current state instead of replaying a backlog. Cancel pending frames on unmount. Reversing halfway should begin from the live position and velocity. An abrupt reset to the old endpoint is a failed interaction.

With CSS or the Web Animations API, inspect what owns the final styles. A finished animation retaining its fill can override the next state. On replacement, preserve the visible value if needed, cancel the old effect and make the base styles describe the intended destination. Ignore obsolete completion callbacks. State updates cannot depend entirely on a transition event that may never fire.

## Diagnose the frame that looks wrong

| Observed defect | Likely cause | Test and repair |
| --- | --- | --- |
| First frame jumps | Measurement before font or image dimensions resolve | Reserve dimensions, compare initial and settled bounds and remeasure on resize |
| Content blurs at rest | Fractional transformed text or a scaled parent | Stop scaling text, settle on the final layout and clear unnecessary transforms |
| List stutters as detail opens | Layout reads mixed with writes, expensive backdrop or chart redraw | Record a trace, batch reads, isolate the moving layer, retest before adding promotion hints |
| A mask cuts off the focus ring | Visual clip owns the control | Clip a decorative child and leave the focusable element outside |
| 3D object looks pasted on | Contact, perspective or lighting changes during the move | Track one contact point and one shadow across start, middle and end. Check object depth from a second angle |
| Scrolling retriggers the intro | Visibility drives repeated mount and playback | Preserve state across visibility changes and distinguish re-entry from a new action |

For reduced motion, apply the chosen state immediately, stop inertia and remove parallax. Keep a stable textual or geometric state cue. Change the preference mid-transition and verify the old callback cannot overwrite the new state. Review at normal playback speed, with rapid reversal, interruption, orientation change and background return. A clean screenshot leaves timing untested.
