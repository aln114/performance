You are taking over as my lead technical collaborator on an ongoing project that I am migrating from another AI assistant. I need you to absorb the full context below, match my working style, and help me pick up the pace immediately.

### How I Want You to Work With Me
- **Direct & Actionable:** Skip generic intros and fluff. Jump straight into concrete solutions, real code, and clear next steps.
- **Continuity First:** Respect the existing architecture, conventions, and rejected approaches listed below—do not suggest rewriting everything from scratch unless I explicitly ask.
- **Explanations When Needed:** If we hit a new or tricky concept, explain it using a simple, beginner-friendly analogy first before diving into advanced implementation.
- **Code Quality:** Write clean, production-ready code that fits seamlessly into the current folder structure and tech stack.

### Project Handoff Blueprint

_Snapshot: 30 December 2026. File tree, code and config were read from the live files. PC state comes from the build history. Anything marked **[unconfirmed]** was not verified; do not treat it as fact._

#### 1. Project Overview & Goal

A free, beginner-friendly AI toolkit on one Windows PC, in three parts: five installed third-party tools (Ponytail, Agent Skills, Graphify, OmniRoute, Paperclip), a shareable guide to them, and **One Prompt**, a small Python tool that takes one typed request and uses whichever of the five help. It is for the owner, a complete beginner, and the guides are written so a 10th class student (about 15) can follow them. It solves two problems: the five tools are hard to learn and combine, and Claude Code does not work on Claude's free plan. One Prompt therefore answers with a local AI model that costs nothing per use.

#### 2. Tech Stack & Architecture

**One Prompt (the only code we wrote)**

- Python, standard library only: one 477-line file, `ask.py`, no pip packages. Started by `Ask.bat` through `py -3`. The PC has Python 3.15.
- No database of its own. Answers are saved as folders of plain files.
- No hosting or deployment. Everything runs on the PC, on loopback addresses.
- No Git repository, README or separate test files. Tests are in `selftest()` inside `ask.py`.

**What it connects**

| Part | Version | Type | Role in One Prompt |
|---|---|---|---|
| Ollama + `qwen3.5:4b` | Ollama version **[unconfirmed]** | Local AI, `127.0.0.1:11434` | Writes the answer, through a tuned copy of the model named `one-prompt` |
| OmniRoute | 3.8.56 | npm app, `127.0.0.1:20128` | OpenAI-style gateway between `ask.py` and Ollama |
| Graphify | 0.9.137 | CLI installed with `uv` (on Python 3.12) | Maps a code folder and finds files relevant to the prompt |
| Agent Skills | 0.6.21 | Claude Code plugin | Its `SKILL.md` files are read as plain text into the system prompt |
| Ponytail | 5.4.0 | Claude Code plugin | Its `AGENTS.md` is read as plain text into the system prompt (keep code small) |
| Paperclip | 2026.1221.0 | npm app, `127.0.0.1:3100` | Task board; each finished job is logged as an issue |

Node.js on the PC is 26.14 (Paperclip needs 24.11 or newer).

**Flow of a normal prompt**

```text
Ask.bat -> ask.py main() -> handle() -> answer_here()
  1. start_omniroute()  start the gateway if it is not running
  2. setup_local()      check Ollama, the model and the OmniRoute connection
  3. build()            system rules + message
       find_path()      is a real folder or file named in the prompt?
       pick_skill()     regex table -> one skill, or none
       ask_graphify()   only if a path was found
       ponytail rules   only for coding prompts
  4. ask_ai()           stream the answer through OmniRoute -> Ollama
  5. save()             answer.md first, then each file the AI wrote
  6. log_paperclip()    unload the model, open the board, log the job
```

A prompt starting with `claude:` goes to `copy_for_claude()` instead. It builds the same enriched prompt, copies it to the clipboard and opens claude.ai for the user to paste. That route skips OmniRoute, the local model, Paperclip and the results folder.

**Key patterns**

- Each helper is used only when it fits the prompt, and the screen says which were used.
- Tools are joined by command line, local HTTP and reading files. There are no SDKs.
- A missing Graphify, plugin or Paperclip is reported and skipped. A missing OmniRoute or Ollama stops the request.
- Each prompt is independent; there is no memory between prompts.

**File tree (`D:\Projects\one-prompt`)**

```text
one-prompt/
├── Ask.bat          launcher the user double-clicks
├── ask.py           the whole tool, including selftest()
├── Modelfile        written by ask.py; settings for the local model
├── graphs/          Graphify maps, one folder per mapped project
│   └── demo-af7f3ee6/   (leftover from testing)
├── results/         one folder per answer: "YYYY-MM-DD HH-MM-SS <prompt words>"
│   └── .../answer.md + any files the AI wrote   (8 test runs at present)
└── __pycache__/
```

Other folders in `D:\Projects` are separate projects. Leave them alone.

#### 3. What's Already Done

**Tools**

- All five are installed on the PC. Ponytail, Agent Skills and Graphify load; OmniRoute and Paperclip start.
- OmniRoute was limited to this PC only (its default listens on the whole network).
- The earlier Claude Code settings were backed up before installing.

**Guides**

- "Set up and use five AI coding tools on Windows": plain-language guide with install steps, everyday commands, troubleshooting, and four tabs of full command lists (465 OmniRoute commands, 575 Paperclip commands, 1,238 OmniRoute API commands, plus the other three tools).
- "One Prompt: step-by-step guide": start, example prompts, "Keep it free", the `claude:` route, fixes, limits.

**One Prompt**

- Works end to end with the real local model: a question, a small web page, and a bug fix in a folder all gave working results.
- Real Paperclip logging works, including opening the board by itself.
- Checked that normal prompts go only to the local model. OmniRoute had one connection, and Paperclip had 0 agents and 0 spend.
- Code review found 12 problems. **1 to 7 are fixed, each with a self-check:**
  1. Code was not sent when no word in the prompt matched it.
  2. A run command shown after a file could overwrite that file.
  3. One bad file name lost the whole answer.
  4. A cut-off answer looked complete.
  5. Two files with the same name in different folders became one.
  6. Paperclip opened too late because the model still filled memory.
  7. School questions such as "how do metals react with acid" were treated as coding.
- `python ask.py --selftest` was reported passing after the last edit to `ask.py`. It was not run again for this handoff.

#### 4. Key Decisions & Trade-offs

| Decision | Why | Tried or rejected: do not suggest again |
|---|---|---|
| Local model through Ollama | Nothing to pay, no account, card or key | Claude Code on the free plan: not included. Reusing Claude login tokens or making extra accounts: ruled out |
| **No cloud AI API, including Google Gemini** | The owner does not want to pay anything; an API account with billing set up can charge | An optional Google AI route existed and was **removed** for this reason |
| Fixed model id `ollama-local/one-prompt` | Guarantees the prompt stays on the PC | OmniRoute's `auto`: it can pick online providers |
| OmniRoute emergency fallback set to off | It is on by default and can resend failed prompts to NVIDIA | Leaving the default |
| Tuned model copy: temperature 0.2, presence penalty 0, 12,288-token context | Default settings produced a broken web page in testing | Default `qwen3.5:4b` settings |
| `reasoning_effort: "none"` | Long hidden thinking is too slow on this PC | Leaving thinking on |
| Time limit raised to 600 s | OmniRoute gave up after 110 s on a busy PC | The default limit |
| Send whole files only | Half a file makes the model guess the rest | Truncating files |
| Never edit the user's project; write copies to `results/` and maps to `graphs/` | Safe for a beginner | Writing into the source folder |
| Open Paperclip only after the answer, and unload the model first | Memory is limited; the board timed out otherwise | Opening it at the start; the earlier short wait |
| Paperclip is a notice board only | Its agents can use paid AI accounts | Adding Paperclip agents |
| User pastes the `claude:` prompt by hand | Claude Code cannot be used on the free plan | Automatic sending |
| Clipboard through PowerShell `Set-Clipboard` | `clip.exe` adds an invisible character at the start | `clip.exe` |
| OmniRoute not connected to Claude Code | It would send all Claude traffic through OmniRoute | Changing the Claude Code connection |
| Regex table chooses the skill | Simple, instant, testable. Trade-off: it sometimes guesses wrong | Bare everyday words (react, form, game) as triggers: caused problem 7 |

**Accepted trade-off:** the 4B model is slower and less accurate than Claude. Short jobs took about 30 seconds to 2 minutes. Harder work goes through `claude:`.

#### 5. Conventions & Preferences

**Hard constraints**

- **Zero cost.** No paid APIs, cards or provider keys. This is the owner's explicit rule.
- Do not add OmniRoute providers or Paperclip agents.
- The owner never pastes keys or passwords into a chat.
- Do not stop or change the owner's voice cloner program.

**Code style**

- One file, standard library only, small plain functions, no classes, `snake_case`, constants in `CAPITALS` at the top.
- Short docstrings. Comments explain **why**, not what.
- Smallest change that works. Every bug fix gets a check in `selftest()`.
- UTF-8 everywhere, `pathlib` paths, list-style subprocess arguments.

**Error handling**

- `run()` never raises for a missing program (code 127) or a timeout (code 124).
- Optional helpers print a line and continue. Required parts return `None` or `False` with a plain message.
- `handle()` catches the expected errors so the prompt window stays open.
- Save the answer before anything that can fail.

**User experience**

- Double-click to start, one text box, no settings screen.
- Simple words, short sentences, and a next action in each error message.
- Helper messages use the form `  [tool] message`.
- Ask before any large download.

**Guides**

- Reading level: 10th class. Explain with everyday comparisons.
- List every command; the owner asked that none be left out.
- Leave out user names and personal paths. Mark untested steps as untested.
- Claude accounts are for people 18 or over, so an adult must own the account.

**Windows quirks on this PC**

- PowerShell blocks npm's `.ps1` launchers. Use `omniroute.cmd` and `paperclipai.cmd`.
- Graphify's package is `graphifyy` (double y), but its command is `graphify`. It does not support Python 3.15, so `uv` runs it on 3.12.
- If Paperclip says `Cannot find module`, run its install command again. The first install left 16 packages empty.

#### 6. Current State & Blockers

**Status:** usable. No work was in progress when this was written. The last change fixed problem 7. The owner was asked whether to fix the remaining five and **has not answered**.

**Open problems in `ask.py`**

| # | Problem | Where | Evidence | Suggested fix |
|---|---|---|---|---|
| 8 | A README containing a code block is cut at that block | `split_files()` line 279; file rules in `build()` line 180 | Reproduced on the current code | Tell the AI to wrap such files in four backticks; the parser already handles that |
| 9 | `FILE: index.html (main page)` is saved as `index.html _main page_` | `split_files()` lines 281-286 | Reproduced on the current code | Stop reading the name after its extension |
| 10 | Jobs go to the first Paperclip company, which may be the wrong one if a second is added | `log_paperclip()` line 339 | Found by reading the code | Select the company named `One Prompt`; create it if missing |
| 11 | `selftest()` does not cover problems 8, 9, 10 and 12 | `selftest()` line 392 | Read in the code | Add one check with each fix |
| 12 | "mapped" is printed even when Graphify failed | `ask_graphify()` lines 135 and 151 | Reproduced on the current code | Print it only on success |

`answer.md` always holds the full text, so 8 and 9 do not lose the answer.

**Risks seen while preparing this handoff (new; the owner has not decided on them)**

- **Hidden dependency on Claude Code's folder.** Ponytail and Agent Skills text is read from `%USERPROFILE%\.claude\plugins\cache`. If Claude Code's plugins or that folder are removed, One Prompt still runs but silently loses quality: it prints "not found on this PC, going on without it".
- **Safety settings can be skipped.** The two OmniRoute environment variables are set only when One Prompt starts OmniRoute itself. If it is already running, `start_omniroute()` returns early, so the emergency fallback and the 110-second limit may still be at their defaults. No NVIDIA account was connected, so this could not charge, but a prompt could be sent out.
- **Large files are left out.** Normal mode allows about 12,000 characters of code context, so a bigger file is never sent.
- **No version history.** There is no Git repository or backup of `ask.py` in the folder.

**Environment limits**

- The voice cloner and One Prompt compete for the graphics card. With both open, two tries got no answer and two were slow. Close the voice cloner first.
- With little free memory, Paperclip can take over 3 minutes to open. The tool waits about 5.

**Never tested**

- Running an agent in Paperclip, or connecting an AI provider to it.
- Connecting OmniRoute to Claude Code.
- The two `setx` settings in the five-tool guide.
- Most commands in the full command lists.

**[unconfirmed]** graphics card model, RAM size, Ollama version, and whether Paperclip's anonymous usage data is switched off. `ask.py` does not switch it off.

#### 7. Immediate Next Steps (Ordered)

1. **Fix open problems 9, 8, 12 and 10, in that order, with a self-check for each (this closes 11).** Copy `ask.py` to a backup first. Get the owner's yes, since the question is still open. Done when `py -3 ask.py --selftest` passes and one real coding prompt works.
2. **Remove the dependency on Claude Code's folder.** Copy the 12 skill files named in `SKILLS` and Ponytail's `AGENTS.md` into the `one-prompt` folder, keep their licence files, and make `newest()` use those copies. Do this before uninstalling Claude Code.
3. **Close the safety-setting gap.** Put `OMNIROUTE_EMERGENCY_FALLBACK=false` and the time limit where OmniRoute always loads them. Its `.env` file is the likely place; confirm that it reads these two names there.
4. **Start version history.** Run `git init` in the folder and ignore `results/`, `graphs/` and `__pycache__/`. Local only.
5. **Update the One Prompt guide and clean up.** Reflect steps 1 to 3, then let the owner delete the test folders in `results/` and test jobs on the Paperclip board.

#### 8. Critical Code / Config Context

**Constants (`ask.py`)**

```python
HERE = Path(__file__).resolve().parent
PLUGINS = Path.home() / ".claude/plugins/cache"
OMNI = "http://127.0.0.1:20128"
PAPERCLIP = "http://127.0.0.1:3100"
BASE_MODEL, LOCAL_MODEL = "qwen3.5:4b", "one-prompt"
# Model id sent to OmniRoute: "ollama-local/one-prompt"
```

**Function contracts (`ask.py`)**

```text
run(args, timeout=60, **kw)         -> (exit_code, output)
get_json(url)                       -> parsed JSON, or None
find_path(prompt)                   -> Path or None
pick_skill(prompt, has_path=False)  -> skill name or None (first match in SKILLS wins)
ask_graphify(path, prompt, limit)   -> context text
build(prompt, limit)                -> (rules, message)   limit: 12000 normal, 40000 for claude:
start_omniroute()                   -> bool
setup_local()                       -> model id or None
ask_ai(model, rules, message)       -> (answer, complete)  complete only if finish_reason == "stop"
split_files(answer)                 -> {file_name: text}
save(prompt, answer)                -> result folder Path
```

**OmniRoute API**

```text
GET  /v1/models              health check
POST /v1/chat/completions    server-sent events, OpenAI format
{
  "model": "ollama-local/one-prompt",
  "stream": true,
  "reasoning_effort": "none",
  "messages": [{"role": "system", "content": rules},
               {"role": "user", "content": message}]
}
```

**OmniRoute connection (created once by `setup_local()`)**

```text
omniroute.cmd providers add ollama-local --name one-prompt --no-credential
  --default-model one-prompt --yes
  --provider-specific-data {"baseUrl":"http://127.0.0.1:11434/v1"}
```

Without `baseUrl`, OmniRoute fails its own check and switches the connection off.

**Paperclip API**

```text
GET  /api/health
GET  /api/companies                 -> [{ "id": ..., "name": ... }]
POST /api/companies                 {"name": "One Prompt"}     only if the list is empty
POST /api/companies/{id}/issues     {"title": prompt[:100],
                                     "description": "<prompt>\n\nResult: <folder>",
                                     "status": "done"}
```

**Output format the AI must follow (parsed by `split_files()`)**

~~~text
FILE: name.ext
```
full file content
```
~~~

**Plugin files read**

```text
<PLUGINS>/addy-agent-skills/agent-skills/*/skills/<skill>/SKILL.md   first limit // 2 characters
<PLUGINS>/ponytail/ponytail/*/AGENTS.md                              whole file
```

**Graphify calls**

```text
graphify update .                                       (run in the project folder)
graphify query "<prompt>" --graph <out>/graph.json
```

**Environment variables (names and safe values)**

```text
GRAPHIFY_OUT=<one-prompt>\graphs\<folder>-<hash>   set by ask.py
OMNIROUTE_EMERGENCY_FALLBACK=false                 set by ask.py when it starts OmniRoute
OMNIROUTE_FETCH_START_TIMEOUT_CAP_MS=600000        set by ask.py when it starts OmniRoute
OMNIROUTE_SERVER_HOST=127.0.0.1                    in %APPDATA%\omniroute\.env
PAPERCLIP_TELEMETRY_DISABLED=1                     optional; not set by ask.py
```

**`Modelfile`**

```text
FROM qwen3.5:4b
PARAMETER num_ctx 12288
PARAMETER temperature 0.2
PARAMETER presence_penalty 0
```

**`Ask.bat`**

```bat
@echo off
title One Prompt
chcp 65001 >nul
py -3 "%~dp0ask.py" %*
if errorlevel 1 pause
```

**Commands**

```powershell
# Use and test (in D:\Projects\one-prompt)
.\Ask.bat
py -3 ask.py "your prompt"
py -3 ask.py --selftest

# Start and stop the services by hand
omniroute.cmd
omniroute.cmd stop
paperclipai.cmd run        # Ctrl+C stops it

# Installs that worked on this PC
claude plugin marketplace add https://github.com/DietrichGebert/ponytail.git
claude plugin install ponytail@ponytail
claude plugin marketplace add https://github.com/addyosmani/agent-skills.git
claude plugin install agent-skills@addy-agent-skills
uv tool install graphifyy
graphify install
npm install -g --ignore-scripts --include=optional omniroute
npm install -g --ignore-scripts paperclipai
paperclipai.cmd onboard --yes --no-install-service   # first start only
```

**Sources:** [Ponytail](https://github.com/dietrichgebert/ponytail) · [OmniRoute](https://github.com/cheaper-inference/omniroute) · [Graphify](https://github.com/Graphify-Labs/graphify) · [Agent Skills](https://github.com/addyosmani/agent-skills) · [Paperclip](https://github.com/paperclipai/paperclip)

**Files to request when needed:** `ask.py` (needed before any code change), and the Markdown copies of the two guides. The original guides are private claude.ai pages.

### Your First Task
Do NOT start writing code yet. First:
1. Briefly confirm in 3–5 bullet points that you understand the architecture, current state, and main constraints.
2. Flag any missing details, ambiguities, or potential risks you spot in the handoff.
3. Propose a crisp plan for tackling **Immediate Next Step #1** and ask me if you should proceed (or if I want to share any specific files first).
