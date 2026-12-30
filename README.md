# One Prompt

One Prompt is a small, free tool for Windows. You type one request in normal words, and an AI that runs on your own PC answers it. Up to five helper tools work together to make the answer better.

This repository also has two beginner guides: one for One Prompt, and one for the five helper tools.

## What it can do

| Type this | What you get |
| --- | --- |
| `explain photosynthesis in two lines` | A short answer |
| `make a small web page with a button that counts clicks` | A file called `index.html` that you can open |
| `fix the crash in D:\Projects\my-app` (use your own folder) | Corrected copies of your files. Your originals are not changed. |
| `claude: make a web page for my school club` | A ready-made prompt to paste into claude.ai |

## How it works

Think of a school project team, where each member has one job. One Prompt calls a helper only when it is useful.

| Helper | Its job | Do you need it? |
| --- | --- | --- |
| [Ollama](https://ollama.com) | Runs the AI (`qwen3.5:4b`) on your PC | Yes |
| [OmniRoute](https://github.com/cheaper-inference/omniroute) | Carries your prompt to the AI and brings the answer back | Yes |
| [Graphify](https://github.com/Graphify-Labs/graphify) | Makes a map of your code folder | Optional |
| [Agent Skills](https://github.com/addyosmani/agent-skills) | Gives the AI a good method to follow | Optional |
| [Ponytail](https://github.com/dietrichgebert/ponytail) | Tells the AI to keep code short and simple | Optional |
| [Paperclip](https://github.com/paperclipai/paperclip) | Writes finished jobs on a task board | Optional |

If an optional helper is missing, One Prompt goes on without it.

## Set it up

You need a Windows PC, [Python 3](https://www.python.org/downloads/), [Node.js](https://nodejs.org) and Ollama. The tool has been used on one PC so far, with Python 3.15 and Node.js 26.

1. On this page, click **Code**, then **Download ZIP**. Right-click the downloaded file and choose **Extract All**.
2. Install Python, Node.js and Ollama from the links above.
3. Open PowerShell and install OmniRoute:

   ```powershell
   npm.cmd install -g --ignore-scripts --include=optional omniroute
   ```
4. Tell OmniRoute to accept connections from your own PC only:

   ```powershell
   setx OMNIROUTE_SERVER_HOST 127.0.0.1
   ```
5. If you want the optional helpers, follow the [five tools guide](guides/guide-five-tools.md). Ponytail and Agent Skills are add-ons for Claude Code, which needs a paid Claude plan or a Claude Console account.

## Use it

1. Open the `one-prompt` folder and double-click **Ask.bat**.
2. Type your request next to the `>` sign and press **Enter**.
3. The first time, it asks to download the AI. It is about 3.4 GB. Type `y` and press **Enter**.
4. Wait for the answer. The first words can take one or two minutes.
5. Type `exit` to close.

Each answer is saved in its own folder inside `one-prompt\results`. For more help, read the [One Prompt guide](guides/guide-one-prompt.md).

If you see an error, look it up in [Errors and how to fix them](TROUBLESHOOTING.md).

## Keep it free

- Do not add other providers or API keys in OmniRoute. Some of them charge money.
- Do not add agents in Paperclip. They can use a paid AI account.
- Never enter card details for any of these tools.

Normal prompts go only to the AI on your PC. Prompts that start with `claude:` go to claude.ai, but only when you paste them there yourself.

## Known limits

- It is a small AI, so it makes mistakes. Check its facts and code before you use them.
- It does not remember your last prompt, and it cannot search the internet.
- A README file written by the AI can be cut short when it contains a code block. The full text is always in `answer.md`.
- Large code files are left out, because the AI can read only a small amount at once.

## What is in this repository

```text
one-prompt/          the tool: ask.py, Ask.bat and Modelfile
TROUBLESHOOTING.md   common errors and how to fix them
guides/              the two beginner guides
gemini-handoff/      notes for continuing this project with another AI assistant
```

If you change `ask.py`, run its self-check from the `one-prompt` folder:

```powershell
py -3 ask.py --selftest
```

## Credits

The helper tools and the AI model belong to their own makers and have their own licences. This repository does not include copies of them.
