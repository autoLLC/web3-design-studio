# Web3 Design Studio 2.1

Twenty skills for turning a rough Web3 idea into a working, recognizable product with inspectable evidence. Start in plain language. Try a focused review on something you already have.

> Look at my mobile rewards page. Identify the biggest barrier to understanding who was actually paid. Give me a read-only critique with evidence.

> Use the attached chart for cursor behavior only. Preserve my layout and theme. Build the interaction, test keyboard and touch, and show a failed feed.

> Turn this rough note into a design brief. Pick a distinctive visual concept, describe the first useful action and give me the test most likely to expose a bad assumption.

## For an agent starting without project history

Begin with [the director](skills/web3-design-director/SKILL.md), identify the requested task and open just the matching specialist guides. The [agent guide](skills/web3-design-director/references/operator.md) explains how to keep the client, service and review passes consistent. The [36 job routes](skills/web3-design-director/references/jobs.json) work as a reading map even without code execution. Use [worked examples](skills/web3-design-director/references/cases.md) to decide what to change after feedback.

For a dependable install check, see the [offline suite](skills/studio-evaluation/references/runner.md). The optional local index answers queries without sending the project to a service. Run from the plugin root.

```sh
python -B skills/web3-design-director/scripts/studio.py route receipt --mode build
python -B skills/web3-design-director/scripts/studio.py find "stale response" --job chart
python -B skills/studio-evaluation/scripts/check_studio.py --list
```

## Choose a path

[Design director](skills/web3-design-director/SKILL.md) selects just the relevant skills. For a direct request, begin with a specialist. Access to other skills depends on the client. Each skill includes instructions usable by itself.

| Phase | Guides |
|---|---|
| Decide | [Brief and prompt](skills/studio-brief/SKILL.md), [research](skills/web3-research/SKILL.md), [references](skills/reference-mapping/SKILL.md) |
| Design | [Brand](skills/brand-art-direction/SKILL.md), [composition](skills/creative-sections/SKILL.md), [wallet and product UX](skills/web3-product-ux/SKILL.md), [motion](skills/motion-direction/SKILL.md) |
| Implement | [Components](skills/component-curation/SKILL.md), [PanelUI](skills/panelui-web/SKILL.md), [full stack](skills/web3-site-build/SKILL.md), [Solana](skills/solana-engineering/SKILL.md) |
| Explain | [Receipts](skills/onchain-proof/SKILL.md), [financial flow diagrams](skills/onchain-diagrams/SKILL.md), [diagram library](skills/diagram-design/SKILL.md) |
| Finish | [Design cleanup](skills/anti-ai-design/SKILL.md), [release checks](skills/design-finish-gate/SKILL.md), [launch materials](skills/launch-studio/SKILL.md), [product film](skills/product-film/SKILL.md), [evaluation](skills/studio-evaluation/SKILL.md) |

## Try the tools

- [Explore a price chart](skills/panelui-web/examples/price-inspector.html) with a finger or the keyboard. Switch the data feed off to test how the label changes. This browser example uses plain JavaScript. The [React guide](skills/panelui-web/references/recipes.md) shows how to use the included PanelUI sources.
- [Test reversible motion](skills/motion-direction/assets/selection.html) by changing selection mid-transition. Check focus with Escape and turn on reduced motion.
- [Review a withdrawal screen](skills/anti-ai-design/references/field-guide.md) against specific failure cases. Start with the fee and amount the person will actually receive.

## Start locally

Open [the receipt exercise](skills/studio-evaluation/assets/inspect.html) in a browser. Try the controls, then inspect the [ten fictional rows](skills/onchain-proof/fixtures/receipts.json). The [diagram gallery](skills/diagram-design/assets/index.html) and [PanelUI index](skills/panelui-web/references/components.md) are local resources. Visual examples illustrate techniques and must not be presented as actual activity.

The core workflows need only a skill-capable host. The following are optional manual checks from the package directory. Use the project's available Python 3.10+ interpreter and Node 20+.

```sh
python -B skills/panelui-web/scripts/pick.py --check
python -B skills/onchain-proof/scripts/test_receipts.py
python -B skills/onchain-proof/scripts/test_transfer.py
python -B skills/web3-site-build/scripts/test_intents.py
python -B skills/brand-art-direction/scripts/test_mark.py
python -B skills/web3-research/scripts/test_cohorts.py
node --test skills/web3-product-ux/scripts/wallet.test.mjs
python -B skills/diagram-design/scripts/self_check.py --offline skills/diagram-design/assets/example-process.html
```

Browser capture tools need Playwright and an installed browser. Encoding and video inspection use FFmpeg and ffprobe. Source components need their documented dependencies and project styles. These are optional tools, not installed by the package. Restricted hosts may support guidance without code execution, local previews, browsing or independent agents. Never mark unrun checks as passed. Native app and wallet testing require separate, appropriate environments.

## Installation

- **OpenAI clients.** Use the Agent Plugins archive for compatible distribution and the installed plugin's design director. Other clients can load the individual skill directories if they support the Agent Skills standard.
- **Claude Code edition.** Extract the matching archive and run `claude --plugin-dir ./web3-design-plugin` from the parent directory for one session. Try `/web3-design-plugin:web3-design-director` followed by a request. A separately distributed marketplace can provide persistent installation.
- **Claude chat edition.** Upload its dedicated single-skill archive in the custom skills interface. Enable it and ask for Web3 Design Studio. Inside that edition, use the modules directory and its GUIDE.md files. Use one edition per host to avoid duplicate routes.

## Boundaries

No account, wallet, payment, remote service or API key is bundled. No automatic installation, analytics, hooks or data collection service. The host and optional tools have their own policies. Scripts operate on explicitly chosen inputs and can write outputs when called. Read them before use. Keep private data out of online tools and public artifacts. Use authorized sources. Do not treat a creative review as an audit of real funds, a protocol guarantee or financial advice. Public submission, hosting, signing and spending require separate authority.

[Project use and adaptation](LICENSE) is free. Redistribution of the original plugin is reserved. See [notices](NOTICES.md) for included third-party material and modifications.
