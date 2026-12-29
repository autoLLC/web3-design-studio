[![Web3 Design Studio for ChatGPT, Codex and Claude](.github/studio.png)](https://web3-design-studio.vercel.app/)

**Web3 Design Studio is a free plugin that teaches your AI how to design and test crypto apps.** Give it a screenshot to review, an idea to sketch out or a project to edit. Describe the job in your own words. The agent picks the guides and tests it needs from 20 skills.

### [Choose your app and install →](https://web3-design-studio.vercel.app/)

Pick ChatGPT, Codex, Claude or Claude Code. You’ll see just the steps for that app. There’s no need to download this repository.

## What does the plugin change?

A rewards page says “Paid.” Your users want to know which transfers make up that total. Try asking your agent the same question.

> Design a rewards page for a phone. When I tap the total, show which transfers counted. What should I see if two records disagree?

With a screenshot, the agent can explain what to change and sketch the interaction. With access to your code and a test browser, it can build the screen, try the failure cases and report what it actually tested.

[![Example rewards page with two included transfers totaling 1.50 INK and eight excluded records](.github/receipt.png)](https://web3-design-studio.vercel.app/demo.html)

[**Try the interactive example**](https://web3-design-studio.vercel.app/demo.html) · Choose **Conflicting records**. The page stops showing a total until the conflict is resolved. The records are fictional. No wallet is involved.

<details>
<summary><strong>What else can I ask it to do?</strong></summary>

- **Design a brand.** “Give me two symbols for a token bridge. Show which one I can still recognize as a small wallet icon.”
- **Improve a wallet screen.** “Review this swap before I sign. Can I see the minimum I’ll receive, the fee and when the price expires?”
- **Build a chart.** “Show the exact value under my finger. If the feed goes offline, tell me when it last updated.” [Try the chart](https://web3-design-studio.vercel.app/chart.html)
- **Plan a launch video.** “Plan a ten-second demo that shows the product working with the sound off.”

[Explore all 20 skills and copy a starter prompt](https://web3-design-studio.vercel.app/#skills)

</details>

<details>
<summary><strong>How do agents use the studio?</strong></summary>

Try the [ticket scanner](https://web3-design-studio.vercel.app/gatefold.html) to see how the same receipt rules apply outside crypto. Two gates can scan the same ticket, but it counts once.

The [job map](plugins/web3-design-plugin/skills/web3-design-director/references/jobs.json) covers 36 common requests. For a chart, the agent checks how prices arrive, how a person can inspect an earlier reading and what happens when the feed stops. For a review, it reports issues without changing your code.

[Agent guide](plugins/web3-design-plugin/skills/web3-design-director/references/operator.md) · [Worked examples](plugins/web3-design-plugin/skills/web3-design-director/references/cases.md) · [Run the tests](plugins/web3-design-plugin/skills/studio-evaluation/references/runner.md)

</details>

<details>
<summary><strong>What are the folders above?</strong></summary>

- [`plugins/web3-design-plugin`](plugins/web3-design-plugin/) contains the actual plugin. Each skill has a written guide and may include examples or small programs you can run.
- [`.agents/plugins`](.agents/plugins/) tells Codex where to find the plugin. [`.claude-plugin`](.claude-plugin/) does the same for Claude Code. Both point to the same files.
- [`.github`](.github/) holds the pictures and setup guide for this page. `.gitattributes` keeps file contents consistent across operating systems.

[Installation instructions for each app](.github/INSTALL.md) · [Read the plugin guide](plugins/web3-design-plugin/README.md)

</details>

---

Free for personal and client projects, including commercial work. To redistribute the plugin itself, you need separate permission. [License](LICENSE) · [Third-party credits](plugins/web3-design-plugin/NOTICES.md)
