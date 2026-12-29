# Direct movement from the interaction outward

Start with the static states and identify the one relationship the visitor needs to track. Motion can show origin, continuity, consequence or a shift of attention. If a transition obscures the current amount, delays a decision or appears to simulate network progress, simplify it.

## Select a model

- **Direct manipulation.** Apply displacement from the latest pointer position while the user holds the object. Avoid tweening every move. Transform coordinates into the control's local space. Recalculate bounds after resize. Record a stable offset so grabbing an edge does not pull the center under the finger.
- **Discrete state.** Use a short ease-out when a button adds a check or a menu appears. Start around 100–160 ms for small feedback and 180–260 ms for movement between adjacent panels. Test against the speed of a practiced user. The control responds immediately even when the animation is skipped.
- **Inertial release.** Carry velocity into a bounded spring when release speed changes the physical expectation. Avoid overshoot on values with a literal limit, a fee meter or a commitment control.
- **Scene transition.** Preserve one shared anchor across cuts. Move the camera or the subject first. When both travel, make their relative motion easy to read. Check silhouettes at the midpoint and the final pose.
- **External state.** Tie completion to the received result. Use an indeterminate cue if duration is unknown. A checkmark belongs to the actual completed operation. A successful copy and a settled transaction have different evidence.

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

For an interrupted drag, preserve the current pose and velocity. Determine whether the user intends to finish from displacement projected over a short interval. Avoid velocity-only commits for a consequential action. Release pointer capture and resolve cancellation even when the original target is gone.
