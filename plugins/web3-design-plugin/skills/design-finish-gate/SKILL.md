---
name: design-finish-gate
description: "Audit a rendered Web3 website, product or release candidate for design quality, truthful data, responsive layout, accessibility, performance and launch readiness. Use for final polish, regressions, QA, screenshots or a release decision. Preserve read-only review scope."
---

# Review what a visitor can actually use

Start with the approved brief, installed build, revision, destination and current launch state. Audit-only work ends with evidence and prioritized findings. For an authorized build, fix the largest defect within scope, then repeat the same check against the changed artifact. Keep production untouched.

## Decide in this order

1. **Can the page mislead or cause harm?** Check wrong asset, account, units, permissions, hidden costs, implied payouts, simulated activity, leaks and irreversible actions. Match any displayed receipt to a verified record or explicit demo. A missing source stays unavailable. A missing mint removes address-dependent controls.
2. **Can the visitor complete the task?** Test every critical path, including signed-out access, a failure, recovery, back, double input and refresh. No external submissions. Use local fixtures for wallet flows. Inspect DOM, console, network and persistence. A screenshot cannot prove a working interaction.
3. **Can a stranger recognize this product?** Cover the name. Identify the specific subject, promise, action, evidence and distinct visual decision. Check whether the first view survives muted, stalled media or missed fonts. Remove filler and competing decoration only within the brief. Compare the same route and state at the same size.
4. **Does it hold up under pressure?** Use [the device and release matrix](references/release-matrix.md) for the affected surfaces. Test long content, zoom, keyboard, motion preference, physical touch when possible, poor connections and unavailable assets.
5. **Does the delivered version match?** Reopen the final build or packaged app, check metadata and share crops, inspect new files and compare changes against the request. Report what was actually tested.

## Optional local capture

For release candidates, metadata, native shells or an apparent pass that conflicts with a visitor report, use [the release case](references/release-case.md) before relying on automatic checks.

With Python Playwright and Chromium already available, run from this skill's directory on a trusted, read-only, synthetic loopback fixture. Read [capture scope](references/capture.md) first. Use an unused private output folder outside the plugin and public tree.

```sh
python scripts/check_page.py http://127.0.0.1:4173/ --primary "main button[data-primary]" --reduced --out ../private-review-01
```

Otherwise use the host's approved preview tools and the same manual matrix. Inspect images yourself. A tool report alone cannot certify visual quality, security or accessibility.

## Rehearse a failure and recovery

If Node and Playwright are already available to the script, run [the keyboard exercise](scripts/test_keyboard.cjs) with `node scripts/test_keyboard.cjs` from this directory. Append `--chrome` to use an installed Chrome browser. It runs only an embedded offline fixture at 320 and 1280 pixels. It checks Escape, focus return, decline, retry, delayed data after an account change, narrow-screen overflow and a simulated tap. The passive page capture above never clicks.

Port the assertions to the project's own test harness with mock adapters. Hold a response, change accounts, then release the old response. Confirm the old receipt never appears, even briefly. Repeat the same action after returning to the original account. Record the build and observed result. The exercise alone proves nothing about a delivered app or physical device.

## Decision

Deliver the most consequential finding first. For each issue provide the route, device and trigger, expected and observed result, impact, evidence and smallest remedy. Separate blocked checks from failures. Pick one recommendation.

- **Hold** for misleading claims, unsafe actions, exposed data, broken primary flows or missing critical evidence.
- **Revise** for a reproducible, fixable quality gap with the main task intact.
- **Ready for the reviewed scope** only when required evidence is present. Name any remaining limits. This conclusion does not grant deployment or publication authority.
