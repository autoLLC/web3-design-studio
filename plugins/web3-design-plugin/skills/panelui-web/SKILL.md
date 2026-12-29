---
name: panelui-web
description: "Use PanelUI in React web projects to build charts, trading or analytics panels, exchanges, currency controls, timelines and interactive dashboards. Resolve exact APIs and compatible dependencies before integrating. Does not target React Native."
---

# PanelUI for web products

Build the smallest control that answers the question. Respect the project’s existing system. Do not switch its stack or add PanelUI just to achieve a color or radius. A request to review, suggest or plan is read-only.

## Choose the view

Open the [offline price inspector](examples/price-inspector.html) in a browser to try inspection, range selection and stale or missing observations with fictional data. It runs in plain HTML and JavaScript. Use the [React mapping](references/recipes.md) to reproduce its behavior with the bundled component sources.

| What the visitor needs | Start here | Avoid |
|---|---|---|
| Enter a precise amount or compare a quote | [Currency input](references/components/currency-input.md) and [Exchange](references/components/exchange.md) | Floating-point settlement math, silent rounding or two simultaneous input owners |
| Inspect a moving price | [Live line](references/components/live-line-chart.md) for samples, [candlesticks](references/components/candlestick-chart.md) for intervals | Filling gaps with zero or mixing pools |
| Find a contributor to a total | [Table](references/components/table.md), [Timeline](references/components/timeline.md) and [Sheet](references/components/sheet.md) | Mixing pending and settled records |
| Compare proportions | [Sankey](references/components/sankey-chart.md) for conserved units, [range meter](references/components/range-meter.md) for a bounded domain | Invented denominators, unlabeled other flows |
| Show a change | [KPI](references/components/kpi.md) or [rolling number](references/components/rolling-number.md) plus exact text | Counting up on every mount or animating an unavailable amount |
| Inspect or authorize work | [Inspector](references/components/inspector.md), [Dialog](references/components/dialog.md), [Alert dialog](references/components/alert-dialog.md) | Hiding cost, permissions or cancel behind animation |

For all 93 guides open [the index](references/components.md), then only the chosen guide. Look up options offline with `python -B scripts/pick.py chart`. Use [recipes](references/recipes.md) for data contracts, theming and failures.

## Integrate

1. Inspect package manager, lockfile, React and Tailwind versions, aliases, render boundary and existing imports. Check [setup](references/setup.md) and [theme](references/theming.md). Test against installed declarations. Reference snapshots can predate the installed version. Keep the existing package or registry strategy. Review any dependency or network operation first. Treat command snippets as examples.
2. Prefer installed code. Thirteen [source snapshots](references/snapshot.json) are under assets/components/panelui with their [MIT notice](LICENSE). `python -B scripts/pick.py timeline --source` resolves files and prerequisites without installing anything. Inspect the actual implementation. For local copies, preserve the notice, include the listed support files, map the project alias, and reconcile CSS tokens and package versions. For other components use the project's normal registry or package workflow if available. If missing, build a labeled native fallback when appropriate and say which implementation was used.
3. Use one typed adapter. Keep integer base units behind exact decimal text. Chart coordinates may use bounded display numbers. Keep original values available in a table. A render cannot authorize transfers. Derive all progress, copy feedback and success states from real outcomes.
4. Render a meaningful stable state first. Theme focus, selected, hover, active, disabled, pending and error together. Make updates legible without movement. Give live charts a pause control and a textual summary. Verify overflow, keyboard and touch, rapid changes, late data and reduced motion. Confirm actions through the real handler.
5. For a build, report the source path, component, interaction checked and evidence. For advice give the smallest mapping, trade-offs and fallback. Never claim that a guide or screenshot proves installation.

Source guides and snapshots courtesy of PanelUI, under the included MIT notice. See [web documentation](https://panelui.dev/docs/web) and [upstream](https://github.com/panel-ui/PanelUI).

For trades, OHLC charts or feed changes, use [the candlestick integration guide](references/chart-integration.md) with its [offline adapter](scripts/series.mjs) and [regression tests](scripts/series.test.mjs).
