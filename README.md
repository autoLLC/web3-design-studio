# Web3 Design Studio

**20 skills for designing, building and checking Web3 products.** Start with a rough idea, a screenshot or a working app. The design director picks the relevant skills for the job, from a token mark at 16 pixels to a wallet flow that survives a failed request.

[Download version 2.0.0](https://web3-design-studio.vercel.app/) · [Try the receipt demo](https://web3-design-studio.vercel.app/demo.html) · [Explore the skills](plugins/web3-design-plugin/skills/)

## Install

Choose one edition per app. The ZIPs include the skills and reference files. No wallet or API key is required.

### ChatGPT

1. [Download the OpenAI ZIP](https://web3-design-studio.vercel.app/Web3-Design-Studio-2.0.0-OpenAI.zip) and leave it compressed.
2. Open **Plugins → Add ZIP file** in ChatGPT on the web and select the file.
3. Open Web3 Design Studio and try the prompt below.

ZIP import depends on account and workspace permissions. An imported copy needs a fresh upload for updates. [ChatGPT plugin help](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt)

### Codex

Run these commands in your terminal, one at a time.

```sh
codex plugin marketplace add autoLLC/web3-design-studio
codex plugin add web3-design-plugin@web3-design-studio
```

Start a fresh Codex session in the project you want to work on.

### Claude Code

```sh
claude plugin install web3-design-plugin --marketplace autoLLC/web3-design-studio
```

Start a new session and ask for Web3 Design Studio, or invoke `/web3-design-plugin:web3-design-director`. For a single session, [download the Claude Code ZIP](https://web3-design-studio.vercel.app/Web3-Design-Studio-2.0.0-Claude-Code.zip), extract it and run `claude --plugin-dir ./web3-design-plugin` from the folder containing the extracted plugin.

### Claude chat

[Download the Claude chat ZIP](https://web3-design-studio.vercel.app/Web3-Design-Studio-2.0.0-Claude-Chat.zip). In Claude's **Skills** settings, upload the ZIP as a custom skill and enable it. This edition packages all 20 workflows inside one skill. [Claude custom skills help](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills)

## Try it

> Use Web3 Design Studio to design a mobile rewards page. Make the total open into the transfers that count. Show me how it handles duplicates, an empty round and a failed data source. Use fictional records, label the demo clearly and keep it local.

For a read-only critique, attach a screenshot and ask which single change would make the next action clearer. Browser previews, live data and code execution depend on the tools available in your app.

## Inside the studio

| Job | Skills |
| --- | --- |
| Shape the brief | `web3-design-director`, `studio-brief`, `web3-research`, `reference-mapping` |
| Design the experience | `brand-art-direction`, `creative-sections`, `web3-product-ux`, `motion-direction` |
| Build the product | `component-curation`, `panelui-web`, `web3-site-build`, `solana-engineering` |
| Explain and verify | `onchain-proof`, `onchain-diagrams`, `diagram-design` |
| Refine and release | `anti-ai-design`, `design-finish-gate`, `product-film`, `launch-studio`, `studio-evaluation` |

Browse the [93 PanelUI guides](plugins/web3-design-plugin/skills/panelui-web/references/components.md), [13 component implementations](plugins/web3-design-plugin/skills/panelui-web/assets/components/panelui/) and [diagram examples](plugins/web3-design-plugin/skills/diagram-design/assets/). Sample records are fictional. Verify financial claims against the relevant network and actual accounts before release.

## License

Free to install, use and adapt privately for personal and client projects, including commercial work. Redistribution of the original plugin or modified plugin collections requires separate permission. Third-party material keeps its own terms. See the [license](LICENSE) and [notices](NOTICES.md).
