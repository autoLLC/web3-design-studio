# Build an edit from durations, captions and safe areas

Use this when the brief arrives in seconds, the editor needs frames and the proof depends on keeping a label attached to a moving subject. This is a local planning pass. It does not render footage, generate speech, license audio or detect what appears in a clip.

## Choose the edit before laying down clips

Pick the film’s single job. For a useful product, a short tutorial can earn a save. For a visual mystery, an unresolved question can earn the reveal. An unproven promise has no place in either. A serious data discrepancy can be an excellent hook if it resolves through an observable action.

| Situation | Edit to try | Change course when |
|---|---|---|
| One gesture explains everything | Ten-second demonstration | The shortest honest wait and readable outcome exceed ten seconds |
| Viewers need context to understand why the result matters | 30–45 second walkthrough | Most seconds are introducing unrelated features |
| Curiosity and availability happen on different dates | Paired teaser and reveal with separate endings | The reveal has nothing new to demonstrate |
| A supplied clip must improve without a reshoot | Edit around a visible event and preserve original sequence | The source misses the actual input or proof. Request the missing shot or narrow the claim |
| Editorial review only | Timestamped interventions and why each matters | Do not spend production time rendering a replacement |

## Two ten-second studies

A direct tutorial can open on a result for 30 frames, follow the input for 75, inspect evidence for 105, place the name and action for 60 and hold the final image for 30. At 30 fps the exclusive boundaries are 0, 30, 105, 210, 270 and 300. The name can remain visible through the final hold. If the first frame previews a later outcome, make the jump back clear. Avoid implying the outcome existed before input.

The [included alternative](inspection-plan.json) opens with an expired quote and makes the age the surprise. It uses boundaries 0, 39, 114, 186, 252 and 300. The last 48 frames carry a single familiar verb. A long destination deserves time from an earlier beat. Keep “Synthetic data” attached throughout the film as an independent persistent layer. The sample speech entry demonstrates subtitle timing for a hypothetical recording. Remove it for a silent cut. In both studies use the shortest structure that preserves meaning.

## Compile without an editor

From this skill's root, run Python 3.10 or later. The [planner](../scripts/plan_edit.py) reads one trusted local JSON file. Its output is text. Use new private paths for shell redirection because an existing file can be overwritten.

```sh
python -B scripts/plan_edit.py references/inspection-plan.json
python -B scripts/plan_edit.py references/inspection-plan.json > review-shots.json
python -B scripts/plan_edit.py references/inspection-plan.json --vtt > review-speech.vtt
```

Use a UTF-8 terminal for redirected files. An edit sheet is useful even without FFmpeg. With an actual constant-rate master, supply the resulting sheet to [the media checker](inspection.md) as its shots input. For the example expect 300 frames, an answer beginning at 114 and speech from 3.900 to 5.980 seconds.

- Set the rate to a number or fraction string such as `"30000/1001"`. Enter target duration and segment durations in whole milliseconds. The tool rounds cumulative boundaries to the nearest frame, ties to even. It rounds each entrance and exit up to protect reading time. Segment IDs must be unique. The source identifies an authorized capture or graphic in your own private ledger.
- Enter bounds as left, top, right and bottom percentages of the final frame. Give whole numbers, rounding outward around the subject, text, state label and any pointer. Cover the full excursion during the readable part. Estimate the safe rectangle from the intended player, captions and controls. The supplied rectangle is fictional. Check nonrectangular overlays on the actual device. Compile one plan per crop.
- `inMs` covers time before type is fully settled. `outMs` covers time after readability ends. One segment assumes one continuous stable interval. Split it if anything obscures the claim in between. `syncMs` is an optional absolute event time on a cleared track. An offset outside two frames asks for review. A deliberate pause can be correct.
- Optional speech uses actual words and relative start and stop times within one shot. Split long captions manually at natural phrase breaks. This simple export handles one cue per segment. Include meaningful sounds as captions when they matter. Check screen-reader alternatives, placement, line lengths and real timing in the player.
- Exit 0 means no bounds issue. Read review notes separately. Exit 1 means the proposed composition crosses the declared safe area. The JSON report pinpoints the shot and subtitle export is withheld. Exit 2 means unusable input, including missing speech in subtitle mode. Do not ship empty redirected files.

If tools are unavailable, add durations by hand, multiply each cumulative time in seconds by fps and round once per boundary. Count frames between the completed entrance and first obscured exit. Read the overlay aloud at normal speed. Shorten it or extend the hold if you race the cut.
