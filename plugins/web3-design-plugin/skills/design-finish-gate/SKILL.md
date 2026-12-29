---
name: design-finish-gate
description: "Review and refine a rendered Web3 design. Check visual identity, composition, attention, expressive motion, typography, usability, accessibility and responsive art direction. Reviews stay read-only."
---

# Review what a visitor can actually use

For a new website or full redesign, apply the [required website direction](../web3-design-director/SKILL.md) before using this specialty. For a focused request stay within that request.

Start with the approved brief, installed build, revision, destination and current launch state. Audit-only work ends with evidence and prioritized findings. For an authorized build, fix the largest defect within scope, then repeat the same check against the changed artifact. Keep production untouched.

## Visual acceptance is mandatory for a full site

Review the real render. Start with the wide and phone opening together at equal physical viewing size, then inspect them at native scale. Check 1440 × 900, 375 × 812 and a short 375 × 667 view where possible. Add tablet, landscape, narrow 320 width and enlarged text where layout changes. Use project-specific breakpoints too. Viewport simulation is distinct from physical-device evidence.

- **First glance.** Mute it and cover the brand. Locate the subject, the intended first action and the project's current status. If changing the name could sell an unrelated project, the underlying composition needs work. On a tool judge the actual task, reading order and precision.
- **Artwork and type.** Inspect silhouette at thumbnail size and edges at full size. Check the contour, joins, perspective, material, lettering, line breaks, optical spacing, action contrast and fallback font. Remove visual noise that competes for the same focal point. A good headline cannot rescue placeholder art.
- **Through the change.** Watch normal-speed playback, then examine contact, an intermediate state, settlement and the return path. Check the attention handoff, causal response, image sharpness, legibility and frame continuity. Scrub backwards, change target and skip to the end. If all that changed was an image index, identify and repair the missing consequence on an immersive site.
- **At the end.** The action must resolve the opening premise and leave a stable, readable state. Verify the keyboard and touch paths, focus return and an ordinary way out. Disabled motion or missing media must leave the same useful destination accessible.
- **Repair the largest miss first.** Under build authority, correct the failed decision and compare the same views again. A new palette cannot fix an interchangeable composition. In review mode report the precise failing view and smallest repair without edits. Never claim visual approval from source inspection, a test count or a self-assigned rating.

## Check the working surface

1. **Can the page mislead or cause harm?** Check wrong asset, account, units, permissions, hidden costs, implied payouts, simulated activity, leaks and irreversible actions. Match any displayed receipt to a verified record or explicit demo. A missing source stays unavailable. A missing mint removes address-dependent controls.
2. **Can the visitor complete the task?** Test every critical path, including signed-out access, a failure, recovery, back, double input and refresh. No external submissions. Use local fixtures for wallet flows. Inspect DOM, console, network and persistence. A screenshot cannot prove a working interaction.
3. **Can a stranger recognize this product?** Cover the name. Identify the specific subject, promise, action, evidence and distinct visual decision. Check whether the first view survives muted, stalled media or missed fonts. Remove filler and competing decoration only within the brief. Compare the same route and state at the same size.
4. **Does it hold up under pressure?** Use [the device and release matrix](references/release-matrix.md) for the affected surfaces. Test long content, zoom, keyboard, motion preference, physical touch when possible, poor connections and unavailable assets.
5. **Does the delivered version match?** Reopen the final build or packaged app, check metadata and share crops, inspect new files and compare changes against the request. Report what was actually tested.

## Optional local capture

Confirm the installed build, metadata and public destination match the reviewed version.

With Python Playwright and Chromium already available, run from this skill's directory on a trusted, read-only, synthetic loopback fixture. Read [capture scope](references/capture.md) first. Use an unused private output folder outside the plugin and public tree.

```sh
python scripts/check_page.py http://127.0.0.1:4173/ --primary "main button[data-primary]" --reduced --out ../private-review-01
```

Otherwise use the host's approved preview tools and the same manual matrix. Inspect images yourself. A tool report alone cannot certify visual quality, security or accessibility.

## Decision
Deliver the most consequential finding first. For each issue provide the route, device and trigger, expected and observed result, impact, evidence and smallest remedy. Separate blocked checks from failures. Pick one recommendation.

- **Hold** for misleading claims, unsafe actions, exposed data, broken primary flows or missing critical evidence.
- **Revise** for a reproducible, fixable quality gap with the main task intact.
- **Ready for the reviewed scope** only when required evidence is present. Name any remaining limits. This conclusion does not grant deployment or publication authority.
