---
name: web3-product-ux
description: "Design or critique a wallet, swap, trading terminal, token site, rewards, DeFi, NFT, game or agent experience. Use for first action, transaction review, data hierarchy, permissions, status and recovery across mobile and desktop."
---

# Start with the user's decision

For an evidence screen, test missing instruction identity, changed precision and conflicting duplicates in the UI. A disagreement about the same event blocks a settled total. For a chart, align every interactive point with its actual time and price. Scrubbing, a selected row and a keyboard step must set the same cursor. Name the selected time, delta basis and quote unit in text. Verify stale and return-to-latest behavior with input in flight.


Keep analysis read-only unless asked to implement. Use simulated wallet adapters and visibly labeled fictional data for testing. Never request a secret, connect a personal wallet, sign, broadcast or move money in a design exercise.

1. Identify the visitor, their first useful result and the decision they could regret. Choose one [surface](references/surfaces.md). Put the decisive object, control and consequence in view. A disconnected visitor should be able to evaluate the product before being asked to connect.
2. Trace one selected object through overview, detail, review, outcome, receipt and back. Preserve identity, units, route, filters, focus and scroll. In a trading tool reserve stable columns for the book, chart and order. On mobile keep the order context in a compact header and make supporting panels accessible on demand.
3. Map read, connect, authenticate, authorize, sign and submit separately. A connection exposes an account. An allowance or delegation can confer future power. Use explicit verbs and show the precise scope of each approval. Before any proposed wallet handoff use [review and recovery](references/recovery.md).
4. For every number define source, units, rounding, age, missing state and what opens on activation. Show amount and asset together. Keep a small nonzero balance distinct from zero. Align comparable numbers with tabular figures. Provide exact amounts on focus or tap and a text alternative for each chart. Use onchain-proof for verification.
5. Design the revealing action. A tap on a payout should disclose the contributing transfers. A quote change should highlight the changed minimum and require a fresh decision. A filter should update both total and rows from the same snapshot. No ambient movement on the controls where the user commits.
6. Test a valid path and its highest-cost failure. Cover keyboard, coarse pointer, mobile keyboard, narrow landscape, resize, zoom, reduced motion and a slow provider. Check copy and manual selection, visible focus, focus return, non-color status and one accessible announcement per meaningful change. Keep warnings readable throughout transitions.

**Deliver a decision the user can inspect.** For design advice give the proposed screen order, main action, risky edge and next check. For a build provide working states, a narrow and wide capture, and proof of recovery. For an audit record the reproduction and consequence. Flag emulated-only checks.

For an offline regression exercise run `node --test scripts/wallet.test.mjs` with Node 18+ from the skill directory. The [state model](scripts/wallet.mjs) is an example for a single pending intent. It has no wallet, provider, persistence or authorization powers.

For keyboard obstruction, safe areas or wallet browsers, use [the phone layout guide](references/phone-and-shell.md). For changed quotes, interrupted signatures, approvals or conflicting receipts, rehearse [the wallet scenarios](references/wallet-scenarios.md).
