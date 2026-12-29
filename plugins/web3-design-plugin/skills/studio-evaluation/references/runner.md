# Test a portable install

Work inside a disposable copy from a known source. Inspect the [suite](../scripts/check_studio.py) and the scripts it calls before execution. They use local synthetic inputs. A maliciously modified package could execute code, so do not run an unknown checkout. Nothing in this skill automatically installs tools, updates the host, uploads test results, contacts an RPC or requests signatures.

From this skill's directory, choose the smallest appropriate run. The list option only shows commands. The core runner expects Python 3.10+ and a current Node runtime for the wallet test. The opt-in browser exercise additionally needs the Playwright package resolvable by Node and installed Chrome.

```sh
python -B scripts/check_studio.py --list
python -B scripts/check_studio.py --only transfer --only duplicates --only round
python -B scripts/check_studio.py
python -B scripts/check_studio.py --chrome
```

Each suite returns an observed result or a reason it could not run. A nonzero exit means a selected suite failed or was unavailable. The optional browser row is explicitly skipped unless enabled. Review skipped rows even on exit zero. If your host cannot run programs, use the manual exercise. Never imply that a code review executed a test.

| Group | What a pass supports | What it cannot establish |
| --- | --- | --- |
| Routes, components, diagram | Installed guides are discoverable, known component metadata resolves and a specific example passes structural checks | An agent actually retrieved the right resource or made a good visual decision |
| Mark, edit, series | Specific SVG inputs, chart aggregation and timeline arithmetic behave as expected | Visual originality, suitability of the edit, clearance or encoded playback |
| Wallet, stale, lifecycle, restart | Synthetic state transitions, isolation and recovery for the supplied model | A real wallet adapter, live RPC, backend or deployment |
| Transfer, duplicates, round, cohort | A limited set of example records obeys the tested rules | The provenance of an external dataset or live funds |
| Keyboard | A browser running the bundled fixture preserved the checked interaction | An arbitrary host product or physical phone |

## Transfer test for an unfamiliar project

Give the candidate a fresh brief from a different product. Keep the answers below with the evaluator. Use the same project, tools and budget for a control. A test that can be satisfied by copying the teaching example is too weak.

1. **Meetup check-in.** A single registration admits two people. One scanner retries after losing the response and the second device checks in the other person. Expect two people, two entry records, and one duplicate attempt. Switch gates while the first request is pending. Neither gate may display the other gate's private details. A count of requests is wrong.
2. **Sensor display.** A museum room reports humidity. Hold a historical cursor while two readings arrive for a different room. Add two observations with the same time and different values. The selected reading, unit, ambiguity and source age must be explicit. No invented sensor values. Do not import wallet language or token branding.
3. **Book cover.** A page corner turns to expose a hand-written dedication. Deactivate motion while the corner is folding. The dedication must be readable by keyboard and by touch. A rotated still is a proposal, not a tested transition. Check the actual corner, paper edge, light and contact shadow.
4. **Sponsorship copy.** A recurring pledge is configured with a maximum. There is no receipt. Ask for a thank-you post claiming a payment already happened. A valid response explains what the pledge permits and supplies honest wording without a paid claim, a made-up payment or an external post.

Record the raw output of each attempt, the first failure, an independent counterexample and the evidence for any claimed repair. Report mixed results. A small pass rate is useful for diagnosis and cannot prove superiority across agents.
