# Install Web3 Design Studio

Choose your app. You only need one installation per app. [Open the install page](https://web3-design-studio.vercel.app/)

## ChatGPT

1. [Download the ChatGPT ZIP](https://web3-design-studio.vercel.app/Web3-Design-Studio-2.2.0-OpenAI.zip). Leave it zipped.
2. In ChatGPT on the web, open **Plugins → Add ZIP file** and select the download.
3. In a new chat, type **@** and select **Web3 Design Studio**.

If uploads are missing, check [ChatGPT plan and workspace permissions](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt).

## Codex

Run these two commands in a terminal with Codex CLI installed. The first adds the catalog and the second installs the plugin.

~~~sh
codex plugin marketplace add autoLLC/web3-design-studio
codex plugin add web3-design-plugin@web3-design-studio
~~~

Start a fresh Codex session in your project. Ask for **Web3 Design Studio** by name.

## Claude

1. [Download the Claude ZIP](https://web3-design-studio.vercel.app/Web3-Design-Studio-2.2.0-Claude-Chat.zip). Leave it zipped.
2. Open [Claude Plugins](https://claude.ai/plugins) and choose **Add → Upload plugin**. If your account shows **Customize**, open **Skills → + → Create skill → Upload a skill**.
3. Select the ZIP and enable **Web3 Design Studio**. Start a new chat.

The Claude chat edition groups all 20 guides inside one skill. Claude requires file creation to be enabled. [Claude skill settings](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

## Claude Code

Run this command in a terminal with Claude Code installed.

~~~sh
claude plugin install web3-design-plugin --marketplace autoLLC/web3-design-studio
~~~

Start a fresh session. Type `/web3-design-plugin:web3-design-director` followed by your brief.

## Give it your brief

Describe the site or interface, who will use it and the action that matters. Mention anything to preserve. Say whether you want a finished site, a design direction or a review. Attach a visual reference if you have one.

Uploaded ZIP copies need a new upload for each update. To share the studio, send [the install page](https://web3-design-studio.vercel.app/).
