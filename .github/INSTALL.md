# Install Web3 Design Studio

Pick the app you use. Install once per app. You do not need to download the repository or connect a wallet.

## ChatGPT on the web

1. [Download the ChatGPT ZIP](https://web3-design-studio.vercel.app/Web3-Design-Studio-2.1.0-OpenAI.zip). Leave it zipped.
2. In ChatGPT on the web, open **Plugins** and choose **Add ZIP file**. Select the file you downloaded.
3. Open **Web3 Design Studio** and send the [first request](#first-request) below.

ZIP import depends on your account and workspace permissions. If the button is missing, check [OpenAI’s requirements](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt). Imported copies need a new upload for each update.

## Claude on the web

1. [Download the Claude ZIP](https://web3-design-studio.vercel.app/Web3-Design-Studio-2.1.0-Claude-Chat.zip). Leave it zipped.
2. Open **Customize → Skills**. Choose the option to upload a skill and select your ZIP.
3. Enable Web3 Design Studio and code execution. Start a new chat and send the [first request](#first-request).

Claude shows **one** skill in this edition. It contains the same 20 guides inside it. See [Claude’s skill requirements](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills) for access settings.

## Codex

With the Codex CLI installed, open a terminal. This command tells Codex which GitHub repository contains the studio.

```sh
codex plugin marketplace add autoLLC/web3-design-studio
```

This command installs the plugin from that repository.

```sh
codex plugin add web3-design-plugin@web3-design-studio
```

Start a new Codex session in your project and send the [first request](#first-request).

## Claude Code

With Claude Code installed, open a terminal. This command adds the studio’s GitHub marketplace and installs its plugin.

```sh
claude plugin install web3-design-plugin --marketplace autoLLC/web3-design-studio
```

Start a new session. Type `/web3-design-plugin:web3-design-director` followed by your request.

<details>
<summary>Use Claude Code for one session without adding a marketplace</summary>

[Download the Claude Code ZIP](https://web3-design-studio.vercel.app/Web3-Design-Studio-2.1.0-Claude-Code.zip) and extract it. In the folder that contains the extracted `web3-design-plugin` directory, run the following command.

```sh
claude --plugin-dir ./web3-design-plugin
```

</details>

## First request

> Use Web3 Design Studio. Review this screenshot of my app. Tell me what someone can do here, what might confuse them and the first change you’d make. Leave my files untouched.

Attach a screenshot you have permission to share. Remove private addresses, account details and credentials. If your agent can’t see the image, describe the screen instead.

[Return to the project](../README.md)
