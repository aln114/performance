# One Prompt: step-by-step guide

Dec 30, 2026

One Prompt is a small tool on this PC: you type one request, and five helper tools work together to give you an answer. It is free and needs no Claude subscription.

## Start it

Everything it needs is already installed on this PC, so you can begin now.

1. Close heavy programs, such as games, your voice cloner and extra browser tabs. The AI runs on your own PC and needs the memory and the graphics card.
2. Open **File Explorer** (the yellow folder icon) and go to `D:\Projects\one-prompt`.
3. Double-click **Ask.bat**. A black window opens with the words ONE PROMPT.
4. Click next to the `>` sign, type what you want in normal words, and press **Enter**.
5. Wait. The first words can take one or two minutes, and a long answer takes a few minutes more.
6. When it finishes, a folder opens with your answer inside.
7. Type another request, or type `exit` and press **Enter** to close.

Your answers are kept in `D:\Projects\one-prompt\results`. Each request gets its own folder, named with the date, the time and your words. The file `answer.md` holds the full answer, and you can open it with Notepad. If the AI wrote any program files, they are saved next to it.

## What happens to your prompt

The tool uses a helper only when it is useful, and it tells you on the screen which ones it used. Think of a school project team, where each member has one job.

| Helper | Its job in the team | When it is used |
| --- | --- | --- |
| graphify | Reads your code folder and makes a map of it | Your prompt names a folder or a file |
| agent-skills | Gives the AI a good method to follow, like a recipe | Your prompt matches one, such as fixing a bug or making a web page |
| ponytail | Tells the AI to keep the code short and simple | Coding prompts |
| OmniRoute | Carries your prompt to the AI and brings the answer back | Every prompt |
| Paperclip | Writes the finished job on a task board | Every prompt that gets an answer |

The AI itself is called `qwen3.5:4b`. It runs inside a program called Ollama on this PC, so your prompt does not go to any website.

## Keep it free

The tool sends your prompts only to the AI on your PC, so there is nobody to charge you. To keep it that way, follow these rules:

- **Never enter card or bank details** for any of these tools. None of them needs it.
- **In OmniRoute, do not add another provider or API key.** An API key is a password that lets a program use an online account, and some accounts charge for each use. Leave only the connection named `one-prompt`.
- **In Paperclip, do not add an agent.** An agent is an AI worker, and it can use a paid AI account. This tool uses Paperclip only as a notice board.
- **On claude.ai, stay on the Free plan.** Do not click Upgrade and do not buy extra usage. If you reach the limit, wait for it to reset.

You still pay for your normal electricity and internet. The AI is already downloaded, so asking it a question uses no internet data.

## Prompts to try

These show the three kinds of request. Type them exactly, then make up your own.

| Type this | What you get | Helpers used |
| --- | --- | --- |
| `explain photosynthesis in two lines` | A short answer | OmniRoute, Paperclip |
| `make a small web page with a button that counts clicks` | A file called `index.html`. Double-click it to open the page. | agent-skills, ponytail, OmniRoute, Paperclip |
| `fix the crash in D:\Projects\my-app` (use the path of your own folder) | Corrected copies of your files, in the results folder | All five |

To get a folder’s path, open the folder in File Explorer, click the address bar at the top, and press **Ctrl+C**. Then right-click in the ONE PROMPT window to paste it.

The tool never changes your original files. Compare its copy with yours first, then replace your file only if you are happy with it.

## Use your free Claude plan

Start your prompt with `claude:` when you want an answer from Claude itself. Claude is smarter than the small AI on your PC.

1. Type, for example, `claude: make a web page for my school club` and press **Enter**.
2. The tool adds the graphify, agent-skills and ponytail help to your prompt and copies it. Then it opens claude.ai in your browser.
3. Sign in to Claude if it asks.
4. Click the message box, press **Ctrl+V** to paste, then press **Enter**.
5. Read the answer in Claude.

This way skips OmniRoute and Paperclip, and the answer stays in Claude instead of the results folder. The [free plan has a limit that resets every five hours](https://support.claude.com/en/articles/8114491-get-started-with-claude), so you may have to wait after many messages.

The tool cannot send the prompt by itself, because [Claude Code does not work on the free plan](https://code.claude.com/docs/en/setup). That is why you paste it.

## Close everything

1. In the ONE PROMPT window, type `exit` and press **Enter**.
2. Find the small Paperclip window on the taskbar and close it with the **X**.
3. OmniRoute stays on quietly in the background. To stop it, press the **Windows** key, type `cmd`, press **Enter**, then type this and press **Enter**:

```
omniroute.cmd stop
```

You do not have to start any of them again yourself. The tool starts OmniRoute and Paperclip when it needs them.

To see your task board while Paperclip is open, go to `http://127.0.0.1:3100` in your browser. Your jobs are under the company named **One Prompt**.

## Fix common problems

| What you see | What to do |
| --- | --- |
| Nothing appears after the line of dashes | Wait two minutes. If it stays empty, close other programs and try again. |
| “Fetch timeout” or “model runner has unexpectedly stopped” | Another program is using the graphics card or the memory. Close it, such as a game or your voice cloner, then ask again. |
| “This answer was cut short” | The end is missing, so do not use its code. Ask again, or ask for something smaller. |
| “Ollama is not ready” | Press the **Windows** key, type `Ollama`, open it, then try again. |
| “The free AI is not on this PC yet” | Type `y` and press **Enter**. It downloads about 3.4 GB, so use Wi-Fi. |
| OmniRoute “did not start” | Restart the PC and open Ask.bat again. |
| Paperclip “skipped” or “could not write the job” | Nothing is lost. Your answer is still in the results folder. |
| “Something went wrong” | Read the words after it, then try once more. If it repeats, send that line to Claude and ask for help. |
| The answer is wrong or odd | Ask again with more detail, or start the prompt with `claude:`. |

## What it cannot do

- It is a small AI, so it makes more mistakes than Claude. Check its facts and its code before you use them.
- It writes files into the results folder. It does not run them, and it does not change your own project folder.
- It does not remember your last prompt. Put everything it needs into each new one.
- It cannot search the internet.
