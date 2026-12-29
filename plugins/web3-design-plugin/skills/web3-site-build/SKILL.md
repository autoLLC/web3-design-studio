---
name: web3-site-build
description: "Build or materially redesign a Web3 site, financial app, data dashboard or interactive launch experience from a brief, screenshot or existing repo. Includes front end, service boundaries, isolated tests, recovery, and local preview. Use for implementation requests. Keep advice and audits read-only."
---

# Build one complete interaction

Use the existing stack. If the user needs a planning handoff, return the contract and test below without creating files. For a single visual change, capture its current state and protect everything outside the request. A reveal animation, new provider or account requirement must earn its place.

## Establish the boundaries

1. Inspect applicable instructions, branch and changes, untracked work, package manager, entry points, routes, build scripts, environment *names*, tests and CI. Never print secrets. Open the running version when available and distinguish it from a local checkout.
2. Identify the first visitor, the one decision they can make, the evidence they need and the one action they can finish signed out. Record product facts, data provenance, watermark or demo labeling, exclusions and what requires permission. Use a private project brief only when writing is in scope.
3. Compare two small studies if direction is open. Move the subject, scale and reading path. Favor a recognizably different first screen with the real action reachable during loading. For a dense workbench, begin with the working surface. For a narrative site, begin with the subject and its consequence. Preserve a selected original.
4. Define the smallest demonstrable success and failure. Use [the delivery contract](references/delivery-contract.md) for substantial builds. Protect existing APIs and user edits. Run the roles in order yourself if separate reviewers are unavailable.

## Build through the real boundary

For shared state, start with [the private note case](references/full-stack-case.md). For imported content, exports and LLM tools, use [service boundaries](references/service-boundaries.md). For waterfalls, changing accounts, virtualized rows and mobile input defects, follow [React and touch](references/react-and-touch.md). Choose only the affected path.

- Write a failing regression test for the behavior when the stack permits. Use synthetic local inputs for any action with cost or side effects. Define the client event, server decision, data type, persistent effect if any, acknowledgement, and independently observable result.
- Implement the narrowest full path first. Apply [service and rendering patterns](references/service-and-rendering.md) when connecting data, permissions, forms, React, storage or queues. A public read can often avoid signing, account creation and private infrastructure entirely.
- Implement loading, fresh, empty, unavailable, stale, denied, cancelled, timed out and recovered states where relevant. Protect valid input and focus. Hide any unverified transaction target, asset address and purchase route. Resolve uncertain outcomes before repeating a submission.
- Carry design tokens through typography, tabular values, rows, forms, progressive disclosures, charts and reduced motion. Reserve media space. Keep essential content when scripts, imagery or animation fail. Recompose at phone size. Leave browser zoom and native navigation available.
- If installed, use `web3-product-ux` for wallet boundaries, `onchain-proof` for receipt checks, `solana-engineering` for protocol work or `motion-direction` for the defining interaction. Branch only when needed.

## Verify

For installed apps, apply [desktop shell and React Native checks](references/native.md). For durable writes, run [the SQLite regression](scripts/test_intents.py) with `python -B scripts/test_intents.py` from this skill directory. The offline example uses disposable storage and fake sessions to exercise concurrent duplicates, changed payloads, permission loss, tenant isolation and retry after an uncertain outcome. It reopens connections and simulates worker decisions. It does not authenticate users or deliver external effects. Reproduce the race and a process restart against the project's own disposable database.

Run targeted tests after each correction. For stateful reads, see [the trace exercise](references/trace.md). Replay the synthetic sample with `python scripts/check_states.py references/demo-trace.json` from this skill directory. Then capture a trace from the actual local app using its test harness. A passing sample tests the checker alone.

Run the project's formatter check, lint, types, regression suite and production build where defined. Preview the build on loopback and test the first action by keyboard and touch, narrow and wide. Exercise the failure path, back navigation, refresh, repeated input, unavailable provider, reduced motion, long text and missing media. Inspect the diff and generated outputs. If available, use `design-finish-gate` for the final audit.

Return the working local route or artifact, evidence of one success and one failure, known limitations and how to restore the prior behavior. Leave production, credentials, deployments, cloud previews and real wallet actions untouched unless separately authorized.
