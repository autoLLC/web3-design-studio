---
name: component-curation
description: "Choose, evaluate or adapt components for a Web3 app, agent interface, trading terminal or dashboard. Covers UI libraries, controls, charts, timelines, data adapters and the choice between reuse and a custom build."
---

# Start from a task and a data contract

For a new website or full redesign, apply the [required website direction](../web3-design-director/SKILL.md) before using this specialty. For a focused request stay within that request.

Write what must change when someone interacts. Identify the existing stack, design tokens, rendering model, localization, data source and browser support. Search installed components first. A component with the right appearance but the wrong interaction model is a poor match.

1. **Choose the primitive.** Exact comparison needs a table. Direction over time needs a chart with units, period and accessible values. A percentage needs a real numerator and denominator. A transaction needs an inspectable record. A piece of static information needs no hover affordance.
2. **Shortlist at most two sources.** Consult the [library map](references/libraries.md) only for the missing piece. For PanelUI React projects use the panelui-web skill when available. Verify actual import paths, versioned props, server/client constraints, dependencies, accessibility, licensing and bundle impact. If access is absent, implement a native alternative and identify it honestly.
3. **Specify the boundary.** Start from [data and interaction contracts](references/contracts.md). Keep network reads, arithmetic and user permissions outside presentational components. Reject incompatible identity. Define units, exact amount, display precision, timestamp, source and selection key. Clear all example content from production. Never expose credentials in the client.
4. **Build one vertical path.** Compose from the product's navigation, typography, radius, density, separators, color roles and feedback. Carry the same object through selection, detail, receipt and return. Retain action labels, keyboard paths, visible focus and readable failure messages. Keep a real table alternative to a canvas chart.
5. **Verify in the consuming app.** Inspect one busy and one broken view on desktop and phone. Test keyboard, rapid selection, delayed responses, dropped service, text zoom and motion preferences. Check the build and runtime console. Compare bundle and rendering cost if the choice adds machinery.

If asked for curation only, return the chosen component, reason, alternatives rejected, source, rights status, adapter and test plan. If asked to implement, show its real import or local file, a rendered state, an exercised action and any remaining limitation. Never promise that a reference gallery, account or paid block comes with this plugin.

For ambiguous controls, competing kits or searchable recipient selection, use [the selection guide](references/system.md).
