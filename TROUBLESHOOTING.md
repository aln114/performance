# Errors and how to fix them

Find the message you see in the left column, then do what the right column says. Type the commands in PowerShell.

**Try these first.** They solve many problems:

1. Close heavy programs, such as games and other AI programs. They use the same graphics card and memory.
2. Close One Prompt, run `omniroute.cmd stop`, then open **Ask.bat** again.
3. Restart the PC.

## Errors that really happened

We met these while building and testing One Prompt on one Windows PC.

| What you see | Why it happens | How to fix it |
| --- | --- | --- |
| PowerShell blocks `omniroute`, `paperclipai` or `npm`, often with `running scripts is disabled on this system` | Windows blocks one type of script file | Add `.cmd`: type `omniroute.cmd`, `paperclipai.cmd` or `npm.cmd` |
| Paperclip says `Cannot find module` | Some of its files did not download fully | Run `npm.cmd install -g --ignore-scripts paperclipai` again. The first install took 24 minutes, so give it time. |
| Graphify does not install on Python 3.15 | It does not support that version yet | Run `uv tool install graphifyy` (double **y**). uv used Python 3.12 for it on our PC. |
| No answer, or a timeout message | Another program was using the graphics card, or the PC was too slow for OmniRoute's time limit | Do steps 1 and 2 at the top, then ask again |
| Paperclip opens very slowly, or its board does not open | Memory is nearly full. It once took over 3 minutes. | Wait 5 minutes. Your answer is already saved. |
| Paperclip closes by itself while starting | Part of an older Paperclip was still running | Close its window, restart the PC, then try again |

## Errors you might see

We expect these from reading the tool's code and the guides, but did not record them happening in our tests.

| What you see | How to fix it |
| --- | --- |
| `'py' is not recognized` | Install Python from [python.org](https://www.python.org/downloads/), then open Ask.bat again |
| `not recognized` after installing something | Close PowerShell and open a new window |
| `Ollama is not ready` | Open Ollama from the Start menu. If it is missing, install it from [ollama.com](https://ollama.com). |
| `No free AI is ready` | Read the line above it. If you typed `n` to the download, ask again and type `y`. |
| `[omniroute] did not start` | Run `omniroute.cmd doctor` to look for problems, then restart the PC |
| `Could not connect Ollama to OmniRoute` | Check that Ollama is open, then ask again |
| `This answer was cut short` | Do not use its code, because the end is missing. Ask for something smaller. |
| `[graphify] could not map the folder` | Check that Graphify is installed: run `graphify --help` |
| `skipped: that folder is too big` | Name one project folder, not a whole drive or your user folder |
| `[agent-skills]` or `[ponytail]` says `not found on this PC` | Nothing is broken. These helpers are optional. |
| `[paperclip] skipped` or `could not write the job` | Nothing is lost. Your answer is in the `results` folder. |
| `Something went wrong` | Read the words after it, then try once more |

## Known problems in One Prompt

These are not fixed yet. The full answer is always in `answer.md`, inside the newest folder in `one-prompt\results`.

| Problem | What to do for now |
| --- | --- |
| A README file written by the AI stops at its first code example | Copy the full text from `answer.md` |
| Extra words end up in a file name, such as `index.html _main page_` | Rename the file, for example to `index.html` |
| The screen says `mapped` even though Graphify failed | Look for `could not map the folder` just above it. If it is there, the map failed. |
| If Paperclip has two companies, a job may go to the wrong one (found by reading the code) | Keep only the company named One Prompt |
| A school question is treated as coding, or a coding request is missed | Say it another way. For coding, add a word such as `code`, `app` or `website`. |

## Still stuck?

Run the tool's self-check from the `one-prompt` folder:

```powershell
py -3 ask.py --selftest
```

If it ends with `selftest passed`, the tool's own code is fine, so check Ollama and OmniRoute. If not, copy the last lines and ask someone, or an AI assistant, for help. Remove passwords, keys and your name before you share an error.

More help: [One Prompt guide](guides/guide-one-prompt.md) and [five tools guide](guides/guide-five-tools.md).
