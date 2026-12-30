# Set up and use five AI coding tools on Windows

Dec 29, 2026

You need no coding experience to follow this guide. It takes you from an empty Windows PC to using each tool, and you can stop after any tool.

This page has the commands you will use most. Every command of every tool is in the other tabs: Ponytail, Agent Skills, Graphify commands, OmniRoute commands, Paperclip commands and OmniRoute API (advanced). You do not need to learn them all. Use those tabs like a dictionary.

## What you are installing

Only some of these are plugins. A plugin adds abilities to Claude Code, an AI assistant that writes and edits code on your PC. The others are separate programs.

| Tool | What it does | What kind of thing it is | Who should install it |
| --- | --- | --- | --- |
| [Ponytail](https://github.com/dietrichgebert/ponytail) | Makes Claude write the smallest code that does the job, without dropping safety checks | Claude Code plugin | Everyone, start here |
| [Agent Skills](https://github.com/addyosmani/agent-skills) | Gives Claude 26 step-by-step ways of working, from planning to testing to release | Claude Code plugin | Everyone |
| [Graphify](https://github.com/Graphify-Labs/graphify) | Draws a map of a project so you and Claude can ask how its parts connect | Program plus a Claude Code skill | Anyone with an existing project |
| [OmniRoute](https://github.com/cheaper-inference/omniroute) | Sends AI requests to many AI companies through one address on your PC | Separate program with a web page | Optional, if you have accounts with other AI companies |
| [Paperclip](https://github.com/paperclipai/paperclip) | Runs a team of AI agents from a page that looks like a task manager | Separate program with a web page | Optional, once you are comfortable with Claude Code |

### The five tools as a school project

Imagine Claude is a very fast classmate who does the typing for your project.

- **Ponytail** is the friend who solves in 3 lines what others solve in 30, and still checks the answer.
- **Agent Skills** is the lab manual: aim, plan, method, test, result.
- **Graphify** is a metro map of the project. It shows which part connects to which.
- **OmniRoute** is a help desk. You ask at one counter, and it passes your question to one of many AI companies.
- **Paperclip** is the project leader. It gives jobs to a team of AI helpers and shows who is doing what.

### Words to know

| Word | Meaning |
| --- | --- |
| Code | Instructions written for a computer |
| Project | A folder that holds all the files for one thing you are making |
| Command | A short line you type to make the computer do something |
| Install | Put a program on your PC so you can use it |
| Plugin | An add-on that gives a program new abilities |
| Bug | A mistake in the code |
| AI agent | An AI helper that can do a job by itself, not only chat |
| Server | A program that keeps running and answers requests |
| Dashboard | A page of buttons and information for controlling a program |
| API key | A secret password that one program uses to talk to another |

## Before you start

You need Windows 10 (version 1809 or later) or Windows 11, an internet connection, and a paid Claude plan or a Claude Console account. [The free Claude plan does not include Claude Code](https://code.claude.com/docs/en/setup).

**If you are under 18:** [Claude accounts are only for people aged 18 or over](https://support.claude.com/en/articles/13117299-minimum-age-requirement-access-restriction). You can read this guide to learn how the tools work, but an adult must own the account and use it.

### Two places you will type

- **PowerShell** is the Windows command window. Its line starts with `PS C:\Users\YourName>`.
- **Claude Code** is the assistant. You open it by typing `claude` in PowerShell. Commands that start with `/` only work here.

Each step below says which one to use. Copy a command, paste it with Ctrl+V, and press Enter. Run one command at a time and wait for it to finish.

### Step 1: Install the basics

1. Press **Win + X** and choose **Windows PowerShell** or **Terminal**.
2. Install Git, which downloads the plugins:

   ```powershell
   winget install --id Git.Git -e
   ```
3. Install Node.js, which Ponytail, OmniRoute and Paperclip need:

   ```powershell
   winget install --id OpenJS.NodeJS.LTS -e
   ```
4. Install uv, which installs Graphify:

   ```powershell
   winget install --id astral-sh.uv -e
   ```
5. Install Claude Code. It shows no progress while it downloads, so leave the window open:

   ```powershell
   irm https://claude.ai/install.ps1 | iex
   ```
6. Close PowerShell and open it again, so that Windows finds the new programs.
7. Check all four. Each line should print a version number, and Node.js should be 24.11 or later but below 27:

   ```powershell
   git --version
   node --version
   uv --version
   claude --version
   ```

### Step 2: Make a practice folder and open Claude Code

1. In PowerShell, make a folder and go into it:

   ```powershell
   mkdir $HOME\my-first-project
   cd $HOME\my-first-project
   ```
2. Open Claude Code:

   ```powershell
   claude
   ```
3. The first time, sign in through the browser window that opens.
4. Type a request in plain English and press Enter:

   ```text
   Make me a simple web page with a to-do list
   ```
5. Claude asks before it changes files. Read what it wants to do, then press Enter to accept.
6. Open `my-first-project` in File Explorer and double-click the HTML file to see your page.

Press **Esc** to stop Claude partway. Type `exit` to leave Claude Code and return to PowerShell.

## Ponytail: smaller, simpler code

Ponytail makes Claude act like a senior developer who reuses what exists and writes as little as possible. It switches itself on in every session.

### Install it

1. In PowerShell, tell Claude Code where to find Ponytail:

   ```powershell
   claude plugin marketplace add https://github.com/DietrichGebert/ponytail.git
   ```
2. Install it:

   ```powershell
   claude plugin install ponytail@ponytail
   ```
3. Go to your project folder and type `claude`. New plugins appear only in a new session, so if Claude Code was already open, type `exit` first.

### Use it

Ask for things as you normally would, such as `Add a date picker to my page`. Ponytail works in the background, and Claude’s reply ends with what it skipped and any risk. These commands give you more control:

| Type this in Claude Code | What it does |
| --- | --- |
| `/ponytail-help` | Shows a list of all Ponytail commands |
| `/ponytail` | Turns Ponytail on, or tells you its level if it is already on |
| `/ponytail lite` | Gentle: builds what you asked and mentions a smaller way |
| `/ponytail full` | Normal: builds the smallest version that fully works |
| `/ponytail ultra` | Strict: asks whether you really need it before building |
| `/ponytail off` | Turns Ponytail off |
| `/ponytail-review` | Checks your latest changes for mistakes, like a teacher marking your work |
| `/ponytail-audit` | Checks the whole project and lists the most important problems first |
| `/ponytail-debt` | Lists the shortcuts Claude took, so you can fix them later |
| `/ponytail-gain` | Shows the project’s own test results on how much code and cost it saves |
| `/ponytail band` | Hides or shows the strip above the typing box with cost and time |
| `/ponytail-task-to-pr` | Does a whole task and sends it to GitHub for checking; leave this until you know GitHub |

All Ponytail commands: Ponytail, Agent Skills, Graphify commands

**Try this first:** ask for a small change to your practice page, then type `/ponytail-review`.

## Agent Skills: a step-by-step way to build

Agent Skills teaches Claude the habits of an experienced team: write down the goal, plan, build in small pieces, test, review. Skills also start by themselves when they fit your request.

### Install it

1. In PowerShell, tell Claude Code where to find Agent Skills:

   ```powershell
   claude plugin marketplace add https://github.com/addyosmani/agent-skills.git
   ```
2. Install it:

   ```powershell
   claude plugin install agent-skills@addy-agent-skills
   ```
3. Go to your project folder and type `claude`. If Claude Code was already open, type `exit` first.

### Use it

Follow these in order when you build something new. The `agent-skills:` part avoids a clash with Claude Code’s own commands, such as `/review`.

1. `/agent-skills:spec I want a page that tracks my daily expenses`. Claude asks questions, then saves your answers in a file called `SPEC.md`.
2. `/agent-skills:plan` splits the work into small tasks.
3. `/agent-skills:build` builds one piece at a time. Repeat it until the tasks are done.
4. `/agent-skills:test` checks that it works.
5. `/agent-skills:review` looks for problems before you call it finished.

All ten commands:

| Type this in Claude Code | What it does |
| --- | --- |
| `/agent-skills:spec` | Asks what you want and writes it down clearly |
| `/agent-skills:plan` | Breaks the work into small steps |
| `/agent-skills:build` | Builds the next step and tests it |
| `/agent-skills:build auto` | Builds every step after you approve the plan once |
| `/agent-skills:test` | Writes tests to prove that the code works |
| `/agent-skills:review` | Checks the work for mistakes, safety and speed |
| `/agent-skills:code-simplify` | Makes the code easier to read without changing what it does |
| `/agent-skills:constraints` | Sets quality rules that the project must follow |
| `/agent-skills:webperf` | Checks how fast a web page loads |
| `/agent-skills:a11y` | Checks that people with disabilities can use the page |
| `/agent-skills:ship` | Does the final checks and says whether it is ready to release |

All 26 skills and 5 helpers: Ponytail, Agent Skills, Graphify commands

Not sure what you want yet? Type `Interview me about my idea` and Claude asks one question at a time.

**Try this first:** run step 1 with a small idea of your own and answer the questions.

## Graphify: a map of your project

Graphify reads a project folder and builds a map of how its parts connect. It is most useful on a project you did not write yourself.

### Install it

1. In PowerShell, not Claude Code, install the program. The name has a double **y**, because similarly named packages belong to other people:

   ```powershell
   uv tool install graphifyy
   ```
2. Connect it to Claude Code. This command has one **y**:

   ```powershell
   graphify install
   ```

If Windows says `graphify` is not recognized, run `uv tool update-shell`, open a new PowerShell window, and repeat step 2.

### Use it

1. In PowerShell, go to the project you want to map, then type `claude`.
2. In Claude Code, build the map. The dot means “this folder”:

   ```text
   /graphify .
   ```
3. Open the new `graphify-out` folder in File Explorer. Double-click `graph.html` for a clickable map, and read `GRAPH_REPORT.md` for the highlights.
4. Ask questions in Claude Code:

   ```text
   /graphify query "what happens when someone logs in?"
   /graphify explain "ShoppingCart"
   /graphify path "LoginPage" "Database"
   ```

   Replace the quoted names with names from your own project.
5. After you change files, refresh the map with `/graphify . --update`.

The main commands:

| Type this in Claude Code | What it does |
| --- | --- |
| `/graphify .` | Makes a map of the folder you are in |
| `/graphify . --update` | Updates the map with only the files that changed |
| `/graphify query "your question"` | Answers a question using the map |
| `/graphify explain "Name"` | Explains one part and what it connects to |
| `/graphify path "A" "B"` | Shows how two parts are connected, like a route between two stations |
| `/graphify . --wiki` | Writes the map out as pages you can read |

All Graphify commands: Ponytail, Agent Skills, Graphify commands

Graphify reads code on your PC only. [Documents, PDFs and images are sent to your AI assistant](https://github.com/Graphify-Labs/graphify#privacy), so leave private ones out of the folder.

**Try this first:** run `/graphify .` in your practice folder and open `graph.html`.

## OmniRoute: one address for many AI companies

OmniRoute is a small server on your PC. You connect accounts you hold with AI companies, called providers, and it picks one for each request. Skip this tool if you only use Claude.

### Install it

1. In PowerShell, install the program. Warnings that mention `ERESOLVE` [are harmless](https://github.com/cheaper-inference/omniroute/blob/HEAD/docs/guides/TROUBLESHOOTING.md):

   ```powershell
   npm install -g --ignore-scripts --include=optional omniroute
   ```
2. Tell it to accept connections from your own PC only. [By default it listens on your whole network](https://github.com/cheaper-inference/omniroute/blob/HEAD/docs/reference/ENVIRONMENT.md):

   ```powershell
   setx OMNIROUTE_SERVER_HOST 127.0.0.1
   ```
3. Close PowerShell, open it again, and start OmniRoute. The `.cmd` ending matters, because PowerShell can block plain `omniroute`:

   ```powershell
   omniroute.cmd
   ```
4. Leave that window open. OmniRoute runs only while it is open, and Ctrl+C stops it.

### Set it up

1. Your browser should open the dashboard. If it does not, go to `http://localhost:20128`.
2. Set a password when asked. You cannot add providers without one.
3. Open **Providers**, choose a company you have an account with, and connect it. Read that company’s terms first: free offers have limits, and some companies do not allow this kind of use.
4. Open **API Keys** and create a key. Copy it somewhere safe, because it is shown only once.

Treat this key like a password. Your requests, including any code in them, go to whichever provider OmniRoute picks.

### Use it

1. Keep the OmniRoute window open, then open a second PowerShell window.
2. Go to your project folder and store the key for this window:

   ```powershell
   $env:OMNIROUTE_KEY = "paste-your-key-here"
   ```
3. Start Claude Code through OmniRoute. `auto` lets it choose the model:

   ```powershell
   omniroute.cmd run claude --model auto --api-key-env OMNIROUTE_KEY
   ```
4. In the dashboard, open **Logs** to see which provider answered.

This changes only that one session. Typing plain `claude` still uses your normal Claude account.

The main commands:

| Type this in PowerShell | What it does |
| --- | --- |
| `omniroute.cmd` | Starts OmniRoute |
| `omniroute.cmd stop` | Stops it |
| `omniroute.cmd status` | Shows its version and settings |
| `omniroute.cmd doctor` | Checks for problems, like a health check-up |
| `omniroute.cmd setup` | Asks simple questions to set a password and your first provider |
| `omniroute.cmd providers` | Works with the AI companies you connected |
| `omniroute.cmd logs` | Shows the requests it handled |
| `omniroute.cmd update` | Checks for a newer version |

All OmniRoute commands: OmniRoute commands. The long list for programmers: OmniRoute API (advanced)

**Try this first:** connect one provider, start Claude Code as above, and send `hello`.

## Paperclip: manage a team of AI agents

Paperclip is a web page on your PC where you create an organization, hire AI agents, and give them tasks. The agents do the work through tools such as Claude Code, so finish the earlier steps first.

⚠️ Agents use your Claude plan or paid API credit each time they work. Start with one agent and check your usage often.

### Install it

1. In PowerShell, run this. It downloads a lot and took 24 minutes on our test PC, so let it finish:

   ```powershell
   npm.cmd install -g --ignore-scripts paperclipai
   ```
2. Paperclip sends anonymous usage data by default. To turn that off, run `setx PAPERCLIP_TELEMETRY_DISABLED 1`.
3. Close PowerShell, open a new window, and start Paperclip for the first time:

   ```powershell
   paperclipai.cmd onboard --yes --no-install-service
   ```
4. Open `http://127.0.0.1:3100` in your browser if it does not open by itself.
5. Leave the PowerShell window open while you use Paperclip. To stop it, press Ctrl+C in that window and wait a few seconds.

The first start makes a `.paperclip` folder in your user folder. It holds your data and keys, so do not share it. Paperclip needs Node.js 24.11 or newer; type `node --version` to check yours.

**If the first start fails** with a message like `Cannot find module`, some files did not download fully. Run the install command from step 1 again, then try step 3 again. This fixed it on our test PC in 3 minutes. For other problems, run `paperclipai.cmd doctor`.

The install and first start worked on a Windows PC. The steps below, which connect an AI and run an agent, come from Paperclip’s own guide and have not been tested on Windows yet.

### Set it up

1. Type a name for your organization and click **Continue**.
2. Create your first agent. It acts as the CEO and reports to you.
3. Under **Model source**, choose **Claude**, click **Sign in**, and follow the steps. **Use API key instead** also works.
4. Pick a model, click **Connect**, then click **Get started**.

### Use it

1. In the chat with your agent, choose **Help me accomplish a task** and click **Continue**.
2. Describe one small job, such as `Write a one-page plan for a bakery website`.
3. Watch the task on the board. Open it to read the agent’s messages and results.
4. Answer anything waiting for your approval.
5. Hire more agents later from **Agents**, then **New Agent**. Click **Run test** before you finish.

Timed wake-ups, called heartbeats, are off for a new agent. [Setup sets no spending limit](https://docs.paperclip.ing/guides/getting-started/your-first-agent/), so add a budget before you turn heartbeats on.

To start Paperclip again another day, run `paperclipai.cmd run` in PowerShell, then open `http://127.0.0.1:3100`.

You do most things by clicking in the Paperclip page. These are the main commands:

| Type this in PowerShell | What it does |
| --- | --- |
| `paperclipai.cmd onboard` | Sets Paperclip up the first time, asking questions as it goes |
| `paperclipai.cmd run` | Starts Paperclip |
| `paperclipai.cmd doctor` | Checks for problems |
| `paperclipai.cmd configure` | Changes its settings |
| `paperclipai.cmd db:backup` | Saves a backup copy of its data |

All Paperclip commands: Paperclip commands

**Try this first:** give the CEO one small writing task and read the result before you hire anyone else.

## Check, update and remove

To see your plugins, run `claude plugin list` in PowerShell. Ponytail and Agent Skills should both say `enabled`. Run everything in this table in PowerShell too.

| Tool | Update | Remove |
| --- | --- | --- |
| Ponytail | `claude plugin update ponytail@ponytail` | `claude plugin uninstall ponytail@ponytail` |
| Agent Skills | `claude plugin update agent-skills@addy-agent-skills` | `claude plugin uninstall agent-skills@addy-agent-skills` |
| Graphify | `uv tool upgrade graphifyy`, then `graphify install` | `graphify uninstall`, then `uv tool uninstall graphifyy` |
| OmniRoute | Repeat its install command | `omniroute.cmd uninstall` (keeps your saved data) |
| Paperclip | Repeat its install command | `npm.cmd uninstall -g paperclipai` (your data stays in the `.paperclip` folder in your user folder) |

## If something goes wrong

| What you see | What to do |
| --- | --- |
| `not recognized` after an install | Close PowerShell, open a new window, and try again |
| `running scripts is disabled on this system` | Type `npm.cmd` instead of `npm`, or `npx.cmd` instead of `npx` |
| `Permission denied (publickey)` when adding a plugin | Run `git config --global url."https://github.com/".insteadOf git@github.com:` in PowerShell, then retry |
| A `/plugin` command does nothing in PowerShell | Type `claude` first; commands that start with `/` belong in Claude Code |
| A plugin’s commands are missing | Type `exit`, then `claude`, to start a new session |
| `node: command not found` while using Ponytail | Install Node.js from Step 1, then open a new PowerShell window |
| OmniRoute misbehaves | Run `omniroute.cmd doctor` in a second PowerShell window |
| Paperclip says Cannot find module | Run its install command again, then start it again |
| You are stuck | Paste the error into Claude Code and ask what it means |

Plugins and programs like these can run commands on your PC. Install them only from the links in this guide.

## How these steps were checked

The steps come from each project’s own instructions as of 29 December 2026. On a Windows PC, the install commands for Ponytail 5.4.0, Agent Skills 0.6.21, Graphify 0.9.137, OmniRoute 3.8.56 and Paperclip 2026.1221.0 worked, and both OmniRoute and Paperclip started. These were not tried on Windows: the two `setx` settings, connecting OmniRoute to Claude Code, and connecting an AI or running an agent in Paperclip.

The full command lists were taken from the tools themselves on December 29, 2026: Ponytail 5.4.0, Agent Skills 0.6.21, Graphify 0.9.137, OmniRoute 3.8.56 and Paperclip 2026.1221.0. Most of the listed commands were not run one by one. A newer version may add or change commands.

**Sources:** [Ponytail](https://github.com/dietrichgebert/ponytail), [Agent Skills](https://github.com/addyosmani/agent-skills), [Graphify](https://github.com/Graphify-Labs/graphify), [OmniRoute](https://github.com/cheaper-inference/omniroute), [Paperclip](https://github.com/paperclipai/paperclip), [Paperclip first organization](https://docs.paperclip.ing/guides/getting-started/your-first-company), [Claude Code setup](https://code.claude.com/docs/en/setup), [Claude Code for new terminal users](https://code.claude.com/docs/en/terminal-guide), [Claude Code plugins](https://code.claude.com/docs/en/discover-plugins).

# All commands: Ponytail, Agent Skills and Graphify

Type commands that start with / inside Claude Code. Type commands that start with graphify in PowerShell. Fill in words in \<angle brackets>, without the brackets. Words in \[square brackets\] are optional.

## Ponytail: all commands

| **Command** | **What it does** |
| --- | --- |
| /ponytail | Turn it on, or show how it is set |
| /ponytail lite | Gentle mode: Claude still suggests simpler ways, but does what you asked |
| /ponytail full | Normal mode: Claude looks for the simplest answer first |
| /ponytail ultra | Strict mode: Claude cuts everything that is not needed |
| /ponytail off | Turn it off |
| /ponytail band on | Show the scoreboard strip |
| /ponytail band off | Hide the scoreboard strip |
| /ponytail band import | Add your past Claude Code sessions to the scoreboard |
| /ponytail-review | Check your latest changes for code you do not need |
| /ponytail-audit | Check the whole project for code you do not need |
| /ponytail-debt | List the shortcuts that were taken and should be fixed later |
| /ponytail-gain | Show how much Ponytail saves |
| /ponytail-task-to-pr | Take a task all the way to a pull request, which is a request to add your change to a project |
| /ponytail-help | Show the help card |

## Agent Skills: all 10 commands

| **Command** | **What it does** |
| --- | --- |
| /spec | Write down what you want to build before you start |
| /plan | Cut the work into small steps |
| /build | Build the next step |
| /build auto | Build all the steps one after another |
| /test | Write tests that prove the code works |
| /constraints | Write down the rules the project must follow |
| /review | Check the code before you accept it |
| /code-simplify | Make the code easier to read without changing what it does |
| /webperf | Check how fast a website is |
| /a11y | Check that people with disabilities can use it |
| /ship | Do the last checks before you publish |

If another plugin has a command with the same name, add agent-skills: in front, for example /agent-skills:review.

## Agent Skills: all 26 skills

A skill is a set of instructions. Claude picks the right one by itself, but you can also call one by typing its name.

| **Command** | **What it does** |
| --- | --- |
| /agent-skills:using-agent-skills | Finds the right skill for your job |
| /agent-skills:interview-me | Asks you questions until your idea is clear |
| /agent-skills:idea-refine | Turns a rough idea into a better one |
| /agent-skills:spec-driven-development | Writes a plan of what to build, before the code |
| /agent-skills:constraint-driven-development | Sets the rules the code must follow |
| /agent-skills:planning-and-task-breakdown | Cuts big work into small tasks |
| /agent-skills:incremental-implementation | Builds in small, safe steps |
| /agent-skills:test-driven-development | Writes the test first, then the code |
| /agent-skills:context-engineering | Gives Claude the right information |
| /agent-skills:source-driven-development | Follows the official instructions of the tools you use |
| /agent-skills:doubt-driven-development | Double-checks important decisions |
| /agent-skills:frontend-ui-engineering | Builds the part of an app people see |
| /agent-skills:api-and-interface-design | Plans how programs talk to each other |
| /agent-skills:browser-testing-with-devtools | Tests a page in a real browser |
| /agent-skills:debugging-and-error-recovery | Finds the real cause of an error |
| /agent-skills:code-review-and-quality | Checks the quality of code |
| /agent-skills:code-simplification | Makes code simpler |
| /agent-skills:security-and-hardening | Makes an app safer against attackers |
| /agent-skills:performance-optimization | Makes an app faster |
| /agent-skills:accessibility-engineering | Makes an app usable for people with disabilities |
| /agent-skills:git-workflow-and-versioning | Saves versions of the work neatly |
| /agent-skills:ci-cd-and-automation | Sets up automatic checks and publishing |
| /agent-skills:deprecation-and-migration | Removes old parts and moves to new ones safely |
| /agent-skills:documentation-and-adrs | Writes down how things work and why |
| /agent-skills:observability-and-instrumentation | Adds ways to see what a running app is doing |
| /agent-skills:shipping-and-launch | Prepares a safe launch |

## Agent Skills: all 5 helpers

A helper (called an agent) is a second Claude with one job. Ask for it in words, for example: use the code-reviewer agent on my changes.

| **Helper** | **What it does** |
| --- | --- |
| code-reviewer | Reviews your code |
| test-engineer | Plans and checks tests |
| security-auditor | Looks for safety problems |
| web-performance-auditor | Looks for things that make a site slow |
| accessibility-auditor | Looks for things that block people with disabilities |

## Graphify inside Claude Code

| **Command** | **What it does** |
| --- | --- |
| /graphify | Map the folder you are in |
| /graphify \<folder> | Map another folder |
| /graphify \<github-url> | Download a GitHub project and map it. Add --branch \<name> for another version |
| /graphify \<url1> \<url2> | Map several GitHub projects together |
| /graphify \<folder> --update | Only look at files that changed |
| /graphify \<folder> --cluster-only | Sort the map into groups again. Can take --resolution N and --exclude-hubs N |
| /graphify \<folder> --directed | Keep the direction of each link |
| /graphify \<folder> --force | Start again from zero |
| /graphify \<folder> --mode deep | Look harder for hidden links |
| /graphify \<folder> --watch | Update the map when files change |
| /graphify \<folder> --no-viz | Skip the picture |
| /graphify \<folder> --html | Does nothing extra, because the picture is already made |
| /graphify \<folder> --wiki | Make pages like a small Wikipedia |
| /graphify \<folder> --obsidian | Make notes for the Obsidian app. Add --obsidian-dir \<folder> to choose where |
| /graphify \<folder> --svg | Save the map as an image |
| /graphify \<folder> --graphml | Save the map for graph apps such as Gephi |
| /graphify \<folder> --neo4j | Make a file for the Neo4j database |
| /graphify \<folder> --neo4j-push \<address> | Send the map straight to Neo4j |
| /graphify \<folder> --falkordb | Make a file for the FalkorDB database |
| /graphify \<folder> --falkordb-push \<address> | Send the map straight to FalkorDB |
| /graphify \<folder> --mcp | Let other AI apps ask the map questions |
| /graphify \<folder> --whisper-model \<name> | Choose the model that turns speech in videos into text |
| /graphify add \<url> | Save a web page and add it to the map. Can take --author and --contributor |
| /graphify query "\<question>" | Ask the map a question. Can take --dfs and --budget N |
| /graphify path "A" "B" | Show how two things are connected |
| /graphify explain "X" | Explain one thing in plain words |

## Graphify in PowerShell

A node is one dot on the map, such as a file or a function (a small named piece of code). The graph is the whole map.

| **Command** | **What it does** |
| --- | --- |
| graphify --version | Show the version |
| graphify --help | Show the help |
| graphify install | Teach your AI assistant to use Graphify. Add --platform \<name> to pick the assistant, --project to set it up for one project only. Put --strict after --project to make the reminder stricter |
| graphify uninstall | Remove it from all assistants. Add --purge to delete the maps too |
| graphify path "A" "B" | Shortest route between two things |
| graphify explain "X" | Explain a thing and what it touches |
| graphify section "X" | Print one part of a document |
| graphify diagnose multigraph | Check the map for links that were merged by mistake |
| graphify clone \<github-url> | Download a GitHub project |
| graphify merge-driver \<base> \<current> \<other> | Used by Git to join two versions of a map. You do not type this |
| graphify merge-graphs \<g1> \<g2> | Join several maps into one |
| graphify add \<url> | Save a web page and update the map |
| graphify watch \<path> | Rebuild the map when code changes |
| graphify update \<path> | Update the map without using AI |
| graphify history stats | Count current and old facts |
| graphify history timeline \<selector> | Show how one thing changed over time |
| graphify history as-of \<date> | Show the map as it was on a date |
| graphify history at-commit \<sha> | Show the map as it was at one saved version |
| graphify history cite \<selector> | Show the lines of code that prove a fact |
| graphify history neighbors \<node-id> | Show what was next to a node |
| graphify history export-sqlite \<db> | Save the history in a database file |
| graphify history ingest \<graph.json> | Add a map to the history |
| graphify cluster-only \<path> | Sort the map into groups again |
| graphify label \<path> | Give the groups names, using AI |
| graphify query "\<question>" | Ask the map a question |
| graphify affected "X" | What could break if X changes? |
| graphify def \<name> | Where is it written? |
| graphify callers \<name> | Who uses it? |
| graphify callees \<name> | What does it use? |
| graphify chain \<from> \<to> | Steps from one function to another |
| graphify importers \<file> | Which files bring this one in? |
| graphify tests \<name> | Which tests check it? |
| graphify outline \<file> | List what is inside a file |
| graphify god-nodes | Show the most connected things |
| graphify cycles | Find files that depend on each other in a circle |
| graphify prs | List open pull requests. Add a number for one, --triage to rank them, or --conflicts to find clashes |
| graphify save-result | Save a question and its answer |
| graphify reflect | Turn saved answers into a list of lessons |
| graphify check-update \<path> | Check whether the map is out of date |
| graphify tree | Make a page with a tree you can open and close |
| graphify extract \<path> | Build the whole map from PowerShell. Add --code-only to do it without AI |
| graphify provider list | List your own AI providers |
| graphify provider show \<name> | Show one provider |
| graphify provider add \<name> | Add a provider. Needs --base-url, --default-model and --env-key |
| graphify provider remove \<name> | Remove a provider |
| graphify global add \<graph.json> | Add a map to one big map of all your projects |
| graphify global remove \<tag> | Take a project out of the big map |
| graphify global list | List the projects in the big map |
| graphify global path | Show where the big map is saved |
| graphify benchmark \[graph.json\] | Measure how much reading the map saves |
| graphify export html | Save as a clickable page |
| graphify export callflow-html | Save as a page that shows how the code flows |
| graphify export obsidian | Save as Obsidian notes |
| graphify export wiki | Save as wiki pages |
| graphify export svg | Save as an image |
| graphify export graphml | Save for graph apps |
| graphify export neo4j | Save for, or send to, Neo4j |
| graphify export falkordb | Save for, or send to, FalkorDB |
| graphify hook install | Update the map by itself when you save work in Git |
| graphify hook uninstall | Stop doing that |
| graphify hook status | Check whether it is on |

## Graphify: one command per AI assistant

You only need the one for the assistant you use. For Claude Code, the normal graphify install is enough. The descriptions are Graphify's own words.

| **Command** | **What it does** |
| --- | --- |
| graphify gemini install | write GEMINI.md section + BeforeTool hook (Gemini CLI) |
| graphify gemini uninstall | remove GEMINI.md section + BeforeTool hook |
| graphify cursor install | write .cursor/rules/graphify.mdc (Cursor) |
| graphify cursor uninstall | remove .cursor/rules/graphify.mdc |
| graphify claude install | write graphify section to CLAUDE.md (or the AGENTS.md Claude Code reads) + PreToolUse hook |
| graphify claude uninstall | remove graphify section from CLAUDE.md + PreToolUse hook |
| graphify codebuddy install | write graphify section to CODEBUDDY.md + PreToolUse hook (CodeBuddy) |
| graphify codebuddy uninstall | remove graphify section from CODEBUDDY.md + PreToolUse hook |
| graphify codex install | write graphify section to AGENTS.md (Codex) |
| graphify codex uninstall | remove graphify section from AGENTS.md |
| graphify opencode install | write graphify section to AGENTS.md + tool.execute.before plugin (OpenCode) |
| graphify opencode uninstall | remove graphify section from AGENTS.md + plugin |
| graphify kilo install | install native Kilo skill + command + AGENTS.md + .kilo plugin |
| graphify kilo uninstall | remove native Kilo skill + command + AGENTS.md + .kilo plugin |
| graphify aider install | write graphify section to AGENTS.md (Aider) |
| graphify aider uninstall | remove graphify section from AGENTS.md |
| graphify amp install | copy graphify skill + write AGENTS.md section (Amp) |
| graphify amp uninstall | remove graphify skill + AGENTS.md section (Amp) |
| graphify copilot install | copy graphify skill to \~/.copilot/skills (GitHub Copilot CLI) |
| graphify copilot uninstall | remove graphify skill from \~/.copilot/skills |
| graphify vscode install | configure VS Code Copilot Chat (skill + .github/copilot-instructions.md) |
| graphify vscode uninstall | remove VS Code Copilot Chat configuration |
| graphify claw install | write graphify section to AGENTS.md (OpenClaw) |
| graphify claw uninstall | remove graphify section from AGENTS.md |
| graphify droid install | write graphify section to AGENTS.md (Factory Droid) |
| graphify droid uninstall | remove graphify section from AGENTS.md |
| graphify trae install | write graphify section to AGENTS.md (Trae) |
| graphify trae uninstall | remove graphify section from AGENTS.md |
| graphify trae-cn install | write graphify section to AGENTS.md (Trae CN) |
| graphify trae-cn uninstall | remove graphify section from AGENTS.md |
| graphify antigravity install | write .agents/rules + .agents/workflows + skill (Google Antigravity) |
| graphify antigravity uninstall | remove .agents/rules, .agents/workflows, and skill |
| graphify hermes install | write skill to \~/.hermes/skills/graphify/ (Hermes) |
| graphify hermes uninstall | remove skill from \~/.hermes/skills/graphify/ |
| graphify kiro install | write skill to .kiro/skills/graphify/ + steering file (Kiro IDE/CLI) |
| graphify kiro uninstall | remove skill + steering file |
| graphify pi install | write skill to \~/.pi/agent/skills/graphify/ (Pi coding agent) |
| graphify pi uninstall | remove skill from \~/.pi/agent/skills/graphify/ |
| graphify pi guard install | register the native Pi guard extension via \`pi install\` |
| graphify pi guard uninstall | unregister it via \`pi remove\` |
| graphify pi guard path | print the guard package path (e.g. for \`omp plugin install\`) |
| graphify devin install | write skill to \~/.config/devin/skills/graphify/ (Devin CLI) |
| graphify devin uninstall | remove skill from \~/.config/devin/skills/graphify/ |
| graphify agents install | Add the skill to the shared agents folder (graphify skills install does the same) |
| graphify agents uninstall | Remove it (graphify skills uninstall does the same) |

## Graphify: options you can add

These go at the end of a command. The descriptions are Graphify's own words.

| **Command** | **What it does** |
| --- | --- |
| graphify uninstall --purge | also delete graphify-out/ directory |
| graphify path --graph \<path> | path to graph.json (default graphify-out/graph.json) |
| graphify path --directed | force a directed search (the default; |
| graphify path --undirected | ignore edge direction |
| graphify explain --all | list every connection (default: the 20 most connected) |
| graphify explain --graph \<path> | path to graph.json (default graphify-out/graph.json) |
| graphify section --max-chars N | cap on printed characters (default 8000) |
| graphify section --graph \<path> | path to graph.json (default graphify-out/graph.json) |
| graphify diagnose --graph \<path> | path to graph/extraction JSON |
| graphify diagnose --json | emit machine-readable JSON |
| graphify diagnose --max-examples N | max same-endpoint examples to print (default 5) |
| graphify diagnose --directed | force directed post-build simulation |
| graphify diagnose --undirected | force undirected post-build simulation |
| graphify diagnose --extract-path PATH | extractor source for suppression scan |
| graphify clone --branch \<branch> | checkout a specific branch (default: repo default) |
| graphify clone --out \<dir> | clone to a custom directory (default: \~/.graphify/repos/\<owner>/\<repo>) |
| graphify merge-graphs --out \<path> | output path (default: graphify-out/merged-graph.json) |
| graphify merge-graphs --previous \<path> | restore the previous merged clustering's community ids |
| graphify add --author "Name" | tag the author of the content |
| graphify add --contributor "Name" | tag who added it to the corpus |
| graphify add --dir \<path> | target directory (default: ./raw) |
| graphify update --force | overwrite graph.json even if the rebuild has fewer nodes |
| graphify update --no-cluster | skip clustering, write raw extraction only |
| graphify update --history | also fold the rebuilt graph into the bitemporal |
| graphify cluster-only --no-viz | skip graph.html generation (useful for >5000 node graphs / CI) |
| graphify cluster-only --graph \<path> | path to graph.json (default \<path>/graphify-out/graph.json) |
| graphify cluster-only --no-label | keep 'Community N' placeholders (skip LLM community naming) |
| graphify cluster-only --backend=\<name> | backend to use for community naming (default: auto-detect) |
| graphify cluster-only --model=\<name> | model to use for community naming (claude-cli also reads GRAPHIFY\_CLAUDE\_CLI\_MODEL) |
| graphify cluster-only --max-concurrency=N | parallel community-labeling LLM calls (default 4; forced to 1 for ollama/claude-cli) |
| graphify cluster-only --batch-size=N | communities per labeling LLM call (default 100, sized for \~16k context; use 40 for 8k) |
| graphify label --missing-only | keep existing labels and only name missing/placeholder communities |
| graphify label --backend=\<name> | backend to use (default: auto-detect from API keys) |
| graphify label --model=\<name> | model to use for community naming (claude-cli also reads GRAPHIFY\_CLAUDE\_CLI\_MODEL) |
| graphify label --max-concurrency=N | parallel labeling LLM calls (default 4; forced to 1 for ollama/claude-cli) |
| graphify label --batch-size=N | communities per labeling LLM call (default 100) |
| graphify query --dfs | use depth-first instead of breadth-first |
| graphify query --context C | explicit edge-context filter (repeatable) |
| graphify query --seed X | start at node X (id, label or file path; repeatable) |
| graphify query --budget N, --budget=N | cap output at N tokens (default 2000) |
| graphify query --depth N, --depth=N | traversal depth 1-6 (default 2) |
| graphify query --graph \<path> | path to graph.json (default graphify-out/graph.json) |
| graphify affected --relation R | edge relation to traverse in reverse (repeatable) |
| graphify affected --depth N | reverse traversal depth (default 2) |
| graphify affected --graph \<path> | path to graph.json (default graphify-out/graph.json) |
| graphify callers --depth N | also show callers-of-callers, indented per hop (default 1) |
| graphify god-nodes --top N | how many to show (default 10) |
| graphify god-nodes --graph \<path> | path to graph.json (default graphify-out/graph.json) |
| graphify god-nodes --json | emit JSON instead of text |
| graphify cycles --max-length N | maximum cycle length to report (default 5) |
| graphify cycles --top N | maximum number of cycles to show (default 20) |
| graphify cycles --graph \<path> | path to graph.json (default graphify-out/graph.json) |
| graphify cycles --json | emit JSON instead of text |
| graphify save-result --question Q | the question asked |
| graphify save-result --answer A | the answer to save |
| graphify save-result --type T | query type: query\|path\_query\|explain (default: query) |
| graphify save-result --nodes N1 N2 ... | source node labels cited in the answer |
| graphify save-result --outcome O | work-memory signal: useful\|dead\_end\|corrected |
| graphify save-result --correction TEXT | what the right answer was (pairs with --outcome corrected) |
| graphify save-result --memory-dir DIR | memory directory (default: graphify-out/memory) |
| graphify reflect --memory-dir DIR | memory directory (default: graphify-out/memory) |
| graphify reflect --out FILE | output path (default: graphify-out/reflections/LESSONS.md) |
| graphify reflect --graph PATH | graph.json, for community grouping + dropping stale nodes (optional) |
| graphify reflect --analysis PATH | .graphify\_analysis.json (optional, auto-detected next to --graph) |
| graphify reflect --labels PATH | .graphify\_labels.json (optional, auto-detected next to --graph) |
| graphify reflect --half-life-days N | signal weight halves every N days (default 30) |
| graphify reflect --min-corroboration N | distinct useful results to prefer a node (default 2) |
| graphify tree --graph PATH | path to graph.json (default graphify-out/graph.json) |
| graphify tree --output HTML | output path (default graphify-out/GRAPH\_TREE.html) |
| graphify tree --root PATH | filesystem root for the hierarchy |
| graphify tree --max-children N | cap children per node (default 200) |
| graphify tree --top-k-edges N | per-symbol outbound edges in inspector (default 12) |
| graphify tree --label NAME | project label in header |
| graphify extract --backend B | gemini\|kimi\|claude\|openai\|deepseek\|ollama (default: whichever API key is set) |
| graphify extract --model M | override backend default model |
| graphify extract --mode deep | aggressive INFERRED-edge semantic extraction |
| graphify extract --force | full re-scan and re-dispatch: skip the incremental |
| graphify extract --max-workers N | AST extraction subprocess count (default: cpu\_count) |
| graphify extract --token-budget N | per-chunk token cap for semantic extraction (default: 60000) |
| graphify extract --max-concurrency N | parallel semantic chunks in flight (default: 4; set 1 for local LLMs) |
| graphify extract --api-timeout S | per-request timeout in seconds for the LLM client (default: 600) |
| graphify extract --out DIR, --output DIR output dir (default: \<path>); writes \<DIR>/graphify-out/ |  |
| graphify extract --google-workspace | export .gdoc/.gsheet/.gslides shortcuts via gws before extraction |
| graphify extract --no-gitignore | ignore .gitignore and .git/info/exclude (prioritizes .graphifyignore) |
| graphify extract --no-cluster | skip clustering, write raw extraction only |
| graphify extract --code-only | index code (local AST, no API key) and skip doc/paper/image files |
| graphify extract --postgres DSN | extract schema from a live PostgreSQL database |
| graphify extract --cargo | extract crate→crate deps from Cargo.toml |
| graphify extract --global | also merge the resulting graph into the global graph |
| graphify extract --as \<tag> | repo tag for --global (default: target directory name) |
| graphify global --as \<tag> | repo tag (default: parent directory name) |

## Graphify: commands other programs use

Graphify runs these by itself and does not show them in its help. You never need to type them.

| **Command** | **What it does** |
| --- | --- |
| graphify hook-check | Does nothing. It is kept so that older setups do not break |
| graphify hook-guard | Reminds the assistant to use the map |
| graphify cache-check | Looks for saved results |
| graphify merge-chunks | Joins partial results |
| graphify merge-semantic | Joins saved and new results |
| graphify-mcp | A separate program that lets AI apps ask the map questions |

# All OmniRoute commands

These are all 465 commands of OmniRoute 3.8.56, apart from the direct API commands, which have their own tab. The descriptions are mostly OmniRoute's own words. The line under each heading explains the group simply.

In Windows PowerShell, type omniroute.cmd instead of omniroute. Words in \<angle brackets> must be filled in, without the brackets. Words in \[square brackets\] are optional. A command that only groups others is listed too.

Add --help to the end of any command to see its options, for example: omniroute.cmd keys --help

Be careful with commands that say delete, remove, reset, restore, uninstall or export. There is also a separate program, omniroute-reset-password, which sets a new dashboard password.

## Commands that stand alone

| **Command** | **What it does** |
| --- | --- |
| omniroute open \[resource\] \[id\] | Open a specific OmniRoute dashboard page in the browser |
| omniroute chat \[prompt\] | Send a one-shot chat prompt to OmniRoute |
| omniroute stream \[prompt\] | Stream a chat response with SSE inspection modes |
| omniroute simulate \[prompt\] | Dry-run routing simulation : show which providers would be selected without calling upstream |
| omniroute cost | Show cost report with breakdown by provider, model, combo, or API key |
| omniroute serve | Start the OmniRoute server (default action) |
| omniroute stop | Stop the OmniRoute server |
| omniroute restart | Restart the OmniRoute server |
| omniroute dashboard | Open the OmniRoute dashboard in a browser |
| omniroute doctor | OmniRoute Doctor |
| omniroute provider \[subcommand\] | Manage provider connections (use 'providers' for the full interface) |
| omniroute status | Show OmniRoute status dashboard |
| omniroute logs | Stream or export request logs |
| omniroute update | Check for a new version and update |
| omniroute uninstall | Uninstall OmniRoute: stop the PM2 process and remove the global npm package |
| omniroute restore \[backupId\] | Restore from a backup |
| omniroute test \[provider\] \[model\] | Test a provider connection |
| omniroute repair | Repair native deps (alias for \`runtime repair\`) |
| omniroute repl | Interactive multi-turn REPL with LLM |
| omniroute launch \[claudeArgs...\] | Launch an AI coding tool pointed at OmniRoute: omniroute launch \<tool> (Claude Code when no tool is named) |
| omniroute launch-codex \[codexArgs...\] | Launch Codex CLI pointed at OmniRoute (local or remote VPS) |
| omniroute fcc-claude \[claudeArgs...\] | FCC-style launcher: Claude Code with built-in fallback chain and dual-upstream version tracking |
| omniroute run \<target> \[toolArgs...\] | Launch a supported CLI target through OmniRoute |
| omniroute setup-codex | Fetch the live model catalog from OmniRoute (local or remote VPS) and generate \~/.codex/\<name>.config.toml profiles for each supported model |
| omniroute setup-claude | Fetch the live model catalog from OmniRoute (local or remote VPS) and generate \~/.claude/profiles/\<name>/ Claude Code profiles (CLAUDE\_CONFIG\_DIR) for each model |
| omniroute setup-opencode | Generate the OmniRoute openai-compatible provider in the active OpenCode config from the live model catalog (local or remote VPS) |
| omniroute setup-omp | Generate the OmniRoute provider in Oh My Pi's \~/.omp/agent/models.yml and merge model roles into config.yml (local or remote OmniRoute) |
| omniroute setup-cline | Configure Cline for OmniRoute: write \~/.cline/data (CLI mode) + print VS Code extension settings |
| omniroute setup-kilo | Configure Kilo Code for OmniRoute: write \~/.local/share/kilo/auth.json (CLI) + VS Code kilocode.\* settings |
| omniroute setup-5dive | Point a 5dive agent fleet's claude seats at OmniRoute (writes a 5dive auth profile) |
| omniroute setup-continue | Generate \~/.continue/config.yaml (Continue / cn CLI) from the OmniRoute model catalog |
| omniroute setup-cursor | Print the steps to point Cursor at OmniRoute (chat panel; Cursor config is not file-writable) |
| omniroute setup-roo | Configure Roo Code for OmniRoute: write a Roo import JSON + autoImport pointer + print UI steps |
| omniroute setup-crush | Generate the OmniRoute openai-compat provider in \~/.config/crush/crush.json |
| omniroute setup-zed | Add OmniRoute as an OpenAI-compatible provider in Zed's settings.json |
| omniroute setup-goose | Configure Goose for OmniRoute: write \~/.config/goose/config.yaml + print the env recipe |
| omniroute setup-whycodes | Configure WhyCodes for OmniRoute: write config.toml \[providers.omniroute\] + default model |
| omniroute setup-aider | Configure Aider for OmniRoute: write \~/.aider.conf.yml + print the env recipe |
| omniroute setup-qwen | Configure Qwen Code's upstream V4 modelProviders format for OmniRoute |
| omniroute setup-gemini | Configure Google Gemini CLI's native endpoint for OmniRoute |
| omniroute connect \<host> | Connect to a remote OmniRoute server and enter remote mode |
| omniroute configure \<cli> | Pick a provider+model from the active server and configure a supported local CLI |
| omniroute api | Direct REST API access (generated from OpenAPI spec) |

## a2a

Lets AI agents hand jobs to each other.

| **Command** | **What it does** |
| --- | --- |
| omniroute a2a | Agent-to-Agent (A2A) server |
| omniroute a2a status | Show A2A server status |
| omniroute a2a card | Print the Agent Card JSON |
| omniroute a2a skills | List available A2A skills from the agent card |
| omniroute a2a invoke \<skill> | Invoke an A2A skill and return the task ID |
| omniroute a2a tasks | Manage A2A tasks |
| omniroute a2a tasks list | Show the list of a2a tasks |
| omniroute a2a tasks get \<id> | Show one of the a2a tasks |
| omniroute a2a tasks cancel \<id> | Cancel one of the a2a tasks |
| omniroute a2a tasks watch \<id> | Poll task status until completion |
| omniroute a2a tasks stream \<id> | Stream task execution events via SSE |
| omniroute a2a tasks logs \<id> | Show task messages and artifacts |

## audit

The record of who did what.

| **Command** | **What it does** |
| --- | --- |
| omniroute audit | Access compliance and MCP audit logs |
| omniroute audit tail | Show recent audit log entries |
| omniroute audit search \<query> | Search audit log entries by keyword |
| omniroute audit export \<file> | Export audit log to file |
| omniroute audit stats | Show audit log statistics |
| omniroute audit get \<id> | Get a single audit log entry by ID |

## auth

Careful: this prints your saved provider passwords in readable form. Never share its output.

| **Command** | **What it does** |
| --- | --- |
| omniroute auth | Export DECRYPTED provider credentials (local-only, plaintext output) |
| omniroute auth export | Export DECRYPTED provider credentials (local-only, plaintext output) |

## autostart

Start OmniRoute by itself when the computer turns on.

| **Command** | **What it does** |
| --- | --- |
| omniroute autostart | Manage OmniRoute autostart at boot (Linux: systemd user service) |
| omniroute autostart enable | Enable autostart at boot (other name: on, true) |
| omniroute autostart disable | Disable autostart at boot (other name: off, false) |
| omniroute autostart toggle | Toggle autostart at boot |
| omniroute autostart status | Show autostart status |

## backup

Save a copy of your OmniRoute data.

| **Command** | **What it does** |
| --- | --- |
| omniroute backup | Create a backup of OmniRoute data |
| omniroute backup create | Create a backup of OmniRoute data |
| omniroute backup auto | Backup Schedule |
| omniroute backup auto enable | Enable scheduled automatic backups |
| omniroute backup auto disable | Disable scheduled automatic backups |
| omniroute backup auto status | Show current backup schedule status |

## batches

Send many AI jobs in one go.

| **Command** | **What it does** |
| --- | --- |
| omniroute batches | Manage OpenAI-compatible batch jobs |
| omniroute batches list | Show the list of batches |
| omniroute batches get \<batchId> | Show one of the batches |
| omniroute batches create | Create a batch job |
| omniroute batches submit | Upload JSONL file and create batch |
| omniroute batches cancel \<batchId> | Cancel one of the batches |
| omniroute batches wait \<batchId> | Wait until a batch finishes |
| omniroute batches output \<batchId> | Get the results of a batch |
| omniroute batches errors \<batchId> | Get the errors of a batch |

## cache

Saved answers that can be reused.

| **Command** | **What it does** |
| --- | --- |
| omniroute cache | Manage response cache |
| omniroute cache status | Show cache statistics (other name: stats) |
| omniroute cache clear | Clear all cached responses |

## cloud

Give tasks to AI agents that run on the internet, such as Codex, Devin and Jules.

| **Command** | **What it does** |
| --- | --- |
| omniroute cloud | Manage cloud AI agent tasks (codex, devin, jules) |
| omniroute cloud agents | List available cloud agents |
| omniroute cloud codex | Manage codex cloud agent tasks |
| omniroute cloud codex task | Manage cloud agent tasks |
| omniroute cloud codex task create | Create a new agent task |
| omniroute cloud codex task list | List agent tasks |
| omniroute cloud codex task get \<taskId> | Get task details by ID |
| omniroute cloud codex task status \<taskId> | Print task status (running\|completed\|failed\|cancelled) |
| omniroute cloud codex task cancel \<taskId> | Cancel a running task |
| omniroute cloud codex task approve \<taskId> | Approve the agent plan to start execution |
| omniroute cloud codex task message \<taskId> \<message> | Send a message to a running task |
| omniroute cloud codex sources \<taskId> | List source files produced by a task |
| omniroute cloud codex auth | Authorize {agent} via OAuth |
| omniroute cloud devin | Manage devin cloud agent tasks |
| omniroute cloud devin task | Manage cloud agent tasks |
| omniroute cloud devin task create | Create a new agent task |
| omniroute cloud devin task list | List agent tasks |
| omniroute cloud devin task get \<taskId> | Get task details by ID |
| omniroute cloud devin task status \<taskId> | Print task status (running\|completed\|failed\|cancelled) |
| omniroute cloud devin task cancel \<taskId> | Cancel a running task |
| omniroute cloud devin task approve \<taskId> | Approve the agent plan to start execution |
| omniroute cloud devin task message \<taskId> \<message> | Send a message to a running task |
| omniroute cloud devin sources \<taskId> | List source files produced by a task |
| omniroute cloud devin auth | Authorize {agent} via OAuth |
| omniroute cloud jules | Manage jules cloud agent tasks |
| omniroute cloud jules task | Manage cloud agent tasks |
| omniroute cloud jules task create | Create a new agent task |
| omniroute cloud jules task list | List agent tasks |
| omniroute cloud jules task get \<taskId> | Get task details by ID |
| omniroute cloud jules task status \<taskId> | Print task status (running\|completed\|failed\|cancelled) |
| omniroute cloud jules task cancel \<taskId> | Cancel a running task |
| omniroute cloud jules task approve \<taskId> | Approve the agent plan to start execution |
| omniroute cloud jules task message \<taskId> \<message> | Send a message to a running task |
| omniroute cloud jules sources \<taskId> | List source files produced by a task |
| omniroute cloud jules auth | Authorize {agent} via OAuth |

## combo

A combo is a list of models that back each other up.

| **Command** | **What it does** |
| --- | --- |
| omniroute combo | Combos |
| omniroute combo list | List configured routing combos |
| omniroute combo switch \<name> | Activate a routing combo |
| omniroute combo create \<name> | Create a new routing combo |
| omniroute combo delete \<name> | Delete a routing combo |
| omniroute combo suggest | Suggest the best combo for a task using AI scoring |

## completion

Makes the Tab key finish OmniRoute commands for you.

| **Command** | **What it does** |
| --- | --- |
| omniroute completion | Generate or install shell completion scripts |
| omniroute completion zsh | Print zsh completion script |
| omniroute completion bash | Print bash completion script |
| omniroute completion fish | Print fish completion script |
| omniroute completion install \[shell\] | Install completion script globally for detected shell |
| omniroute completion refresh | Refresh cache of combos/providers/models |
| omniroute completion \<shell> | Print completion script for shell (bash, zsh, fish) |

## compression

Shrinks messages so they cost less.

| **Command** | **What it does** |
| --- | --- |
| omniroute compression | Configure and inspect the OmniRoute compression pipeline |
| omniroute compression status | Show current compression status and settings |
| omniroute compression configure | Configure compression settings |
| omniroute compression engine | Get or set the active compression engine |
| omniroute compression engine set \<name> | Choose the compression engine |
| omniroute compression engine get | Show the compression engine in use |
| omniroute compression combos | Manage compression combo statistics |
| omniroute compression combos list | Show the list of compression combos |
| omniroute compression combos stats | Show numbers about the compression combos |
| omniroute compression rules | Manage compression rules |
| omniroute compression rules list | Show the list of compression rules |
| omniroute compression rules add | Add to the compression rules |
| omniroute compression rules remove \<id> | Remove one from the compression rules |
| omniroute compression language-packs | List available compression language packs |
| omniroute compression preview | Preview compression effect on a request |

## config

Read or change settings.

| **Command** | **What it does** |
| --- | --- |
| omniroute config | Show or update CLI tool configuration |
| omniroute config list | List all CLI tools and config status |
| omniroute config get \<tool> | Show current config for a tool |
| omniroute config set \<tool> | Write config for a tool |
| omniroute config validate \<tool> | Validate config format without writing |
| omniroute config disconnect \<tool> | Point a client back to its own provider without OmniRoute running (Claude Code, Codex) |
| omniroute config reconnect \<tool> | Point a client back to OmniRoute with the settings saved while it was connected (works with OmniRoute stopped) |
| omniroute config opencode | Generate OpenCode config (alias for 'config set opencode') |
| omniroute config lang | Manage CLI display language |
| omniroute config lang get | Show the currently active language code |
| omniroute config lang set \<code> | Set the display language and save it to config |
| omniroute config lang list | List all available languages |
| omniroute config contexts | Manage server contexts/profiles (add, use, list, show, remove, rename, export, import) (other name: context) |
| omniroute config contexts list | List all contexts |
| omniroute config contexts add \<name> | Add a new context |
| omniroute config contexts use \<name> | Switch active context |
| omniroute config contexts current | Show the active context (server, auth, scope) |
| omniroute config contexts show \<name> | Show context details |
| omniroute config contexts remove \<name> | Remove a context |
| omniroute config contexts rename \<old> \<new> | Rename a context |
| omniroute config contexts export | Export contexts to JSON |
| omniroute config contexts import \<file> | Import contexts from a JSON file |
| omniroute config contexts migrate | Move legacy plaintext context credentials to the OS keychain |

## context-eng

Fine control over how messages are shortened.

| **Command** | **What it does** |
| --- | --- |
| omniroute context-eng | Configure context engineering pipeline (Caveman, RTK) (other name: ctx) |
| omniroute context-eng analytics | Show numbers about context saving |
| omniroute context-eng caveman | Manage Caveman context compressor |
| omniroute context-eng caveman config | Show or update Caveman config |
| omniroute context-eng caveman config show | Show the context-eng caveman config |
| omniroute context-eng caveman config set | Change the context-eng caveman config |
| omniroute context-eng rtk | Manage RTK context optimizer |
| omniroute context-eng rtk config | Show or update RTK config |
| omniroute context-eng rtk config show | Show the context-eng rtk config |
| omniroute context-eng rtk config set | Change the context-eng rtk config |
| omniroute context-eng rtk filters | Manage RTK filters |
| omniroute context-eng rtk filters list | Show the list of context-eng rtk filters |
| omniroute context-eng rtk filters add | Add to the context-eng rtk filters |
| omniroute context-eng rtk filters remove \<id> | Remove one from the context-eng rtk filters |
| omniroute context-eng rtk test | Test the RTK filters |
| omniroute context-eng rtk raw-output \<id> | Show the full text before it was shortened |
| omniroute context-eng combos | Context-aware combo management |
| omniroute context-eng combos list | Show the list of context-eng combos |
| omniroute context-eng combos get \<id> | Show one of the context-eng combos |
| omniroute context-eng combos assignments \<id> | Show where a combo is used |

## contexts

Save several OmniRoute servers and switch between them.

| **Command** | **What it does** |
| --- | --- |
| omniroute contexts | Manage server contexts/profiles (add, use, list, show, remove, rename, export, import) (other name: context) |
| omniroute contexts list | List all contexts |
| omniroute contexts add \<name> | Add a new context |
| omniroute contexts use \<name> | Switch active context |
| omniroute contexts current | Show the active context (server, auth, scope) |
| omniroute contexts show \<name> | Show context details |
| omniroute contexts remove \<name> | Remove a context |
| omniroute contexts rename \<old> \<new> | Rename a context |
| omniroute contexts export | Export contexts to JSON |
| omniroute contexts import \<file> | Import contexts from a JSON file |
| omniroute contexts migrate | Move legacy plaintext context credentials to the OS keychain |

## deploy

Make the files needed to run OmniRoute on a server.

| **Command** | **What it does** |
| --- | --- |
| omniroute deploy | Generate deployment artifacts |
| omniroute deploy k8s | Print Kubernetes manifests for this instance on stdout (other name: kubernetes) |
| omniroute deploy k8s provision | Print the commands for standing up a k3s cluster (never runs them) |

## env

See and change environment variables, which are named settings.

| **Command** | **What it does** |
| --- | --- |
| omniroute env | Show and manage environment variables |
| omniroute env show | Show current environment variables (other name: list) |
| omniroute env get \<key> | Get a single environment variable |
| omniroute env set \<key> \<value> | Set an environment variable (current session only) |

## eval

Give models a test and compare the marks.

| **Command** | **What it does** |
| --- | --- |
| omniroute eval | Manage eval suites and runs |
| omniroute eval suites | Manage eval suites |
| omniroute eval suites list | List eval suites |
| omniroute eval suites get \<suiteId> | Get eval suite details by ID |
| omniroute eval suites create | Create an eval suite from a JSON file |
| omniroute eval run \<suiteId> | Start an eval run for a suite |
| omniroute eval list | List eval runs |
| omniroute eval get \<runId> | Get eval run details by ID |
| omniroute eval results \<runId> | Show sample results for an eval run |
| omniroute eval cancel \<runId> | Cancel a running eval |
| omniroute eval scorecard \<runId> | Show scorecard for a completed eval run |

## files

Upload and manage files.

| **Command** | **What it does** |
| --- | --- |
| omniroute files | Manage files (upload, list, get, download, delete) |
| omniroute files list | Show the list of files |
| omniroute files get \<fileId> | Get file metadata |
| omniroute files upload \<path> | Upload a file |
| omniroute files content \<fileId> | Download file content |
| omniroute files delete \<fileId> | Delete one of the files |

## gateway

Check or control the server that "omniroute launch" started.

| **Command** | **What it does** |
| --- | --- |
| omniroute gateway | Inspect or control the gateway that omniroute launch started |
| omniroute gateway status | Show whether the gateway runs and who owns it |
| omniroute gateway keep | Keep the launcher-started gateway running after the last launch exits |
| omniroute gateway stop | Stop the gateway a launcher started (not one you started yourself) |

## health

Is the server working well?

| **Command** | **What it does** |
| --- | --- |
| omniroute health | Check server health and component status |
| omniroute health components | List health components and their status |
| omniroute health watch | Live dashboard : refresh every N seconds |

## keys

Manage API keys, which are like passwords for AI services.

| **Command** | **What it does** |
| --- | --- |
| omniroute keys | API Keys |
| omniroute keys add \<provider> \[apiKey\] | Add or update an API key for a provider |
| omniroute keys list | List all configured API keys |
| omniroute keys remove \<provider> | Remove an API key for a provider |
| omniroute keys regenerate \<id> | Regenerate an OmniRoute API key |
| omniroute keys revoke \<id> | Revoke an OmniRoute API key |
| omniroute keys reveal \<id> | Reveal the unmasked API key value |
| omniroute keys usage \<id> | Show recent usage for an API key |
| omniroute keys policy | Key Policy |
| omniroute keys policy show \<id> | Show rate/cost policy for a key |
| omniroute keys policy set \<id> | Set rate/cost policy for a key |
| omniroute keys expiration | Key Expiration |
| omniroute keys expiration list | List keys expiring soon |
| omniroute keys rotate \<id> | Generate a new key and invalidate the old one |

## login

Sign in on your own computer for an OmniRoute that runs somewhere else.

| **Command** | **What it does** |
| --- | --- |
| omniroute login | Local OAuth helpers for remote OmniRoute installs (run on your own machine) |
| omniroute login antigravity | Authorize Antigravity locally and print a credential blob to paste remotely |

## mcp

MCP is a standard way to give AI apps extra tools.

| **Command** | **What it does** |
| --- | --- |
| omniroute mcp | MCP Server |
| omniroute mcp status | Show MCP server status |
| omniroute mcp restart | Restart the MCP server |
| omniroute mcp enable | Enable the MCP server |
| omniroute mcp disable | Disable the MCP server |
| omniroute mcp call \<tool> \[argsJson\] | Invoke an MCP tool directly |
| omniroute mcp scopes | List available MCP scopes |

## memory

Things OmniRoute remembers between chats.

| **Command** | **What it does** |
| --- | --- |
| omniroute memory | Manage OmniRoute conversational memory (FTS5 + vector) |
| omniroute memory search \<query> | Search memory entries by semantic query |
| omniroute memory add | Add a new memory entry |
| omniroute memory clear | Delete memory entries matching filters |
| omniroute memory list | List memory entries without search ranking |
| omniroute memory get \<id> | Get a single memory entry by ID |
| omniroute memory delete \<id> | Delete a memory entry by ID |
| omniroute memory health | Show memory subsystem health (FTS5 + Qdrant) |

## models

See which AI models you can use.

| **Command** | **What it does** |
| --- | --- |
| omniroute models \[provider\] | List available models (requires server) |
| omniroute models manual \<provider> | List manual model metadata from the selected server |
| omniroute models add \<provider> \<model-id> | Add an unverified manual model, then verify persistence |
| omniroute models edit \<provider> \<model-id> | Edit manual model metadata, then verify persistence |
| omniroute models remove \<provider> \<model-id> | Remove only a manual model override, then verify persistence |
| omniroute models test-add \<model> | Validate an OpenAI-compatible model on one strict connection, then add it after a synthetic tool round-trip |

## nodes

The addresses that OmniRoute sends requests to.

| **Command** | **What it does** |
| --- | --- |
| omniroute nodes | Manage provider nodes (endpoints) (other name: provider-nodes) |
| omniroute nodes list | Show the list of nodes |
| omniroute nodes get \<nodeId> | Show one of the nodes |
| omniroute nodes add | Add to the nodes |
| omniroute nodes update \<nodeId> | Change one of the nodes |
| omniroute nodes remove \<nodeId> | Remove one from the nodes |
| omniroute nodes validate | Check that a node works |
| omniroute nodes test \<nodeId> | Send test request to node |
| omniroute nodes metrics \<nodeId> | Show node metrics |

## oauth

Connect a provider by signing in instead of pasting a key.

| **Command** | **What it does** |
| --- | --- |
| omniroute oauth | Manage OAuth provider connections |
| omniroute oauth providers | List OAuth-capable providers and their flow types |
| omniroute oauth start | Start OAuth authorization flow for a provider |
| omniroute oauth status | List active OAuth connections |
| omniroute oauth revoke | Revoke an OAuth connection |

## oneproxy

Manage a shared set of proxies, which are middle computers that pass on requests.

| **Command** | **What it does** |
| --- | --- |
| omniroute oneproxy | Manage the OneProxy upstream pool |
| omniroute oneproxy status | Show the proxy pool status |
| omniroute oneproxy stats | Show numbers about the proxy pool |
| omniroute oneproxy fetch | Fetch proxies from the pool |
| omniroute oneproxy rotate | Force proxy rotation |
| omniroute oneproxy config | Show or update OneProxy config |
| omniroute oneproxy config show | Show the oneproxy config |
| omniroute oneproxy config set | Change the oneproxy config |
| omniroute oneproxy pool | List current proxy pool with metrics |

## openapi

Read and try the list of addresses the server offers.

| **Command** | **What it does** |
| --- | --- |
| omniroute openapi | Access and test the OmniRoute OpenAPI spec |
| omniroute openapi dump | Dump OpenAPI spec to stdout or file |
| omniroute openapi validate | Validate the OpenAPI spec |
| omniroute openapi try \<path> | Test an API endpoint via the spec |
| omniroute openapi endpoints | List all API endpoints |
| omniroute openapi paths | List all API paths |

## packs

Add optional extra parts.

| **Command** | **What it does** |
| --- | --- |
| omniroute packs | Manage optional runtime packs (ML / browser automation) |
| omniroute packs list | List optional packs and their install state |
| omniroute packs install \<name> | Install an optional pack into DATA\_DIR |
| omniroute packs verify \[name\] | Verify installed packs against the shipped checksum index |
| omniroute packs remove \<name> | Remove an installed optional pack |

## plugin

Add-ons that bring new commands.

| **Command** | **What it does** |
| --- | --- |
| omniroute plugin | Manage CLI plugins (omniroute-cmd-\*) |
| omniroute plugin list | List installed plugins |
| omniroute plugin install \<name> | Install a plugin from npm or local path |
| omniroute plugin remove \<name> | Remove an installed plugin (other name: uninstall) |
| omniroute plugin info \<name> | Show details for an installed plugin |
| omniroute plugin search \[query\] | Search npm registry for available plugins |
| omniroute plugin update \[name\] | Update installed plugin(s) |
| omniroute plugin scaffold \<name> | Scaffold a new plugin boilerplate |

## policy

Rules about who may do what.

| **Command** | **What it does** |
| --- | --- |
| omniroute policy | Manage OmniRoute authorization policies |
| omniroute policy list | List policies |
| omniroute policy get \<id> | Get policy details by ID |
| omniroute policy create | Create a policy from a JSON file |
| omniroute policy update \<id> | Update a policy from a JSON file |
| omniroute policy delete \<id> | Delete a policy by ID |
| omniroute policy evaluate | Dry-run policy evaluation (exit 0=allowed, 4=denied) |
| omniroute policy export \<file> | Export all policies to a JSON file |
| omniroute policy import \<file> | Import policies from a JSON file |

## pricing

What each model costs.

| **Command** | **What it does** |
| --- | --- |
| omniroute pricing | Manage pricing data for models |
| omniroute pricing sync | Sync prices from upstream sources |
| omniroute pricing list | Show the list of pricing |
| omniroute pricing get \<model> | Show the price of one model |
| omniroute pricing defaults | Manage default pricing |
| omniroute pricing defaults show | Show the pricing defaults |
| omniroute pricing defaults set | Change the pricing defaults |
| omniroute pricing diff | Show divergence from upstream prices |

## providers

Add and check AI companies such as OpenAI or Google.

| **Command** | **What it does** |
| --- | --- |
| omniroute providers | Providers |
| omniroute providers available | Show available providers in the OmniRoute catalog |
| omniroute providers list | List configured provider connections |
| omniroute providers test \<idOrName> | Test a configured provider connection |
| omniroute providers test-all | Test all active provider connections |
| omniroute providers validate | Validate local provider configuration without calling upstream |
| omniroute providers rotate \<idOrName> | Rotate the upstream API key for a provider connection |
| omniroute providers status | Show key health for all provider connections (age, expiry, cooldown) |
| omniroute providers add \<provider> | Add an API-key provider connection through the active local/remote server |
| omniroute providers import \<file> | Import provider connections from a JSON file |
| omniroute providers auth \<provider> | Start an existing OAuth flow for a provider |
| omniroute providers remove \<idOrName> | Remove one provider connection from the active local/remote server |
| omniroute providers edit \<idOrName> | Edit one provider connection on the active local/remote server |
| omniroute providers metrics | Show provider performance metrics (latency, success rate, cost) |
| omniroute providers metric \<connectionId> \<metric> | Get a single metric value for a specific connection |

## quota

How much of your allowance is left.

| **Command** | **What it does** |
| --- | --- |
| omniroute quota | Show provider quota usage |
| omniroute quota status | Show truthful OmniRoute gateway, quota, pool, and circuit state |
| omniroute quota preview | Preview allocation enforcement without an upstream request |
| omniroute quota ensure \<json> | Idempotently create or update a quota pool from a JSON object |

## radar

The saved lists of models and providers, and how to refresh them.

| **Command** | **What it does** |
| --- | --- |
| omniroute radar | Inspect and synchronize the local Radar catalog feeds |
| omniroute radar status | Show local Radar settings and feed cache status |
| omniroute radar sync | Synchronize catalog, referrals, offers, and Intel through the local server |
| omniroute radar star | Unlock with GitHub |

## redis

A small helper database. It needs Docker or Podman.

| **Command** | **What it does** |
| --- | --- |
| omniroute redis | Launch a 1-click local Redis container (Podman or Docker) for OmniRoute caching and quota tracking |
| omniroute redis up | Start the local Redis container |
| omniroute redis down | Stop and remove the local Redis container |
| omniroute redis status | Show status of the local Redis container |

## resilience

How OmniRoute copes when a provider fails.

| **Command** | **What it does** |
| --- | --- |
| omniroute resilience | Inspect and manage resilience mechanisms |
| omniroute resilience status | Show the overall failure protection status |
| omniroute resilience breakers | Show circuit breakers, which pause a failing provider |
| omniroute resilience cooldowns | Show what is resting after an error |
| omniroute resilience lockouts | Show what is locked out for now |
| omniroute resilience reset | Reset breaker/cooldown state |
| omniroute resilience profile | Manage resilience profile |
| omniroute resilience profile show | Show the resilience profile |
| omniroute resilience profile set \<name> | Choose the failure protection profile |
| omniroute resilience config | Manage resilience config |
| omniroute resilience config show | Show the resilience config |
| omniroute resilience config set | Change the resilience config |

## runtime

Helper parts that OmniRoute needs to run.

| **Command** | **What it does** |
| --- | --- |
| omniroute runtime | Manage native runtime dependencies |
| omniroute runtime check | Check status of native deps in runtime directory |
| omniroute runtime update-agy | Update the installed Antigravity CLI using its official updater |
| omniroute runtime repair | Repair the installed native package |
| omniroute runtime clean | Remove runtime directory (frees disk space) |

## sessions

Chats that are active now.

| **Command** | **What it does** |
| --- | --- |
| omniroute sessions | Inspect and manage active sessions |
| omniroute sessions list | Show the list of sessions |
| omniroute sessions show \<sessionId> | Show one session |
| omniroute sessions expire \<sessionId> | End one session |
| omniroute sessions expire-all | End all sessions |
| omniroute sessions current | Show the current session |

## setup

First-time setup.

| **Command** | **What it does** |
| --- | --- |
| omniroute setup | OmniRoute Setup |
| omniroute setup opencode | Install and configure the bundled @omniroute/opencode-plugin for OpenCode |

## skills

Extra abilities for the AI.

| **Command** | **What it does** |
| --- | --- |
| omniroute skills | Manage OmniRoute skills (sandbox, builtin, custom, hybrid, skillssh) |
| omniroute skills list | List installed skills |
| omniroute skills get \<id> | Get details for a skill by ID |
| omniroute skills install | Install a skill from file or URL |
| omniroute skills enable \<id> | Enable a skill by ID |
| omniroute skills disable \<id> | Disable a skill by ID |
| omniroute skills delete \<id> | Delete a skill by ID |
| omniroute skills execute \<id> | Execute a skill by ID |
| omniroute skills executions | List skill execution history |
| omniroute skills skillssh | Manage skills installed via SSH |
| omniroute skills skillssh list | List skills from skills.sh |
| omniroute skills skillssh install \<url> | Install a skill from skills.sh |
| omniroute skills marketplace | Browse and install skills from the marketplace |
| omniroute skills marketplace search \[query\] | Search marketplace packages |
| omniroute skills marketplace info \<packageId> | Show package details and readme |
| omniroute skills marketplace install \<packageId> | Install a marketplace package |
| omniroute skills marketplace categories | List marketplace categories |
| omniroute skills marketplace featured | Show featured marketplace packages |

## sync

Copy settings from one OmniRoute to another.

| **Command** | **What it does** |
| --- | --- |
| omniroute sync | Sync configuration between OmniRoute instances |
| omniroute sync push | Run a cloud sync now (cloud sync must already be enabled) |
| omniroute sync pull \[outPath\] | Download the server's full backup archive (.tar.gz) to \[outPath\] |
| omniroute sync bundle \<outPath> | Download the config-sync bundle (JSON, includes credentials) with a sync token |
| omniroute sync import \<bundlePath> | Replace the server database with a .sqlite backup |
| omniroute sync initialize | Set up syncing |
| omniroute sync tokens | Manage sync tokens |
| omniroute sync tokens list | Show the list of sync tokens |
| omniroute sync tokens create | Create one of the sync tokens |
| omniroute sync tokens revoke \<id> | Cancel a sync token |
| omniroute sync status | Show the status of sync |

## tags

Labels to sort things.

| **Command** | **What it does** |
| --- | --- |
| omniroute tags | Manage resource tags |
| omniroute tags list | Show the list of tags |
| omniroute tags add \<name> | Add to the tags |
| omniroute tags remove \<id> | Remove one from the tags |
| omniroute tags assign | Put a tag on something |
| omniroute tags unassign | Take a tag off something |
| omniroute tags resources \<tagName> | Show what has a tag |

## telemetry

Measurements of how the server is doing.

| **Command** | **What it does** |
| --- | --- |
| omniroute telemetry | Access aggregated telemetry data |
| omniroute telemetry summary | Show aggregated telemetry summary |
| omniroute telemetry export | Export telemetry events to JSONL |

## tokens

Limited passes for using a remote server.

| **Command** | **What it does** |
| --- | --- |
| omniroute tokens | Manage scoped CLI access tokens (remote mode) |
| omniroute tokens create | Create a new access token (requires admin scope) |
| omniroute tokens list | List access tokens (masked) |
| omniroute tokens revoke \<idOrPrefix> | Revoke an access token by id or display prefix |
| omniroute tokens scopes | Explain the three access-token scopes |

## translator

Change a request from one AI company's format to another.

| **Command** | **What it does** |
| --- | --- |
| omniroute translator | Translate request bodies between LLM formats (other name: translate) |
| omniroute translator detect | Detect body format |
| omniroute translator translate | Convert body from one format to another |
| omniroute translator send | Translate and dispatch upstream |
| omniroute translator stream | Stream-translate a request body |
| omniroute translator history | Show past translations |

## tray

The small icon near the clock.

| **Command** | **What it does** |
| --- | --- |
| omniroute tray | Control the system tray icon |
| omniroute tray show | Show the tray icon (if server is running with --tray) |
| omniroute tray hide | Hide the tray icon |
| omniroute tray quit | Quit OmniRoute via tray |

## tunnel

Makes your local OmniRoute reachable from the internet. Ask an adult first.

| **Command** | **What it does** |
| --- | --- |
| omniroute tunnel | Tunnels |
| omniroute tunnel list | List active tunnels |
| omniroute tunnel create \[type\] | Create a tunnel |
| omniroute tunnel stop \<type> | Stop a tunnel |
| omniroute tunnel status \<type> | Show detailed status of a tunnel |
| omniroute tunnel logs \<type> | Show logs for a tunnel |
| omniroute tunnel info \<type> | Show configuration details of a tunnel |
| omniroute tunnel rotate \<type> | Generate a new tunnel URL |

## usage

How much you used and what it cost.

| **Command** | **What it does** |
| --- | --- |
| omniroute usage | Usage analytics, budgets, quotas, and logs |
| omniroute usage analytics | Show aggregated usage analytics |
| omniroute usage budget | Manage cost budgets |
| omniroute usage budget list | Show the list of usage budget |
| omniroute usage budget get \[scope\] | Show one of the usage budget |
| omniroute usage budget set \<amount> | Set a budget |
| omniroute usage budget reset \[scope\] | Reset a budget |
| omniroute usage quota | Show provider quota usage |
| omniroute usage agy | Show quota for the locally signed-in Antigravity CLI account |
| omniroute usage logs | Show request call logs |
| omniroute usage utilization | Show API key utilization metrics |
| omniroute usage history | Show request history |
| omniroute usage proxy-logs | Show proxy-level request logs |

## webhooks

Automatic messages to another website when something happens.

| **Command** | **What it does** |
| --- | --- |
| omniroute webhooks | Manage OmniRoute webhooks |
| omniroute webhooks events | List all available webhook event types |
| omniroute webhooks list | List configured webhooks |
| omniroute webhooks get \<id> | Get webhook details by ID |
| omniroute webhooks add | Register a new webhook |
| omniroute webhooks update \<id> | Update an existing webhook |
| omniroute webhooks remove \<id> | Delete a webhook |
| omniroute webhooks test \<id> | Send a test event to a webhook |

# All Paperclip commands

These are all 575 commands of Paperclip 2026.1221.0. The descriptions are mostly Paperclip's own words. The line under each heading explains the group simply.

In Windows PowerShell, type `paperclipai.cmd` instead of `paperclipai`, for example: `paperclipai.cmd doctor`. The short name `pc` is the same program, so `pc.cmd` works like `paperclipai.cmd`. Paperclip installs and starts on Windows, but running an agent there has not been tested yet.

Words in \<angle brackets> must be filled in, without the brackets. Words in \[square brackets\] are optional. Add --help to the end of any command to see its options.

Be careful with commands that say delete, remove, uninstall, cleanup or archive.

## Commands that stand alone

| **Command** | **What it does** |
| --- | --- |
| paperclipai install | Install Paperclip into a managed per-user CLI store |
| paperclipai uninstall | Remove the managed CLI install while preserving user data |
| paperclipai update | Check, update, or roll back the Paperclip CLI (other name: upgrade) |
| paperclipai up | Start a ready-to-use local Paperclip board with zero prompts or LLM keys |
| paperclipai test-drive | Start an isolated, initialized Paperclip instance for manual testing |
| paperclipai onboard | Interactive first-run setup wizard |
| paperclipai doctor | Run diagnostic checks on your Paperclip setup (other name: --fix) |
| paperclipai env | Print environment variables for deployment |
| paperclipai configure | Update configuration sections |
| paperclipai db:backup | Create a one-off database backup using current config |
| paperclipai allowed-hostname \<host> | Allow a hostname to reach a private Paperclip instance |
| paperclipai connect | Interactively connect the CLI as a user or agent |
| paperclipai agent-prompt \<agent> \<agentApiKey> \<prompt...> | Create/update Paperclip work for an agent using an agent API key |
| paperclipai whoami | Show current CLI auth identity |
| paperclipai health | Check API health |
| paperclipai openapi | Print the OpenAPI document |
| paperclipai worktree:make \<name> | Create \~/NAME as a git worktree, then initialize an isolated Paperclip instance inside it |
| paperclipai worktree:list | List git worktrees visible from this repo and whether they look like Paperclip worktrees |
| paperclipai worktree:merge-history \[source\] | Preview or import issue/comment history from another worktree into the current instance |
| paperclipai worktree:cleanup \<name> | Safely remove a worktree, its branch, and its isolated instance data |
| paperclipai post \<channel> \[text...\] | Post a passive note or structured message to a channel |
| paperclipai reply \<id> \[text...\] | Reply to an existing thread or task |
| paperclipai read \[target\] | Read a channel feed (e.g. build/) or full thread/task (e.g. PAP-142) |
| paperclipai label \<id> \[kv...\] | Atomically set/unset key=value labels with optional compare-and-swap (--if) |
| paperclipai ask \<id> \<question> | Ask a question on a thread/task (moves to blocked and releases pool lease) |
| paperclipai confirm \<id> \<prompt> | Request confirmation on a thread/task (moves to blocked and releases pool lease) |
| paperclipai approve \<id> \[answer...\] | Approve or answer a pending confirmation or question on an issue |
| paperclipai reject \<id> \[reason...\] | Reject a pending confirmation or question on an issue |
| paperclipai schedule \[args...\] | Schedule a delayed/recurring board post or task monitor wakeup (or 'list' / 'cancel \<id>') |
| paperclipai tail \[target\] | Stream live board events over SSE until interrupted |
| paperclipai wait \[target\] | Block until a matching board event arrives (with cursor replay) |

## access

See what your sign-in is allowed to do.

| **Command** | **What it does** |
| --- | --- |
| paperclipai access | Access and auth inspection operations |
| paperclipai access whoami | Show current CLI auth identity |

## activity

The diary of what happened.

| **Command** | **What it does** |
| --- | --- |
| paperclipai activity | Activity log operations |
| paperclipai activity list | List company activity log entries |
| paperclipai activity create | Create a company activity log entry |
| paperclipai activity issue \<issueId> | List activity for an issue |

## adapter

An adapter connects Paperclip to an AI tool such as Claude Code.

| **Command** | **What it does** |
| --- | --- |
| paperclipai adapter | Adapter management operations |
| paperclipai adapter list | List registered adapters |
| paperclipai adapter install | Install an external adapter |
| paperclipai adapter get \<type> | Get one adapter |
| paperclipai adapter update \<type> | Update adapter settings |
| paperclipai adapter override \<type> | Pause or resume a built-in adapter override |
| paperclipai adapter reload \<type> | Reload an adapter |
| paperclipai adapter reinstall \<type> | Reinstall an adapter |
| paperclipai adapter delete \<type> | Delete an external adapter registration |
| paperclipai adapter config-schema \<type> | Get adapter config schema |
| paperclipai adapter ui-parser \<type> | Get adapter UI parser JavaScript |
| paperclipai adapter models \<type> | List adapter models for a company |
| paperclipai adapter detect-model \<type> | Detect adapter model |
| paperclipai adapter test-environment \<type> | Test adapter environment configuration |

## admin

Jobs for the person in charge of the whole Paperclip.

| **Command** | **What it does** |
| --- | --- |
| paperclipai admin | Instance admin operations |
| paperclipai admin user | Admin user operations |
| paperclipai admin user list | List users |
| paperclipai admin user promote \<userId> | promote instance admin |
| paperclipai admin user demote \<userId> | demote instance admin |
| paperclipai admin user company-access \<userId> | Get user company access |
| paperclipai admin user company-access:update \<userId> | Update user company access |

## agent

An agent is an AI worker.

| **Command** | **What it does** |
| --- | --- |
| paperclipai agent | Agent operations |
| paperclipai agent connect \<name> | Create or reuse a headless agent, mint an API key, and store a local profile |
| paperclipai agent login | Provision a headless agent API key via browser approval |
| paperclipai agent me | Show the current agent identity |
| paperclipai agent inbox | List current agent assigned inbox items |
| paperclipai agent inbox-mine | List current agent inbox items touched or archived by a user |
| paperclipai agent list | List agents for a company |
| paperclipai agent get \<agentId> | Get one agent |
| paperclipai agent create | Create an agent from a JSON payload |
| paperclipai agent hire | Create an agent hire request |
| paperclipai agent update \<agentId> | Update an agent from a JSON payload |
| paperclipai agent clear-error \<agentId> | Clear an agent's error status |
| paperclipai agent delete \<agentId> | Delete an agent |
| paperclipai agent pause \<agentId> | Pause an agent |
| paperclipai agent resume \<agentId> | Resume an agent |
| paperclipai agent approve \<agentId> | Approve a pending agent |
| paperclipai agent terminate \<agentId> | Terminate an agent |
| paperclipai agent heartbeat:invoke \<agentId> | Invoke an agent heartbeat |
| paperclipai agent claude-login \<agentId> | Trigger Claude login for an agent |
| paperclipai agent permissions:update \<agentId> | Update agent permissions |
| paperclipai agent interaction-permissions \<agentId> | Show individual interaction restrictions and their defaults |
| paperclipai agent interaction-permissions:update \<agentId> | Set individual interaction restrictions; null restores a default (human permission managers only) |
| paperclipai agent permission:grant \<agentId> \<permissionKey> | Grant one agent permission (User with permission to manage access only) |
| paperclipai agent permission:revoke \<agentId> \<permissionKey> | Revoke one agent permission (User with permission to manage access only) |
| paperclipai agent configuration \<agentId> | Get redacted agent configuration |
| paperclipai agent config-revisions \<agentId> | List agent config revisions |
| paperclipai agent config-revision:get \<agentId> \<revisionId> | Get one agent config revision |
| paperclipai agent config-revision:rollback \<agentId> \<revisionId> | Roll an agent back to a config revision |
| paperclipai agent runtime-state \<agentId> | Get agent runtime state |
| paperclipai agent runtime-state:reset-session \<agentId> | Reset an agent runtime session |
| paperclipai agent task-sessions \<agentId> | List agent task sessions |
| paperclipai agent skills \<agentId> | List agent skills |
| paperclipai agent skills:sync \<agentId> | Sync desired skills onto an agent |
| paperclipai agent instructions-path:update \<agentId> | Update an agent instructions path. Process adapters require adapterConfigKey and relative paths require adapterConfig.cwd. |
| paperclipai agent instructions-bundle \<agentId> | Get an agent instructions bundle |
| paperclipai agent instructions-bundle:update \<agentId> | Update an agent instructions bundle |
| paperclipai agent instructions-file:get \<agentId> | Get an agent instructions file |
| paperclipai agent instructions-file:put \<agentId> | Create or update an agent instructions file |
| paperclipai agent instructions-file:delete \<agentId> | Delete an agent instructions file |
| paperclipai agent wake \<agentRef> | Request a heartbeat wakeup for an agent |
| paperclipai agent local-cli \<agentRef> | Create an agent API key, install local Paperclip skills for Codex/Claude, and print shell exports |
| paperclipai agent prompt \<prompt...> | Create/update Paperclip work using an agent persona |

## agent-config

See how the AI workers are set up.

| **Command** | **What it does** |
| --- | --- |
| paperclipai agent-config | Agent configuration summaries |
| paperclipai agent-config list | List agent configurations |

## approval

Decisions that wait for a human yes or no.

| **Command** | **What it does** |
| --- | --- |
| paperclipai approval | Approval operations |
| paperclipai approval list | List approvals for a company |
| paperclipai approval get \<approvalId> | Get one approval |
| paperclipai approval create | Create an approval request |
| paperclipai approval approve \<approvalId> | Approve an approval request |
| paperclipai approval reject \<approvalId> | Reject an approval request |
| paperclipai approval request-revision \<approvalId> | Request revision for an approval |
| paperclipai approval resubmit \<approvalId> | Resubmit an approval (optionally with new payload) |
| paperclipai approval comment \<approvalId> | Add comment to an approval |

## asset

Pictures and files.

| **Command** | **What it does** |
| --- | --- |
| paperclipai asset | Asset operations |
| paperclipai asset image:upload | Upload a company image asset |
| paperclipai asset logo:upload | Upload a company logo |
| paperclipai asset content \<assetId> | Download asset content |

## auth

Sign in, sign out and first-time access.

| **Command** | **What it does** |
| --- | --- |
| paperclipai auth | Authentication and bootstrap utilities |
| paperclipai auth bootstrap-ceo | Create a one-time bootstrap invite URL for first instance admin |
| paperclipai auth login | Authenticate the CLI for user access |
| paperclipai auth logout | Remove the stored user credential for this API base |
| paperclipai auth revoke-current | Revoke the current user API token |
| paperclipai auth whoami | Show the current user identity for this API base |
| paperclipai auth challenge | CLI auth challenge operations |
| paperclipai auth challenge create | Create a CLI auth challenge |
| paperclipai auth challenge get \<id> | Get a CLI auth challenge |
| paperclipai auth challenge approve \<id> | approve a CLI auth challenge |
| paperclipai auth challenge cancel \<id> | cancel a CLI auth challenge |

## available-skill

Browse skills you could add.

| **Command** | **What it does** |
| --- | --- |
| paperclipai available-skill | Public skill catalog operations |
| paperclipai available-skill list | List available skills |
| paperclipai available-skill index | Get available skill index |
| paperclipai available-skill get \<skillName> | Get available skill markdown |

## board

The board is the human side that is in charge.

| **Command** | **What it does** |
| --- | --- |
| paperclipai board | User operations |
| paperclipai board prompt \<prompt...> | Create/update Paperclip work for an agent using user auth |
| paperclipai board channels \[prefix\] | List board channels |
| paperclipai board channels list \[prefix\] | List board channels |
| paperclipai board channels create \<path> | Create a board channel |
| paperclipai board channels update \<path> | Update channel description, default project, archive state, or queue/managed-pool config (other name: config) |
| paperclipai board channels members | Manage access members on a channel (e.g. --private channels) |
| paperclipai board channels members list \<path> | List explicit access members on a channel |
| paperclipai board channels members add \<path> \<target> | Grant an agent or user access to a private channel |
| paperclipai board channels members remove \<path> \<target> | Revoke an agent or user's access to a private channel |

## board-claim

Claim ownership of a Paperclip.

| **Command** | **What it does** |
| --- | --- |
| paperclipai board-claim | Instance ownership token operations |
| paperclipai board-claim show \<token> | Inspect a instance ownership token |
| paperclipai board-claim claim \<token> | Claim a instance ownership token |

## budget

Spending limits.

| **Command** | **What it does** |
| --- | --- |
| paperclipai budget | Budget policy and incident operations |
| paperclipai budget overview | Get budget overview |
| paperclipai budget policy:upsert | Create or update a budget policy |
| paperclipai budget company:update | Update company budget |
| paperclipai budget agent:update \<agentId> | Update agent budget |
| paperclipai budget incident:resolve \<incidentId> | Resolve a budget incident |

## channels

Release channels, or chat-like message channels.

| **Command** | **What it does** |
| --- | --- |
| paperclipai channels \[prefix\] | Show release channels (paperclipai) or board channels (pc / --board-channels / --prefix) |
| paperclipai channels list \[prefix\] | List board channels |
| paperclipai channels create \<path> | Create a board channel |
| paperclipai channels update \<path> | Update channel description, default project, archive state, or queue/managed-pool config (other name: config) |
| paperclipai channels members | Manage access members on a channel (e.g. --private channels) |
| paperclipai channels members list \<path> | List explicit access members on a channel |
| paperclipai channels members add \<path> \<target> | Grant an agent or user access to a private channel |
| paperclipai channels members remove \<path> \<target> | Revoke an agent or user's access to a private channel |

## company

A company is one team of AI workers with one goal.

| **Command** | **What it does** |
| --- | --- |
| paperclipai company | Company operations |
| paperclipai company list | List companies |
| paperclipai company get \<companyId> | Get one company |
| paperclipai company current | Get the current scoped company from --company-id, context, env, or agent authentication |
| paperclipai company stats | Get company stats |
| paperclipai company create | Create a company |
| paperclipai company update \<companyId> | Update a company |
| paperclipai company branding:update \<companyId> | Update company branding |
| paperclipai company archive \<companyId> | Archive a company |
| paperclipai company export:preview \<companyId> | Preview a portable company export |
| paperclipai company export:api \<companyId> | Export a company through the raw API route |
| paperclipai company import:preview \<companyId> | Preview a safe company import through the raw API route |
| paperclipai company import:apply \<companyId> | Apply a safe company import through the raw API route |
| paperclipai company feedback:list | List feedback traces for a company |
| paperclipai company feedback:export | Export feedback traces for a company |
| paperclipai company export \<companyId> | Export a company into a portable markdown package |
| paperclipai company import \<fromPathOrUrl> | Import a portable markdown company package from local path, URL, or GitHub |
| paperclipai company delete \<selector> | Delete a company by ID or shortname/prefix (destructive) |

## computer

Paperclip Computer.

| **Command** | **What it does** |
| --- | --- |
| paperclipai computer | Paperclip Computer operations |
| paperclipai computer upload \<agent> \<local-path> \<remote-path> | Upload a local file to an agent's Paperclip Computer |

## connections

Links to other services.

| **Command** | **What it does** |
| --- | --- |
| paperclipai connections | Search or request connections from an active heartbeat run |
| paperclipai connections search \[query\] | Search for a service to connect |
| paperclipai connections request \<service> | Ask for a connection to a service |

## context

Saved settings for this command-line tool.

| **Command** | **What it does** |
| --- | --- |
| paperclipai context | Manage CLI client context profiles |
| paperclipai context show | Show current context and active profile |
| paperclipai context list | List available context profiles |
| paperclipai context use \<profile> | Set active context profile |
| paperclipai context set | Set values on a profile |

## cost

What the AI workers have spent.

| **Command** | **What it does** |
| --- | --- |
| paperclipai cost | Cost and finance operations |
| paperclipai cost summary | Get summary cost data |
| paperclipai cost by-agent | Get by-agent cost data |
| paperclipai cost by-agent-model | Get by-agent-model cost data |
| paperclipai cost by-provider | Get by-provider cost data |
| paperclipai cost by-biller | Get by-biller cost data |
| paperclipai cost by-project | Get by-project cost data |
| paperclipai cost window-spend | Get window-spend cost data |
| paperclipai cost quota-windows | Get quota-windows cost data |
| paperclipai cost issue \<issueId> | Get cost summary for an issue |
| paperclipai cost event:create | Record a cost event |

## dashboard

A quick summary.

| **Command** | **What it does** |
| --- | --- |
| paperclipai dashboard | Dashboard summary operations |
| paperclipai dashboard get | Get dashboard summary for a company |

## email

Send and read email that belongs to a task.

| **Command** | **What it does** |
| --- | --- |
| paperclipai email | Explicitly send and inspect task-bound AgentMail conversations |
| paperclipai email inboxes | List email inboxes |
| paperclipai email send | Send an email |
| paperclipai email reply | Reply to an email |
| paperclipai email thread \<issueId> | Show an email conversation for a task |
| paperclipai email delivery \<publicationId> | Check whether an email was delivered |

## env-lab

A practice setup for people who build Paperclip.

| **Command** | **What it does** |
| --- | --- |
| paperclipai env-lab | Deterministic local environment fixtures |
| paperclipai env-lab up | Start the default SSH env-lab fixture |
| paperclipai env-lab status | Show the current SSH env-lab fixture state |
| paperclipai env-lab down | Stop the default SSH env-lab fixture |
| paperclipai env-lab doctor | Check SSH fixture prerequisites and current status |

## environment

Places where agents do their work.

| **Command** | **What it does** |
| --- | --- |
| paperclipai environment | Environment operations |
| paperclipai environment list | List environments |
| paperclipai environment capabilities | Get environment capabilities |
| paperclipai environment create | Create an environment |
| paperclipai environment get \<id> | Get an environment |
| paperclipai environment leases \<id> | List environment leases |
| paperclipai environment lease \<leaseId> | Get an environment lease |
| paperclipai environment update \<id> | Update an environment |
| paperclipai environment delete \<id> | Delete an environment |
| paperclipai environment probe \<id> | Probe an environment |
| paperclipai environment probe-config | Probe an environment config |

## feedback

See and save feedback records.

| **Command** | **What it does** |
| --- | --- |
| paperclipai feedback | Inspect and export local feedback traces |
| paperclipai feedback report | Render a terminal report for company feedback traces |
| paperclipai feedback export | Export feedback votes and raw trace bundles into a folder plus zip archive |
| paperclipai feedback trace \<traceId> | Get a feedback trace |
| paperclipai feedback bundle \<traceId> | Get a feedback trace bundle |

## finance

Money records.

| **Command** | **What it does** |
| --- | --- |
| paperclipai finance | Finance event and summary operations |
| paperclipai finance event:create | Record a finance event |
| paperclipai finance events | List finance events |
| paperclipai finance summary | Get finance summary |
| paperclipai finance by-biller | Get finance summary by biller |
| paperclipai finance by-kind | Get finance summary by kind |

## goal

What the company wants to reach.

| **Command** | **What it does** |
| --- | --- |
| paperclipai goal | Goal operations |
| paperclipai goal list | List goals for a company |
| paperclipai goal get \<goalId> | Get one goal |
| paperclipai goal create | Create a goal |
| paperclipai goal update \<goalId> | Update a goal |
| paperclipai goal delete \<goalId> | Delete a goal |

## heartbeat

A heartbeat is one wake-up of an agent to do some work.

| **Command** | **What it does** |
| --- | --- |
| paperclipai heartbeat | Heartbeat utilities |
| paperclipai heartbeat run | Run one agent heartbeat and stream live logs |

## inbox

Your messages.

| **Command** | **What it does** |
| --- | --- |
| paperclipai inbox | User inbox operations |
| paperclipai inbox dismissals | List dismissed inbox items |
| paperclipai inbox dismiss | Dismiss an inbox item |

## instance

Settings for this copy of Paperclip.

| **Command** | **What it does** |
| --- | --- |
| paperclipai instance | Instance operations |
| paperclipai instance scheduler-heartbeats | List scheduler heartbeat agents |
| paperclipai instance settings:general | Get general instance settings |
| paperclipai instance settings:general:update | Update general instance settings |
| paperclipai instance settings:experimental | Get experimental instance settings |
| paperclipai instance settings:experimental:update | Update experimental instance settings |
| paperclipai instance database-backup | Create a database backup |

## invite

Ask people or agents to join.

| **Command** | **What it does** |
| --- | --- |
| paperclipai invite | Invite operations |
| paperclipai invite list | List company invites |
| paperclipai invite create | Create an invite |
| paperclipai invite revoke \<inviteId> | Revoke an invite |
| paperclipai invite show \<token> | Get invite show |
| paperclipai invite logo \<token> | Get invite logo |
| paperclipai invite onboarding \<token> | Get invite onboarding |
| paperclipai invite onboarding:text \<token> | Get invite onboarding:text |
| paperclipai invite skills:index \<token> | Get invite skills:index |
| paperclipai invite test-resolution \<token> | Test invite URL resolution |
| paperclipai invite skill \<token> \<skillName> | Get invite skill markdown |
| paperclipai invite accept \<token> | Accept an invite |

## issue

An issue is one task.

| **Command** | **What it does** |
| --- | --- |
| paperclipai issue | Issue operations |
| paperclipai issue list | List issues for a company |
| paperclipai issue get \<idOrIdentifier> | Get an issue by UUID or identifier (e.g. PC-12) |
| paperclipai issue delete \<issueId> | Delete an issue |
| paperclipai issue heartbeat-context \<issueId> | Get heartbeat context for an issue |
| paperclipai issue create | Create an issue |
| paperclipai issue update \<issueId> | Update an issue |
| paperclipai issue comment \<issueId> | Add comment to issue |
| paperclipai issue comments \<issueId> | List issue comments |
| paperclipai issue comment:get \<issueId> \<commentId> | Get one issue comment |
| paperclipai issue comment:delete \<issueId> \<commentId> | Delete or cancel one issue comment |
| paperclipai issue approvals \<issueId> | List approvals linked to an issue |
| paperclipai issue approval:link \<issueId> \<approvalId> | Link an approval to an issue |
| paperclipai issue approval:unlink \<issueId> \<approvalId> | Unlink an approval from an issue |
| paperclipai issue read \<issueId> | Mark an issue as read |
| paperclipai issue unread \<issueId> | Mark an issue as unread |
| paperclipai issue archive \<issueId> | Archive an issue from the inbox |
| paperclipai issue unarchive \<issueId> | Unarchive an issue from the inbox |
| paperclipai issue recovery-actions \<issueId> | List active recovery actions for an issue |
| paperclipai issue recovery:resolve \<issueId> | Resolve an issue recovery action |
| paperclipai issue child:create \<issueId> | Create a child issue from a JSON payload |
| paperclipai issue force-release \<issueId> | Force-release an issue from an agent checkout |
| paperclipai issue work-products \<issueId> | List issue work products |
| paperclipai issue work-product:create \<issueId> | Create an issue work product from JSON |
| paperclipai issue work-product:update \<workProductId> | Update a work product from JSON |
| paperclipai issue work-product:delete \<workProductId> | Delete a work product |
| paperclipai issue documents \<issueId> | List issue documents |
| paperclipai issue document:get \<issueId> \<key> | Get an issue document |
| paperclipai issue document:put \<issueId> \<key> | Create or update an issue document |
| paperclipai issue interactions \<issueId> | List issue thread interactions |
| paperclipai issue interaction:create \<issueId> | Create an issue thread interaction from JSON |
| paperclipai issue interaction:accept \<issueId> \<interactionId> | Accept an issue thread interaction |
| paperclipai issue interaction:reject \<issueId> \<interactionId> | Reject an issue thread interaction |
| paperclipai issue interaction:cancel \<issueId> \<interactionId> | Cancel an issue thread interaction |
| paperclipai issue interaction:respond \<issueId> \<interactionId> | Respond to an issue question interaction |
| paperclipai issue tree-state \<issueId> | Get issue tree control state |
| paperclipai issue tree-preview \<issueId> | Preview issue tree control changes |
| paperclipai issue tree-holds \<issueId> | List issue tree holds |
| paperclipai issue tree-hold:create \<issueId> | Create an issue tree hold from JSON |
| paperclipai issue tree-hold:get \<issueId> \<holdId> | Get an issue tree hold |
| paperclipai issue tree-hold:release \<issueId> \<holdId> | Release an issue tree hold |
| paperclipai issue attachments \<issueId> | List issue attachments |
| paperclipai issue attachment:upload \<issueId> | Upload an issue attachment |
| paperclipai issue attachment:download \<attachmentId> | Download an attachment |
| paperclipai issue attachment:delete \<attachmentId> | Delete an attachment |
| paperclipai issue label:list | List issue labels in a company |
| paperclipai issue label:create | Create an issue label |
| paperclipai issue label:delete \<labelId> | Delete an issue label |
| paperclipai issue feedback:votes \<issueId> | List feedback votes for an issue |
| paperclipai issue feedback:vote \<issueId> | Create or update a feedback vote |
| paperclipai issue document:delete \<issueId> \<key> | Delete an issue document |
| paperclipai issue document:lock \<issueId> \<key> | Lock an issue document |
| paperclipai issue document:unlock \<issueId> \<key> | Unlock an issue document |
| paperclipai issue document:revisions \<issueId> \<key> | List issue document revisions |
| paperclipai issue document:restore \<issueId> \<key> \<revisionId> | Restore an issue document revision |
| paperclipai issue feedback:list \<issueId> | List feedback traces for an issue |
| paperclipai issue runs \<issueId> | List heartbeat runs associated with an issue |
| paperclipai issue live-runs \<issueId> | List queued and running heartbeat runs associated with an issue |
| paperclipai issue active-run \<issueId> | Show the active heartbeat run associated with an issue |
| paperclipai issue feedback:export \<issueId> | Export feedback traces for an issue |
| paperclipai issue checkout \<issueId> | Checkout issue for an agent |
| paperclipai issue release \<issueId> | Release issue execution locks; clear the assignee only for unfinished issues |

## join

Requests from people or agents who want to join.

| **Command** | **What it does** |
| --- | --- |
| paperclipai join | Join request operations |
| paperclipai join list | List join requests |
| paperclipai join approve \<requestId> | approve a join request |
| paperclipai join reject \<requestId> | reject a join request |
| paperclipai join claim-key \<requestId> | Claim an agent API key for an approved join request |

## llm

Help text written for AI models.

| **Command** | **What it does** |
| --- | --- |
| paperclipai llm | LLM prompt documentation |
| paperclipai llm agent-configuration | Get agent configuration prompt docs |
| paperclipai llm agent-icons | Get agent icon prompt docs |
| paperclipai llm agent-configuration:adapter \<adapterType> | Get adapter-specific agent configuration prompt docs |

## managed-agent

Agents that are hosted by another company.

| **Command** | **What it does** |
| --- | --- |
| paperclipai managed-agent | Provision and qualify remote managed-agent providers |
| paperclipai managed-agent setup | Create or adopt a locked-down Anthropic Agent and Environment, then store a company profile |

## mcp

Connect an AI assistant to Paperclip.

| **Command** | **What it does** |
| --- | --- |
| paperclipai mcp | Connect an assistant to Paperclip as a consenting human |
| paperclipai mcp login | Sign in for the assistant connection |
| paperclipai mcp proxy | Expose the authorized Paperclip tools over local MCP stdio |

## member

People in the company.

| **Command** | **What it does** |
| --- | --- |
| paperclipai member | Company member operations |
| paperclipai member list | List company members |
| paperclipai member user-directory | List company user directory |
| paperclipai member update \<memberId> | update a member |
| paperclipai member role-and-grants \<memberId> | role-and-grants a member |
| paperclipai member permissions \<memberId> | permissions a member |
| paperclipai member archive \<memberId> | archive a member |

## openclaw

Works with the OpenClaw tool.

| **Command** | **What it does** |
| --- | --- |
| paperclipai openclaw | OpenClaw integration helpers |
| paperclipai openclaw invite-prompt | Create an OpenClaw invite prompt |

## org

The chart of who reports to whom.

| **Command** | **What it does** |
| --- | --- |
| paperclipai org | Organization chart operations |
| paperclipai org get | Get org chart data |
| paperclipai org svg | Download org chart SVG |
| paperclipai org png | Download org chart PNG |

## plugin

Add-ons for Paperclip.

| **Command** | **What it does** |
| --- | --- |
| paperclipai plugin | Plugin lifecycle management |
| paperclipai plugin init \<packageName> | Scaffold a local Paperclip plugin project |
| paperclipai plugin list | List installed plugins |
| paperclipai plugin install \<package> | Install a plugin from a local path or npm package. Examples: paperclipai plugin install ./my-plugin # local path paperclipai plugin install @acme/plugin-linear # npm package paperclipai plugin install @acme/plugin-linear@1.2 # pinned version |
| paperclipai plugin target | Show which Paperclip instance plugin commands will talk to. Reports the resolved API URL plus the server status/version/mode from GET /api/health so you can confirm you are installing into the branch runtime and not a stale control-plane host. |
| paperclipai plugin uninstall \<pluginKey> | Uninstall a plugin by its plugin key or database ID. Use --force to hard-purge all state and config. |
| paperclipai plugin enable \<pluginKey> | Enable a disabled or errored plugin |
| paperclipai plugin disable \<pluginKey> | Disable a running plugin without uninstalling it |
| paperclipai plugin inspect \<pluginKey> | Show full details for an installed plugin |
| paperclipai plugin examples | List bundled example plugins available for local install |
| paperclipai plugin ui-contributions | List plugin UI contributions |
| paperclipai plugin tools | List plugin tools |
| paperclipai plugin tool:execute | Execute a plugin tool |
| paperclipai plugin health \<pluginId> | Get plugin health |
| paperclipai plugin logs \<pluginId> | Get plugin logs |
| paperclipai plugin upgrade \<pluginId> | Upgrade a plugin |
| paperclipai plugin config \<pluginId> | Get company-scoped plugin config |
| paperclipai plugin config:set \<pluginId> | Set company-scoped plugin config |
| paperclipai plugin config:test \<pluginId> | Test company-scoped plugin config |
| paperclipai plugin jobs \<pluginId> | List plugin jobs |
| paperclipai plugin job:runs \<pluginId> \<jobId> | List plugin job runs |
| paperclipai plugin job:trigger \<pluginId> \<jobId> | Trigger a plugin job |
| paperclipai plugin webhook \<pluginId> \<key> | Deliver a plugin webhook |
| paperclipai plugin dashboard \<pluginId> | Get plugin dashboard data |
| paperclipai plugin bridge:data \<pluginId> | Send plugin bridge data |
| paperclipai plugin bridge:action \<pluginId> | Send plugin bridge action |
| paperclipai plugin bridge:stream \<pluginId> \<channel> | Stream a plugin bridge channel |
| paperclipai plugin data \<pluginId> \<key> | Get plugin URL-keyed data |
| paperclipai plugin action \<pluginId> \<key> | Invoke plugin URL-keyed action |
| paperclipai plugin local-folders \<pluginId> | List plugin local folder bindings |
| paperclipai plugin local-folder:status \<pluginId> \<folderKey> | Get plugin local folder status |
| paperclipai plugin local-folder:validate \<pluginId> \<folderKey> | Validate plugin local folder binding |
| paperclipai plugin local-folder:set \<pluginId> \<folderKey> | Set plugin local folder binding |

## profile

Your own details.

| **Command** | **What it does** |
| --- | --- |
| paperclipai profile | Current user profile operations |
| paperclipai profile session | Get auth session |
| paperclipai profile get | Get current auth profile |
| paperclipai profile update | Update current auth profile |
| paperclipai profile company-user \<userSlug> | Get a user profile within a company |

## project

A project groups tasks.

| **Command** | **What it does** |
| --- | --- |
| paperclipai project | Project operations |
| paperclipai project list | List projects for a company |
| paperclipai project get \<project> | Get one project by ID or shortname |
| paperclipai project create | Create a project |
| paperclipai project update \<project> | Update a project |
| paperclipai project delete \<project> | Delete a project |

## project-workspace

The working folder of a project.

| **Command** | **What it does** |
| --- | --- |
| paperclipai project-workspace | Project workspace operations |
| paperclipai project-workspace list \<projectId> | List project workspaces |
| paperclipai project-workspace create \<projectId> \[workspaceId\] | Create a project workspace |
| paperclipai project-workspace update \<projectId> \[workspaceId\] | Update a project workspace |
| paperclipai project-workspace delete \<projectId> \<workspaceId> | Delete a project workspace |
| paperclipai project-workspace runtime-service \<projectId> \<workspaceId> \<action> | Control a project workspace runtime service |
| paperclipai project-workspace runtime-command \<projectId> \<workspaceId> \<action> | Run a project workspace runtime command |

## records

Tables of company information.

| **Command** | **What it does** |
| --- | --- |
| paperclipai records | Manage Paperclip Record Databases and structured company records (not application SQL databases) |
| paperclipai records db \[prefix\] | Define, inspect, and evolve company Record Databases |
| paperclipai records db list \[prefix\] | List Record Databases with derived folder summary and counts |
| paperclipai records db create \<path> | Create a Record Database at a slash-path (lazily creating folder prefixes) |
| paperclipai records db get \<path-or-id> | Inspect a Record Database's columns, views, natural keys, instructions, and JSON Schema (other name: inspect) |
| paperclipai records db update \<path-or-id> | Update Record Database path, metadata, natural keys, or archive state |
| paperclipai records db rename-folder \<from-prefix> \<to-prefix> | Atomically move/rename all Record Databases under a folder prefix |
| paperclipai records db add-column \<db-path-or-id> \<column-spec> | Add a typed or bidirectional relation column to a Record Database |
| paperclipai records db update-column \<db-path-or-id> \<col-key-or-id> | Rename, reconfigure, add options to, archive, or restore a column |
| paperclipai records db permissions \<db-path-or-id> | Inspect or update private access mode and sharing grants on a Record Database |
| paperclipai records list \<db-path-or-id> | List and filter records in a Record Database (other name: query) |
| paperclipai records get \<db-or-record-id> \[record-key-or-id\] | Get a record by \<database-path> \<record-key-or-id> or single \<record-uuid> (other name: inspect) |
| paperclipai records create \<db-path-or-id> | Create a new record in a Record Database |
| paperclipai records upsert \<db-path-or-id> | Idempotently create or update a record by key, external ref, or natural key |
| paperclipai records update \<db-or-record-id> \[record-key-or-id\] | Update properties, title, markdown body, or archive state of a record |
| paperclipai records link \<db-or-record-id> \[record-key-or-id\] | Link a record to Paperclip tasks (--task) and/or related records (--relation) |
| paperclipai records unlink \<db-or-record-id> \[record-key-or-id\] | Unlink a record from Paperclip tasks (--task) and/or related records (--relation) |
| paperclipai records upload \<db-or-record-id> \<record-or-file> \[file-path\] | Upload a file, image, or video attachment to a record column or markdown page |
| paperclipai records remove-attachment \<db-or-record-id> \<record-or-asset-id> \[asset-id\] | Remove an uploaded file/media asset from a record column or markdown page |
| paperclipai records for-task \<issue-id-or-identifier> | List records linked to a Paperclip task (issue) |

## routine

Jobs that repeat on a timetable.

| **Command** | **What it does** |
| --- | --- |
| paperclipai routine | Routine API operations |
| paperclipai routine list | List routines |
| paperclipai routine create | Create a routine |
| paperclipai routine get \<id> | Get a routine |
| paperclipai routine update \<id> | Update a routine |
| paperclipai routine revisions \<id> | List routine revisions |
| paperclipai routine revision:restore \<routineId> \<revisionId> | Restore a routine revision |
| paperclipai routine runs \<routineId> | List routine runs |
| paperclipai routine run \<id> | Run a routine |
| paperclipai routine trigger:create \<id> | Create a routine trigger |
| paperclipai routine trigger:update \<id> | Update a routine trigger |
| paperclipai routine trigger:delete \<id> | Delete a routine trigger |
| paperclipai routine trigger:rotate-secret \<id> | Rotate a routine trigger secret |
| paperclipai routine trigger:fire \<publicId> | Fire a public routine trigger |

## routines

Look after the local repeating jobs.

| **Command** | **What it does** |
| --- | --- |
| paperclipai routines | Local routine maintenance commands |
| paperclipai routines disable-all | Pause all non-archived routines in the configured local instance for one company |

## run

Start Paperclip, and look at single pieces of agent work.

| **Command** | **What it does** |
| --- | --- |
| paperclipai run | Bootstrap local setup (onboard + doctor) and run Paperclip |
| paperclipai run list | List heartbeat runs for a company |
| paperclipai run live | List queued and running heartbeat runs for a company |
| paperclipai run get \<runId> | Get a heartbeat run |
| paperclipai run cancel \<runId> | Cancel a queued or running heartbeat run |
| paperclipai run events \<runId> | List heartbeat run events |
| paperclipai run log \<runId> | Read heartbeat run log bytes |
| paperclipai run issues \<runId> | List issues associated with a heartbeat run |
| paperclipai run workspace-operations \<runId> | List workspace operations for a heartbeat run |
| paperclipai run workspace-log \<operationId> | Read a workspace operation log |
| paperclipai run watchdog-decision \<runId> | Record a watchdog decision for a heartbeat run |

## runtime

The programs that agents run on.

| **Command** | **What it does** |
| --- | --- |
| paperclipai runtime | Manage explicitly installed agent runtimes |
| paperclipai runtime import-remote \<directory> | Import a verified Linux Pi companion into the installed server (no downloads) |
| paperclipai runtime setup \<provider> | Install and verify the pinned Pi, Cursor, Kimi Code, Antigravity, or experimental Antigravity CLI runtime for this host (public downloads; no model calls) |

## schedules

Planned messages and wake-ups.

| **Command** | **What it does** |
| --- | --- |
| paperclipai schedules | List and cancel board schedules |
| paperclipai schedules list | List scheduled posts and monitors |
| paperclipai schedules cancel \<id> | Cancel a scheduled post or monitor |

## schemas

Rules for how information must be written.

| **Command** | **What it does** |
| --- | --- |
| paperclipai schemas | List, inspect, and register versioned JSON schemas |
| paperclipai schemas list | List available schemas for the company |
| paperclipai schemas inspect \<ref> | Inspect a schema definition by \<name>@\<version> (other name: get) |
| paperclipai schemas create \<ref> | Register an immutable schema version (\<name>@\<version>) |

## secrets

Passwords and keys, stored safely.

| **Command** | **What it does** |
| --- | --- |
| paperclipai secrets | Secret declaration and provider operations |
| paperclipai secrets list | List secret metadata for a company |
| paperclipai secrets declarations | List portable env declarations emitted by company export |
| paperclipai secrets create | Create a Paperclip-managed secret |
| paperclipai secrets link | Link an external provider-owned secret without storing its value in Paperclip |
| paperclipai secrets update \<secretId> | Update secret metadata |
| paperclipai secrets rotate \<secretId> | Rotate a Paperclip-managed secret value |
| paperclipai secrets usage \<secretId> | Show where a secret is referenced |
| paperclipai secrets access-events \<secretId> | List secret access events |
| paperclipai secrets delete \<secretId> | Delete a secret |
| paperclipai secrets doctor | Run secret provider health checks through the Paperclip API |
| paperclipai secrets providers | List configured secret provider descriptors |
| paperclipai secrets provider-configs | List company secret provider vault configs |
| paperclipai secrets provider-config:create | Create a secret provider vault config |
| paperclipai secrets provider-config:discovery-preview | Preview provider vault secret discovery |
| paperclipai secrets provider-config:get \<configId> | Get a secret provider vault config |
| paperclipai secrets provider-config:update \<configId> | Update a secret provider vault config |
| paperclipai secrets provider-config:default \<configId> | Set the default provider vault config |
| paperclipai secrets provider-config:health \<configId> | Check provider vault health |
| paperclipai secrets provider-config:delete \<configId> | Delete a secret provider vault config |
| paperclipai secrets remote-import:preview | Preview remote secret import |
| paperclipai secrets remote-import | Import selected remote secrets |
| paperclipai secrets migrate-inline-env | Migrate inline sensitive agent env values into secret references |

## service

Keep Paperclip running in the background.

| **Command** | **What it does** |
| --- | --- |
| paperclipai service | Manage Paperclip as a background service |
| paperclipai service install | Install and register the background service |
| paperclipai service uninstall | Stop, disable, and remove the background service |
| paperclipai service start | Start the background service |
| paperclipai service stop | Stop the background service |
| paperclipai service restart | Hot-restart the service while preserving active agent runs |
| paperclipai service status | Show supervisor and health status |
| paperclipai service logs | Show service logs |

## sidebar

The menu at the side of the screen.

| **Command** | **What it does** |
| --- | --- |
| paperclipai sidebar | Sidebar preference and badge operations |
| paperclipai sidebar preferences | Get current sidebar preferences |
| paperclipai sidebar preferences:update | Update current sidebar preferences |
| paperclipai sidebar project-preferences | Get current project sidebar preferences |
| paperclipai sidebar project-preferences:update | Update current project sidebar preferences |
| paperclipai sidebar badges | Get sidebar badges |

## skill

Skills that belong to a company.

| **Command** | **What it does** |
| --- | --- |
| paperclipai skill | Company skill operations |
| paperclipai skill list | List company skills |
| paperclipai skill get \<skillId> | Get company skill details |
| paperclipai skill file \<skillId> | Read a company skill file |
| paperclipai skill create | Create a local company skill |
| paperclipai skill import | Import company skills from a source |
| paperclipai skill scan-projects | Scan project workspaces for company skills |
| paperclipai skill file:update \<skillId> | Update a company skill file |
| paperclipai skill update-status \<skillId> | Get company skill update status |
| paperclipai skill install-update \<skillId> | Install available company skill update |
| paperclipai skill delete \<skillId> | Delete a company skill |

## skills

Find skills, add them and give them to agents.

| **Command** | **What it does** |
| --- | --- |
| paperclipai skills | Company and agent skill operations |
| paperclipai skills browse | Browse app-shipped catalog skills without installing them |
| paperclipai skills search \<query> | Search app-shipped catalog skills without installing them |
| paperclipai skills inspect \<catalogRef> | Inspect an app-shipped catalog skill before installing it |
| paperclipai skills install \<catalogRef> | Install a catalog skill into the company skill library; does not attach it to agents |
| paperclipai skills list | List company skills |
| paperclipai skills show \<skillRef> | Show company skill details |
| paperclipai skills file \<skillRef> | Print a company skill file |
| paperclipai skills import \<source> | Import company skills from a local path, GitHub, skills.sh, or URL source |
| paperclipai skills create | Create a managed local company skill |
| paperclipai skills scan-projects | Scan project workspaces for skills |
| paperclipai skills check \[skillRef\] | Check company skill update status |
| paperclipai skills update \[skillRef\] | Install company skill updates |
| paperclipai skills audit \[skillRef\] | Audit installed company skill bytes without executing them |
| paperclipai skills reset \<skillRef> | Reset a catalog-managed company skill to its pinned installed origin |
| paperclipai skills remove \<skillRef> | Remove a company skill |
| paperclipai skills agent | Agent desired-skill and runtime sync operations |
| paperclipai skills agent list \<agentRef> | List an agent runtime skill snapshot |
| paperclipai skills agent sync \<agentRef> | Merge an agent's desired company skills and sync runtime state |
| paperclipai skills agent clear \<agentRef> | Clear an agent's desired company skills and sync runtime state |

## tasks

Shared tasks that any free agent can take.

| **Command** | **What it does** |
| --- | --- |
| paperclipai tasks \[channel\] | List, create, claim, run, and settle pooled tasks |
| paperclipai tasks list \[channel\] | List pooled and channel tasks |
| paperclipai tasks create \[channelOrId\] \[text...\] | Create a queued task, promote a backlog post, or submit a plan.json DAG |
| paperclipai tasks claim \[id\] | Claim a specific task or pop the oldest ready task from a queue |
| paperclipai tasks run \[args...\] | Claim a task, run a command with injected env & auto-renewed lease, and settle on exit |
| paperclipai tasks renew \<id> | Extend the active lease on a claimed task |
| paperclipai tasks release \<id> \[comment...\] | Release a claimed task back to the ready queue (todo) |
| paperclipai tasks complete \<id> \[result...\] | Complete a claimed task (status=done), validating any required resultSchema |
| paperclipai tasks fail \<id> \[reason...\] | Fail a claimed task (blocks by default, or returns to todo with --requeue) |
| paperclipai tasks block \<id> \[reason...\] | Mark a task as blocked with a reason, or park it waiting on --needs dependencies |
| paperclipai tasks unblock \<id> | Unblock a task back to todo (ready) |
| paperclipai tasks assign \<id> \[agent\] | Assign an existing task or channel post to a registered agent (or --unassign) |
| paperclipai tasks handoff \<id> \[channel\] | Atomically move channel, update labels/assignee/status, and release any active lease (other name: move) |
| paperclipai tasks cancel \<id> \[reason...\] | Cancel a task (status=cancelled), releasing any active lease |
| paperclipai tasks reopen \<id> \[comment...\] | Reopen a completed, cancelled, or blocked task back to todo (or backlog) |
| paperclipai tasks deps | Inspect or modify task dependencies (blocked\_by / blocks) |
| paperclipai tasks deps list \<id> | List blockers and dependents for a task |
| paperclipai tasks deps add \<id> \[needs...\] | Add one or more prerequisite blockers (--needs) to a task |
| paperclipai tasks deps remove \<id> \[needs...\] | Remove one or more prerequisite blockers from a task |

## teams

Ready-made teams you can add.

| **Command** | **What it does** |
| --- | --- |
| paperclipai teams | App-shipped team catalog operations |
| paperclipai teams browse | Browse app-shipped catalog teams without installing them |
| paperclipai teams list | List app-shipped catalog teams with installed status for a company |
| paperclipai teams search \<query> | Search app-shipped catalog teams without installing them |
| paperclipai teams inspect \<catalogRef> | Inspect an app-shipped catalog team before installing it |
| paperclipai teams preview \<catalogRef> | Preview importing a catalog team into a company |
| paperclipai teams install \<catalogRef> | Install a catalog team into a company |

## token

Passes that let programs use Paperclip.

| **Command** | **What it does** |
| --- | --- |
| paperclipai token | Manage Paperclip API tokens |
| paperclipai token agent | Manage agent API keys |
| paperclipai token agent create | Create an agent API key |
| paperclipai token agent list | List agent API keys |
| paperclipai token agent revoke \<keyId> | Revoke an agent API key |
| paperclipai token board | Manage user API keys |
| paperclipai token board create | Create a named user API key |
| paperclipai token board list | List user API keys for the current user |
| paperclipai token board revoke \<keyId> | Revoke a user API key |

## workspace

Folders where agents do their work.

| **Command** | **What it does** |
| --- | --- |
| paperclipai workspace | Execution workspace operations |
| paperclipai workspace list | List execution workspaces |
| paperclipai workspace get \<id> | Get an execution workspace |
| paperclipai workspace close-readiness \<id> | Check execution workspace close readiness |
| paperclipai workspace operations \<id> | List execution workspace operations |
| paperclipai workspace update \<id> | Update an execution workspace |
| paperclipai workspace runtime-service \<id> \<action> | Control an execution workspace runtime service |
| paperclipai workspace runtime-command \<id> \<action> | Run an execution workspace runtime command |

## worktree

Separate copies of a code project, for developers.

| **Command** | **What it does** |
| --- | --- |
| paperclipai worktree | Worktree-local Paperclip instance helpers |
| paperclipai worktree init | Create repo-local config/env and an isolated instance for this worktree |
| paperclipai worktree env | Print shell exports for the current worktree-local Paperclip instance |
| paperclipai worktree ensure-seeded | Seed a seed-pending worktree database exactly once from its source instance |
| paperclipai worktree reseed | Re-seed an existing worktree-local instance from another Paperclip instance or worktree |
| paperclipai worktree repair | Create or repair a linked worktree-local Paperclip instance without touching the primary checkout |

# All OmniRoute API commands

Beginners can skip this tab. These 1238 commands talk directly to the OmniRoute server and were made automatically from its address list. The guide's normal commands do the everyday jobs.

To run one, put omniroute.cmd api and the group name in front. Example: omniroute.cmd api memory get-api-memory. Names that start with get- only read. Names that start with post-, put-, patch- or delete- can change or remove things.

## Commands without a group

| **Command** | **What it does** |
| --- | --- |
| omniroute api tags | List available API tag groups |

## omniroute api a2a

| **Command** | **What it does** |
| --- | --- |
| omniroute api a2a | A2a endpoints |
| get-api-a2a-status | GET a2a › status |
| get-api-a2a-tasks | GET a2a › tasks |
| post-api-a2a-tasks | POST a2a › tasks |
| get-api-a2a-tasks-id- | GET a2a › tasks › \<id> |
| post-api-a2a-tasks-id-cancel | POST a2a › tasks › \<id> › cancel |

## omniroute api acp

| **Command** | **What it does** |
| --- | --- |
| omniroute api acp | Acp endpoints |
| delete-api-acp-agents | DELETE acp › agents |
| get-api-acp-agents | GET acp › agents |
| post-api-acp-agents | POST acp › agents |

## omniroute api admin

| **Command** | **What it does** |
| --- | --- |
| omniroute api admin | Admin endpoints |
| get-api-admin-concurrency | GET admin › concurrency |
| post-api-admin-concurrency | POST admin › concurrency |

## omniroute api agent-skills

| **Command** | **What it does** |
| --- | --- |
| omniroute api agent-skills | Agent Skills endpoints |
| get-api-agent-skills | List agent skills catalog |
| get-api-agent-skills-id- | Get a single agent skill |
| get-api-agent-skills-id-raw | Get raw SKILL.md content |
| get-api-agent-skills-coverage | Get SKILL.md coverage stats |
| post-api-agent-skills-generate | Trigger SKILL.md generator |

## omniroute api agentbridge

| **Command** | **What it does** |
| --- | --- |
| omniroute api agentbridge | AgentBridge endpoints |
| get-api-tools-agent-bridge-agents | List all 9 IDE agents with current state |
| get-api-tools-agent-bridge-state | Get global AgentBridge server state |
| post-api-tools-agent-bridge-server | Control AgentBridge MITM server |
| post-api-tools-agent-bridge-agents-agent-id-dns | Enable or disable DNS for one agent |
| get-api-tools-agent-bridge-agents-agent-id-mappings | Get model mappings for one agent |
| put-api-tools-agent-bridge-agents-agent-id-mappings | Update model mappings for one agent |
| get-api-tools-agent-bridge-bypass | List bypass patterns (hosts never decrypted) |
| put-api-tools-agent-bridge-bypass | Update user bypass patterns |
| post-api-tools-agent-bridge-cert | Download or regenerate the AgentBridge CA certificate |
| get-api-tools-agent-bridge-upstream-ca | Get configured upstream CA cert path |
| post-api-tools-agent-bridge-upstream-ca | Set upstream CA cert path for corporate TLS environments |

## omniroute api analytics

| **Command** | **What it does** |
| --- | --- |
| omniroute api analytics | Analytics endpoints |
| get-api-analytics-auto-routing | GET analytics › auto routing |
| get-api-analytics-compression | GET analytics › compression |
| get-api-analytics-diversity | GET analytics › diversity |

## omniroute api api-keys

| **Command** | **What it does** |
| --- | --- |
| omniroute api api-keys | API Keys endpoints |
| get-api-keys | List API keys |
| post-api-keys | Create API key |
| get-api-key-templates | List reusable key policy templates |
| post-api-key-templates | Save a policy or an existing key as a template |
| get-api-key-templates-id- | Read a template and its reference issues |
| patch-api-key-templates-id- | Edit a template with an optimistic revision check |
| delete-api-key-templates-id- | Delete a template without changing existing keys |
| get-api-keys-id-template-policy | Preview a key policy without revealing its credential |
| post-api-keys-import | Import a caller-supplied API key without replacing existing keys |
| get-api-keys-id- | Get API key |
| patch-api-keys-id- | Update API key |
| delete-api-keys-id- | Delete API key |
| post-api-keys-id-access | Add or remove allowed models and combos on an API key atomically |
| get-api-keys-id-devices | List devices for an API key |

## omniroute api assess

| **Command** | **What it does** |
| --- | --- |
| omniroute api assess | Assess endpoints |
| get-api-assess | GET assess |
| post-api-assess | POST assess |

## omniroute api audio

| **Command** | **What it does** |
| --- | --- |
| omniroute api audio | Audio endpoints |
| post-api-v1-audio-speech | Generate speech audio |
| post-api-v1-audio-transcriptions | Transcribe audio |
| post-api-v1-audio-translations | Translate audio to English |
| get-api-v1-voices | List ElevenLabs voices |
| post-api-v1-speech-to-text | ElevenLabs speech-to-text |
| post-api-v1-text-to-speech-voice-id- | ElevenLabs text-to-speech |
| post-api-v1-sound-generation | Create an ElevenLabs sound effect |
| post-api-v1-music | Compose ElevenLabs music |
| post-api-v1-music-stream | Stream ElevenLabs music |
| post-api-v1-music-detailed | Compose ElevenLabs music with its composition plan |
| post-api-v1-music-detailed-stream | Stream ElevenLabs music and metadata as SSE |
| post-api-v1-music-plan | Create an ElevenLabs music composition plan |

## omniroute api auth

| **Command** | **What it does** |
| --- | --- |
| omniroute api auth | Auth endpoints |
| get-api-auth-csrf | GET auth › csrf |
| get-api-auth-status | GET auth › status |

## omniroute api batches

| **Command** | **What it does** |
| --- | --- |
| omniroute api batches | Batches endpoints |
| get-api-batches | GET batches |
| get-api-batches-id- | GET batches › \<id> |

## omniroute api budget-rules

| **Command** | **What it does** |
| --- | --- |
| omniroute api budget-rules | Budget Rules endpoints |
| get-api-budget-rules-rules | List group budget rules and groups with member counts |
| post-api-budget-rules-rules | Create a group budget rule |
| patch-api-budget-rules-rules-id- | Change the amount or period of a group budget rule |
| delete-api-budget-rules-rules-id- | Delete a group budget rule |
| post-api-budget-rules-overrides | Set, add to, or exempt personal budget overrides for many keys |
| delete-api-budget-rules-overrides | Remove personal budget overrides by rule id |
| get-api-budget-rules-people | List people with their budget status |
| get-api-budget-rules-effective-key-id- | Effective budget of one key |

## omniroute api cache

| **Command** | **What it does** |
| --- | --- |
| omniroute api cache | Cache endpoints |
| delete-api-cache-entries | DELETE cache › entries |
| get-api-cache-entries | GET cache › entries |
| delete-api-cache-reasoning | DELETE cache › reasoning |
| get-api-cache-reasoning | GET cache › reasoning |

## omniroute api chaos

| **Command** | **What it does** |
| --- | --- |
| omniroute api chaos | Chaos endpoints |
| delete-api-chaos-config | DELETE chaos › config |
| get-api-chaos-config | GET chaos › config |
| put-api-chaos-config | PUT chaos › config |
| post-api-chaos-run | POST chaos › run |

## omniroute api chat

| **Command** | **What it does** |
| --- | --- |
| omniroute api chat | Chat endpoints |
| post-api-v1-chat-completions | Create chat completion |
| get-api-v1-ws | Chat completion over WebSocket (handshake + upgrade) |
| post-api-v1-providers-provider-chat-completions | Create chat completion (provider-specific) |
| post-api-v1-api-chat | Ollama-compatible chat endpoint |

## omniroute api cli-remote-mode

| **Command** | **What it does** |
| --- | --- |
| omniroute api cli-remote-mode | CLI Remote Mode endpoints |
| post-api-cli-connect | Exchange the management password for a scoped CLI access token |
| get-api-cli-whoami | Report the current credential (scope, name, expiry) |
| get-api-cli-tokens | List access tokens (masked) : admin scope |
| post-api-cli-tokens | Create a scoped access token : admin scope |
| delete-api-cli-tokens-id- | Revoke an access token by id or display prefix : admin scope |

## omniroute api cli-tools

| **Command** | **What it does** |
| --- | --- |
| omniroute api cli-tools | CLI Tools endpoints |
| get-api-cli-tools-backups | List CLI tool backups |
| post-api-cli-tools-backups | Create CLI tool backup |
| get-api-cli-tools-runtime-tool-id- | Get runtime status for a CLI tool |
| get-api-cli-tools-guide-settings-tool-id- | Get guide settings for a tool |
| get-api-cli-tools-antigravity-mitm | Get Antigravity MITM proxy settings |
| post-api-cli-tools-antigravity-mitm | Update Antigravity MITM proxy settings |
| delete-api-cli-tools-antigravity-mitm | Reset Antigravity MITM proxy settings |
| get-api-cli-tools-antigravity-mitm-alias | Get Antigravity MITM alias configuration |
| put-api-cli-tools-antigravity-mitm-alias | Update Antigravity MITM alias configuration |
| get-api-cli-tools-claude-settings | Get Claude CLI settings |
| post-api-cli-tools-claude-settings | Apply Claude CLI settings |
| delete-api-cli-tools-claude-settings | Reset Claude CLI settings |
| get-api-cli-tools-cline-settings | Get Cline CLI settings |
| post-api-cli-tools-cline-settings | Apply Cline CLI settings |
| delete-api-cli-tools-cline-settings | Reset Cline CLI settings |
| get-api-cli-tools-codex-profiles | Get Codex profiles |
| post-api-cli-tools-codex-profiles | Create Codex profile |
| put-api-cli-tools-codex-profiles | Update Codex profile |
| delete-api-cli-tools-codex-profiles | Delete Codex profile |
| get-api-cli-tools-codex-settings | Get Codex CLI settings |
| post-api-cli-tools-codex-settings | Apply Codex CLI settings |
| delete-api-cli-tools-codex-settings | Reset Codex CLI settings |
| get-api-cli-tools-droid-settings | Get Droid CLI settings |
| post-api-cli-tools-droid-settings | Apply Droid CLI settings |
| delete-api-cli-tools-droid-settings | Reset Droid CLI settings |
| get-api-cli-tools-kilo-settings | Get Kilo CLI settings |
| post-api-cli-tools-kilo-settings | Apply Kilo CLI settings |
| delete-api-cli-tools-kilo-settings | Reset Kilo CLI settings |
| get-api-cli-tools-openclaw-settings | Get OpenClaw CLI settings |
| post-api-cli-tools-openclaw-settings | Apply OpenClaw CLI settings |
| delete-api-cli-tools-openclaw-settings | Reset OpenClaw CLI settings |
| get-api-cli-tools-crush-settings | Read Crush CLI OmniRoute config |
| post-api-cli-tools-crush-settings | Write Crush CLI OmniRoute config |
| delete-api-cli-tools-crush-settings | Remove OmniRoute from Crush CLI config |
| get-api-cli-tools-codewhale-settings | Read CodeWhale CLI OmniRoute config |
| post-api-cli-tools-codewhale-settings | Write CodeWhale CLI OmniRoute config |
| delete-api-cli-tools-codewhale-settings | Remove OmniRoute from CodeWhale CLI config |
| get-api-cli-tools-all-statuses | GET cli tools › all statuses |
| post-api-cli-tools-apply | POST cli tools › apply |
| get-api-cli-tools-config | GET cli tools › config |
| post-api-cli-tools-config | POST cli tools › config |
| delete-api-cli-tools-deepseek-tui-settings | DELETE cli tools › deepseek tui settings |
| get-api-cli-tools-deepseek-tui-settings | GET cli tools › deepseek tui settings |
| post-api-cli-tools-deepseek-tui-settings | POST cli tools › deepseek tui settings |
| get-api-cli-tools-detect | GET cli tools › detect |
| delete-api-cli-tools-forge-settings | DELETE cli tools › forge settings |
| get-api-cli-tools-forge-settings | GET cli tools › forge settings |
| post-api-cli-tools-forge-settings | POST cli tools › forge settings |
| delete-api-cli-tools-grok-build-settings | DELETE cli tools › grok build settings |
| get-api-cli-tools-grok-build-settings | GET cli tools › grok build settings |
| post-api-cli-tools-grok-build-settings | POST cli tools › grok build settings |
| get-api-cli-tools-hermes-agent-settings | GET cli tools › hermes agent settings |
| post-api-cli-tools-hermes-agent-settings | POST cli tools › hermes agent settings |
| delete-api-cli-tools-jcode-settings | DELETE cli tools › jcode settings |
| get-api-cli-tools-jcode-settings | GET cli tools › jcode settings |
| post-api-cli-tools-jcode-settings | POST cli tools › jcode settings |
| get-api-cli-tools-keys | GET cli tools › keys |
| delete-api-cli-tools-letta-settings | DELETE cli tools › letta settings |
| get-api-cli-tools-letta-settings | GET cli tools › letta settings |
| post-api-cli-tools-letta-settings | POST cli tools › letta settings |
| get-api-cli-tools-logs | GET cli tools › logs |
| delete-api-cli-tools-omp-settings | DELETE cli tools › omp settings |
| get-api-cli-tools-omp-settings | GET cli tools › omp settings |
| post-api-cli-tools-omp-settings | POST cli tools › omp settings |
| get-api-cli-tools-openclaw-auto-order | GET cli tools › openclaw › auto order |
| delete-api-cli-tools-pi-settings | DELETE cli tools › pi settings |
| get-api-cli-tools-pi-settings | GET cli tools › pi settings |
| post-api-cli-tools-pi-settings | POST cli tools › pi settings |
| delete-api-cli-tools-qwen-settings | DELETE cli tools › qwen settings |
| get-api-cli-tools-qwen-settings | GET cli tools › qwen settings |
| post-api-cli-tools-qwen-settings | POST cli tools › qwen settings |
| delete-api-cli-tools-smelt-settings | DELETE cli tools › smelt settings |
| get-api-cli-tools-smelt-settings | GET cli tools › smelt settings |
| post-api-cli-tools-smelt-settings | POST cli tools › smelt settings |
| get-api-cli-tools-status | GET cli tools › status |

## omniroute api cloud

| **Command** | **What it does** |
| --- | --- |
| omniroute api cloud | Cloud endpoints |
| post-api-cloud-auth | Authenticate with cloud worker |
| put-api-cloud-credentials-update | Update cloud worker credentials |
| post-api-cloud-model-resolve | Resolve model via cloud |
| get-api-cloud-models-alias | Get cloud model aliases |
| put-api-cloud-models-alias | Update cloud model alias |

## omniroute api codex

| **Command** | **What it does** |
| --- | --- |
| omniroute api codex | Codex endpoints |
| get-api-codex-connect-token- | GET codex › connect › \<token> |
| post-api-codex-connect-token- | POST codex › connect › \<token> |

## omniroute api combos

| **Command** | **What it does** |
| --- | --- |
| omniroute api combos | Combos endpoints |
| get-api-combos | List routing combos |
| post-api-combos | Create routing combo |
| get-api-combos-id- | Get combo by ID |
| put-api-combos-id- | Update combo |
| patch-api-combos-id- | Update combo |
| delete-api-combos-id- | Delete combo |
| get-api-combos-metrics | Get combo metrics |
| post-api-combos-test | Test a combo configuration |
| post-api-combos-decision-preview | Preview the decision router menu and optionally test one decision |
| get-api-combos-auto | GET combos › auto |
| get-api-combos-builder-options | GET combos › builder › options |
| post-api-combos-duplicate | POST combos › duplicate |
| get-api-combos-reorder | GET combos › reorder |
| post-api-combos-reorder | POST combos › reorder |

## omniroute api compression

| **Command** | **What it does** |
| --- | --- |
| omniroute api compression | Compression endpoints |
| get-api-settings-compression | Get global compression settings |
| put-api-settings-compression | Update global compression settings |
| get-api-settings-compression-mcp-accessibility | Get the MCP tool-output accessibility (trimming) config |
| put-api-settings-compression-mcp-accessibility | Update the MCP tool-output accessibility (trimming) config |
| post-api-compression-preview | Preview compression for a message payload |
| get-api-compression-language-packs | List Caveman compression language packs |
| get-api-compression-rules | List Caveman compression rule metadata |
| get-api-context-rtk-config | Get RTK compression settings |
| put-api-context-rtk-config | Update RTK compression settings |
| get-api-context-rtk-filters | List RTK filters and load diagnostics |
| post-api-context-rtk-import | Validate or install an RTK TOML schema v1 filter file |
| post-api-context-rtk-test | Run RTK compression preview for text |
| get-api-context-rtk-raw-output-id- | Read retained redacted RTK raw output |
| post-api-compression-compare | POST compression › compare |
| post-api-compression-compare-verify | POST compression › compare › verify |
| get-api-compression-engines | GET compression › engines |
| post-api-compression-retrieve | POST compression › retrieve |

## omniroute api conductor

| **Command** | **What it does** |
| --- | --- |
| omniroute api conductor | Conductor endpoints |
| post-api-conductor-ask | POST conductor › ask |
| get-api-conductor-fleet | GET conductor › fleet |
| post-api-conductor-tasks | POST conductor › tasks |
| get-api-conductor-tasks-id- | GET conductor › tasks › \<id> |
| post-api-conductor-tasks-id-cancel | POST conductor › tasks › \<id> › cancel |

## omniroute api context

| **Command** | **What it does** |
| --- | --- |
| omniroute api context | Context endpoints |
| get-api-context-analytics | GET context › analytics |
| get-api-context-analytics-engine | GET context › analytics › engine |
| get-api-context-caveman-config | GET context › caveman › config |
| put-api-context-caveman-config | PUT context › caveman › config |
| get-api-context-combos | GET context › combos |
| post-api-context-combos | POST context › combos |
| delete-api-context-combos-id- | DELETE context › combos › \<id> |
| get-api-context-combos-id- | GET context › combos › \<id> |
| put-api-context-combos-id- | PUT context › combos › \<id> |
| get-api-context-combos-id-assignments | GET context › combos › \<id> › assignments |
| put-api-context-combos-id-assignments | PUT context › combos › \<id> › assignments |
| get-api-context-combos-default | GET context › combos › default |
| post-api-context-combos-default | POST context › combos › default |
| put-api-context-combos-default | PUT context › combos › default |
| get-api-context-rtk-discover | GET context › rtk › discover |
| get-api-context-rtk-learn | GET context › rtk › learn |

## omniroute api conversations

| **Command** | **What it does** |
| --- | --- |
| omniroute api conversations | Conversations endpoints |
| get-api-conversations | GET conversations |
| get-api-conversations-id-tree | GET conversations › \<id> › tree |

## omniroute api copilot

| **Command** | **What it does** |
| --- | --- |
| omniroute api copilot | Copilot endpoints |
| post-api-copilot-chat | POST copilot › chat |

## omniroute api cursor-cli

| **Command** | **What it does** |
| --- | --- |
| omniroute api cursor-cli | Cursor cli endpoints |
| get-api-cursor-cli-path- | GET cursor cli › \<path> |
| post-api-cursor-cli-path- | POST cursor cli › \<path> |

## omniroute api dahl

| **Command** | **What it does** |
| --- | --- |
| omniroute api dahl | Dahl endpoints |
| post-api-dahl-tokens | POST dahl › tokens |

## omniroute api db

| **Command** | **What it does** |
| --- | --- |
| omniroute api db | Db endpoints |
| get-api-db-health | GET db › health |
| post-api-db-health | POST db › health |

## omniroute api db-backups

| **Command** | **What it does** |
| --- | --- |
| omniroute api db-backups | Db backups endpoints |
| get-api-db-backups-export | GET db backups › export |
| get-api-db-backups-export-all | GET db backups › exportAll |
| post-api-db-backups-import | POST db backups › import |

## omniroute api decisions

| **Command** | **What it does** |
| --- | --- |
| omniroute api decisions | Decisions endpoints |
| post-api-v1-decisions | Native OpenAI Decisions |
| options-api-v1-decisions | CORS preflight for native Decisions |
| post-api-v1-systemone | System One typed decisions |
| get-api-v1-systemone | List decisions-capable models |
| get-api-v1-systemone-models | Decision-model catalog (System One and native Decisions) |

## omniroute api discovery

| **Command** | **What it does** |
| --- | --- |
| omniroute api discovery | Discovery endpoints |
| get-api-discovery-results | GET discovery › results |
| delete-api-discovery-results-id- | DELETE discovery › results › \<id> |
| get-api-discovery-results-id- | GET discovery › results › \<id> |
| post-api-discovery-scan | POST discovery › scan |
| post-api-discovery-verify-id- | POST discovery › verify › \<id> |

## omniroute api docs

| **Command** | **What it does** |
| --- | --- |
| omniroute api docs | Docs endpoints |
| get-api-docs | GET docs |
| get-api-docs-codex-cli | GET docs › codex cli |

## omniroute api embedded-services

| **Command** | **What it does** |
| --- | --- |
| omniroute api embedded-services | Embedded Services endpoints |
| post-api-services-9router-install | Install 9Router from npm |
| post-api-services-9router-start | Start 9Router |
| post-api-services-9router-stop | Stop 9Router |
| post-api-services-9router-restart | Restart 9Router |
| post-api-services-9router-update | Update 9Router to a newer npm version |
| post-api-services-9router-rotate-key | Rotate the 9Router API key |
| get-api-services-9router-status | Get 9Router status |
| post-api-services-9router-auto-start | Toggle 9Router auto-start |
| post-api-services-9router-auto-restart-adopted | Toggle 9Router auto-restart-when-adopted |
| post-api-services-cliproxy-install | Install CLIProxyAPI from npm |
| post-api-services-cliproxy-start | Start CLIProxyAPI |
| post-api-services-cliproxy-stop | Stop CLIProxyAPI |
| post-api-services-cliproxy-restart | Restart CLIProxyAPI |
| post-api-services-cliproxy-update | Update CLIProxyAPI to a newer npm version |
| get-api-services-cliproxy-status | Get CLIProxyAPI status |
| post-api-services-cliproxy-auto-start | Toggle CLIProxyAPI auto-start |
| post-api-services-cliproxy-auto-restart-adopted | Toggle CLIProxyAPI auto-restart-when-adopted |
| post-api-services-mux-install | Install Mux from npm |
| post-api-services-mux-start | Start Mux |
| post-api-services-mux-stop | Stop Mux |
| post-api-services-mux-restart | Restart Mux |
| post-api-services-mux-update | Update Mux to a newer npm version |
| get-api-services-mux-status | Get Mux status |
| post-api-services-mux-auto-start | Toggle Mux auto-start |
| post-api-services-mux-auto-restart-adopted | Toggle Mux auto-restart-when-adopted |
| post-api-services-openwa-install | Install open-wa from npm |
| post-api-services-openwa-start | Start open-wa |
| post-api-services-openwa-stop | Stop open-wa |
| post-api-services-openwa-restart | Restart open-wa |
| post-api-services-openwa-update | Update open-wa to a newer npm version |
| get-api-services-openwa-status | Get open-wa status |
| post-api-services-openwa-auto-start | Toggle open-wa auto-start |
| post-api-services-openwa-auto-restart-adopted | Toggle open-wa auto-restart-when-adopted |
| post-api-services-bifrost-install | Install Bifrost |
| post-api-services-bifrost-start | Start Bifrost |
| post-api-services-bifrost-stop | Stop Bifrost |
| post-api-services-bifrost-restart | Restart Bifrost |
| post-api-services-bifrost-update | Update Bifrost |
| get-api-services-bifrost-status | Get Bifrost status |
| post-api-services-bifrost-auto-start | Toggle Bifrost auto-start |
| post-api-services-bifrost-auto-restart-adopted | Toggle Bifrost auto-restart-when-adopted |
| post-api-services-dario-install | Install Dario from npm |
| post-api-services-dario-start | Start Dario |
| post-api-services-dario-stop | Stop Dario |
| post-api-services-dario-restart | Restart Dario |
| post-api-services-dario-update | Update Dario to a newer npm version |
| get-api-services-dario-status | Get Dario status |
| post-api-services-dario-auto-start | Toggle Dario auto-start |
| post-api-services-dario-auto-restart-adopted | Toggle Dario auto-restart-when-adopted |
| post-api-services-dario-admin-login-start | Start a Dario account-pool login (device-code style) |
| post-api-services-dario-admin-login-complete | Complete a Dario account-pool login |
| get-api-services-dario-admin-accounts | List Dario account-pool accounts |
| delete-api-services-dario-admin-accounts | Remove a Dario account-pool account |
| get-api-services-dario-admin-import-from-omniroute | List OmniRoute claude connections eligible for Dario import |
| post-api-services-dario-admin-import-from-omniroute | Import an OmniRoute claude connection's OAuth tokens into Dario |
| post-api-services-llmlingua-install | Install LLMLingua |
| post-api-services-llmlingua-start | Start LLMLingua |
| post-api-services-llmlingua-stop | Stop LLMLingua |
| post-api-services-llmlingua-restart | Restart LLMLingua |
| post-api-services-llmlingua-update | Update LLMLingua |
| get-api-services-llmlingua-status | Get LLMLingua status |
| post-api-services-llmlingua-auto-start | Toggle LLMLingua auto-start |
| post-api-services-llmlingua-auto-restart-adopted | Toggle LLMLingua auto-restart-when-adopted |
| post-api-services-singbox-install | Install sing-box |
| post-api-services-singbox-start | Start sing-box |
| post-api-services-singbox-stop | Stop sing-box |
| post-api-services-singbox-restart | Restart sing-box |
| post-api-services-singbox-update | Re-verify/reinstall the pinned sing-box release |
| get-api-services-singbox-status | Get sing-box status |
| post-api-services-singbox-auto-start | Toggle sing-box auto-start |
| post-api-services-singbox-auto-restart-adopted | Toggle sing-box auto-restart-when-adopted |
| get-api-services-name-logs | Stream service logs via SSE |

## omniroute api embeddings

| **Command** | **What it does** |
| --- | --- |
| omniroute api embeddings | Embeddings endpoints |
| post-api-v1-embeddings | Create embeddings |
| post-api-v1-multimodal-embeddings | Create embeddings (Jina multimodal-embeddings alias) |
| get-api-v1-multimodal-embeddings | List embedding models (Jina multimodal-embeddings alias) |
| post-api-v1-providers-provider-embeddings | Create embeddings (provider-specific) |

## omniroute api evals

| **Command** | **What it does** |
| --- | --- |
| omniroute api evals | Evals endpoints |
| post-api-evals-suites | POST evals › suites |
| delete-api-evals-suites-suite-id- | DELETE evals › suites › \<suiteId> |
| get-api-evals-suites-suite-id- | GET evals › suites › \<suiteId> |
| put-api-evals-suites-suite-id- | PUT evals › suites › \<suiteId> |

## omniroute api fallback

| **Command** | **What it does** |
| --- | --- |
| omniroute api fallback | Fallback endpoints |
| get-api-fallback-chains | List fallback chains |
| post-api-fallback-chains | Create fallback chain |
| delete-api-fallback-chains | Delete fallback chain |

## omniroute api files

| **Command** | **What it does** |
| --- | --- |
| omniroute api files | Files endpoints |
| get-api-files | GET files |
| get-api-files-id-content | GET files › \<id> › content |

## omniroute api free-models

| **Command** | **What it does** |
| --- | --- |
| omniroute api free-models | Free models endpoints |
| get-api-free-models | GET free models |

## omniroute api free-provider-rankings

| **Command** | **What it does** |
| --- | --- |
| omniroute api free-provider-rankings | Free provider rankings endpoints |
| get-api-free-provider-rankings | GET free provider rankings |

## omniroute api free-tier

| **Command** | **What it does** |
| --- | --- |
| omniroute api free-tier | Free tier endpoints |
| get-api-free-tier-summary | GET free tier › summary |

## omniroute api gamification

| **Command** | **What it does** |
| --- | --- |
| omniroute api gamification | Gamification endpoints |
| get-api-gamification-anomalies | GET gamification › anomalies |
| get-api-gamification-badges | GET gamification › badges |
| get-api-gamification-badges-earned | GET gamification › badges › earned |
| get-api-gamification-federation-leaderboard | GET gamification › federation › leaderboard |
| post-api-gamification-federation-score | POST gamification › federation › score |
| delete-api-gamification-invite | DELETE gamification › invite |
| get-api-gamification-invite | GET gamification › invite |
| post-api-gamification-invite | POST gamification › invite |
| post-api-gamification-invite-redeem | POST gamification › invite › redeem |
| get-api-gamification-leaderboard | GET gamification › leaderboard |
| get-api-gamification-level | GET gamification › level |
| get-api-gamification-notifications | GET gamification › notifications |
| post-api-gamification-rotate | POST gamification › rotate |
| delete-api-gamification-servers | DELETE gamification › servers |
| get-api-gamification-servers | GET gamification › servers |
| post-api-gamification-servers | POST gamification › servers |
| get-api-gamification-stream | GET gamification › stream |
| get-api-gamification-transfer | GET gamification › transfer |
| post-api-gamification-transfer | POST gamification › transfer |

## omniroute api github-skills

| **Command** | **What it does** |
| --- | --- |
| omniroute api github-skills | Github skills endpoints |
| get-api-github-skills | GET github skills |
| post-api-github-skills | POST github skills |

## omniroute api guardrails

| **Command** | **What it does** |
| --- | --- |
| omniroute api guardrails | Guardrails endpoints |
| get-api-guardrails | GET guardrails |
| post-api-guardrails-test | POST guardrails › test |

## omniroute api headroom

| **Command** | **What it does** |
| --- | --- |
| omniroute api headroom | Headroom endpoints |
| post-api-headroom-start | POST headroom › start |
| get-api-headroom-status | GET headroom › status |
| post-api-headroom-stop | POST headroom › stop |

## omniroute api health

| **Command** | **What it does** |
| --- | --- |
| omniroute api health | Health endpoints |
| get-api-health-degradation | GET health › degradation |
| get-api-health-ping | GET health › ping |

## omniroute api images

| **Command** | **What it does** |
| --- | --- |
| omniroute api images | Images endpoints |
| post-api-v1-images-generations | Generate images |
| post-api-v1-providers-provider-images-generations | Generate images (provider-specific) |
| post-api-v1-ocr | Document OCR |

## omniroute api intelligence

| **Command** | **What it does** |
| --- | --- |
| omniroute api intelligence | Intelligence endpoints |
| delete-api-intelligence-overrides | DELETE intelligence › overrides |
| post-api-intelligence-overrides | POST intelligence › overrides |
| delete-api-intelligence-sync | DELETE intelligence › sync |
| get-api-intelligence-sync | GET intelligence › sync |
| post-api-intelligence-sync | POST intelligence › sync |

## omniroute api internal

| **Command** | **What it does** |
| --- | --- |
| omniroute api internal | Internal endpoints |
| post-api-internal-codex-responses-ws | POST internal › codex responses ws |

## omniroute api issue-agent

| **Command** | **What it does** |
| --- | --- |
| omniroute api issue-agent | Issue agent endpoints |
| get-api-issue-agent-runs | GET issue agent › runs |
| post-api-issue-agent-runs | POST issue agent › runs |

## omniroute api keys

| **Command** | **What it does** |
| --- | --- |
| omniroute api keys | Keys endpoints |
| post-api-keys-id-regenerate | POST keys › \<id> › regenerate |
| get-api-keys-id-reveal | GET keys › \<id> › reveal |
| get-api-keys-id-usage-limits | GET keys › \<id> › usage limits |
| get-api-keys-id-self-service | GET keys › \<id> › self service |
| put-api-keys-id-self-service | PUT keys › \<id> › self service |
| get-api-keys-groups | GET keys › groups |
| post-api-keys-groups | POST keys › groups |
| delete-api-keys-groups-id- | DELETE keys › groups › \<id> |
| get-api-keys-groups-id- | GET keys › groups › \<id> |
| put-api-keys-groups-id- | PUT keys › groups › \<id> |
| delete-api-keys-groups-id-keys | DELETE keys › groups › \<id> › keys |
| get-api-keys-groups-id-keys | GET keys › groups › \<id> › keys |
| post-api-keys-groups-id-keys | POST keys › groups › \<id> › keys |
| delete-api-keys-groups-id-permissions | DELETE keys › groups › \<id> › permissions |
| get-api-keys-groups-id-permissions | GET keys › groups › \<id> › permissions |
| post-api-keys-groups-id-permissions | POST keys › groups › \<id> › permissions |

## omniroute api local

| **Command** | **What it does** |
| --- | --- |
| omniroute api local | Local endpoints |
| post-api-local-redis-start | POST local › redis › start |
| get-api-local-redis-status | GET local › redis › status |
| post-api-local-redis-stop | POST local › redis › stop |

## omniroute api logs

| **Command** | **What it does** |
| --- | --- |
| omniroute api logs | Logs endpoints |
| get-api-logs-id- | GET logs › \<id> |
| get-api-logs-console | Read retained application console history |
| get-api-logs-detail | GET logs › detail |
| post-api-logs-detail | POST logs › detail |
| get-api-logs-export | GET logs › export |

## omniroute api mcp

| **Command** | **What it does** |
| --- | --- |
| omniroute api mcp | Mcp endpoints |
| get-api-mcp-audit | GET mcp › audit |
| get-api-mcp-audit-stats | GET mcp › audit › stats |
| get-api-mcp-sse | GET mcp › sse |
| post-api-mcp-sse | POST mcp › sse |
| get-api-mcp-status | GET mcp › status |
| delete-api-mcp-stream | DELETE mcp › stream |
| get-api-mcp-stream | GET mcp › stream |
| post-api-mcp-stream | POST mcp › stream |
| get-api-mcp-tools | GET mcp › tools |

## omniroute api memory

| **Command** | **What it does** |
| --- | --- |
| omniroute api memory | Memory endpoints |
| get-api-memory | List memory entries |
| post-api-memory | Create a memory entry |
| get-api-memory-id- | Get a single memory entry |
| put-api-memory-id- | Update a memory entry |
| delete-api-memory-id- | Delete a memory entry |
| get-api-memory-health | Memory store health check |
| post-api-memory-retrieve-preview | Dry-run memory retrieval (Playground) |
| get-api-memory-embedding-providers | List embedding providers |
| get-api-memory-engine-status | Memory engine status |
| post-api-memory-summarize | Compact old memories |
| post-api-memory-reindex | Trigger vector reindex |
| get-api-settings-memory | Get memory settings |
| put-api-settings-memory | Update memory settings |
| get-api-settings-qdrant | Get Qdrant settings |
| put-api-settings-qdrant | Update Qdrant settings |
| get-api-settings-qdrant-health | Qdrant health probe |
| post-api-settings-qdrant-search | Qdrant semantic search test |
| post-api-settings-qdrant-cleanup | Clean up expired Qdrant points |
| get-api-settings-qdrant-embedding-models | List Qdrant embedding models |

## omniroute api messages

| **Command** | **What it does** |
| --- | --- |
| omniroute api messages | Messages endpoints |
| post-api-v1-messages | Create message (Anthropic-compatible) |
| post-api-v1-messages-count-tokens | Count tokens for a message |

## omniroute api middleware

| **Command** | **What it does** |
| --- | --- |
| omniroute api middleware | Middleware endpoints |
| get-api-middleware-hooks | GET middleware › hooks |
| post-api-middleware-hooks | POST middleware › hooks |
| delete-api-middleware-hooks-name- | DELETE middleware › hooks › \<name> |
| get-api-middleware-hooks-name- | GET middleware › hooks › \<name> |
| put-api-middleware-hooks-name- | PUT middleware › hooks › \<name> |

## omniroute api model-capability-overrides

| **Command** | **What it does** |
| --- | --- |
| omniroute api model-capability-overrides | Model capability overrides endpoints |
| delete-api-model-capability-overrides | DELETE model capability overrides |
| get-api-model-capability-overrides | GET model capability overrides |
| patch-api-model-capability-overrides | PATCH model capability overrides |

## omniroute api model-combo-mappings

| **Command** | **What it does** |
| --- | --- |
| omniroute api model-combo-mappings | Model combo mappings endpoints |
| get-api-model-combo-mappings | GET model combo mappings |
| post-api-model-combo-mappings | POST model combo mappings |
| delete-api-model-combo-mappings-id- | DELETE model combo mappings › \<id> |
| get-api-model-combo-mappings-id- | GET model combo mappings › \<id> |
| put-api-model-combo-mappings-id- | PUT model combo mappings › \<id> |

## omniroute api models

| **Command** | **What it does** |
| --- | --- |
| omniroute api models | Models endpoints |
| get-api-v1-models | List available models |
| post-api-v1-models-query | Query a model shortlist |
| get-api-v1-models-health | Per-model pause state for the caller's key |
| get-api-v1-providers-provider-models | List models for a specific provider |
| get-api-models | List models (management) |
| put-api-models-alias | Create or update a model alias |
| get-api-models-catalog | Get full model catalog |
| get-v1-api-tags | List Ollama-compatible model tags with an API key |
| get-api-v1beta-models | List models (Gemini format) |
| post-api-v1beta-models-path- | Gemini generateContent |
| get-api-models-openrouter-catalog | GET models › openrouter catalog |
| post-api-models-test | POST models › test |
| post-api-models-test-all | POST models › test all |
| get-api-v1-fal-models | Discover Fal endpoints or load one endpoint's validated schema |

## omniroute api moderations

| **Command** | **What it does** |
| --- | --- |
| omniroute api moderations | Moderations endpoints |
| post-api-v1-moderations | Create moderation |

## omniroute api network

| **Command** | **What it does** |
| --- | --- |
| omniroute api network | Network endpoints |
| get-api-network-info | GET network › info |

## omniroute api oauth

| **Command** | **What it does** |
| --- | --- |
| omniroute api oauth | OAuth endpoints |
| get-api-oauth-provider-action- | OAuth flow handler |
| get-api-oauth-cursor-auto-import | Auto-import Cursor OAuth credentials |
| get-api-oauth-cursor-import | Get Cursor import status |
| post-api-oauth-cursor-import | Import Cursor OAuth credentials |
| get-api-oauth-kiro-auto-import | Auto-import Kiro OAuth credentials |
| get-api-oauth-kiro-import | Get Kiro import status |
| post-api-oauth-kiro-import | Import Kiro OAuth credentials |
| get-api-oauth-kiro-social-authorize | Initiate Kiro social OAuth authorization |
| post-api-oauth-kiro-social-exchange | Exchange Kiro social OAuth token |
| post-api-oauth-codex-import-token | Import a Codex connection from a bare access token |
| post-api-oauth-provider-paste-credentials | POST oauth › \<provider> › paste credentials |
| post-api-oauth-provider-import-export | Import OAuth accounts from a third-party account-manager export |
| get-api-oauth-cliproxy-import | GET oauth › cliproxy import |
| post-api-oauth-cliproxy-import | POST oauth › cliproxy import |
| post-api-oauth-codex-import | POST oauth › codex › import |
| post-api-oauth-cursor-login-cancel | POST oauth › cursor › login › cancel |
| post-api-oauth-cursor-login-poll | POST oauth › cursor › login › poll |
| post-api-oauth-cursor-login-start | POST oauth › cursor › login › start |
| post-api-oauth-kiro-api-key | POST oauth › kiro › api key |
| post-api-oauth-trae-authorize-state | POST oauth › trae › authorize state |
| get-api-oauth-trae-import | GET oauth › trae › import |
| post-api-oauth-trae-import | POST oauth › trae › import |

## omniroute api omniroute

| **Command** | **What it does** |
| --- | --- |
| omniroute api omniroute | Omniroute endpoints |
| post-api-omniroute-route-preview | POST omniroute › route › preview |
| get-api-omniroute-status | GET omniroute › status |

## omniroute api omnirouteapicatchall

| **Command** | **What it does** |
| --- | --- |
| omniroute api omnirouteapicatchall | OmnirouteApiCatchAll endpoints |
| delete-api-omniroute-api-catch-all- | DELETE \<omnirouteApiCatchAll> |
| get-api-omniroute-api-catch-all- | GET \<omnirouteApiCatchAll> |
| patch-api-omniroute-api-catch-all- | PATCH \<omnirouteApiCatchAll> |
| post-api-omniroute-api-catch-all- | POST \<omnirouteApiCatchAll> |
| put-api-omniroute-api-catch-all- | PUT \<omnirouteApiCatchAll> |

## omniroute api playground

| **Command** | **What it does** |
| --- | --- |
| omniroute api playground | Playground endpoints |
| post-api-playground-improve-prompt | Improve prompt via LLM |
| get-api-playground-presets | List playground presets |
| post-api-playground-presets | Create playground preset |
| get-api-playground-presets-id- | Get playground preset |
| put-api-playground-presets-id- | Update playground preset |
| delete-api-playground-presets-id- | Delete playground preset |
| post-api-playground-simulate-route | POST playground › simulate route |

## omniroute api plugins

| **Command** | **What it does** |
| --- | --- |
| omniroute api plugins | Plugins endpoints |
| get-api-plugins | GET plugins |
| post-api-plugins | POST plugins |
| delete-api-plugins-name- | DELETE plugins › \<name> |
| get-api-plugins-name- | GET plugins › \<name> |
| post-api-plugins-name-activate | POST plugins › \<name> › activate |
| get-api-plugins-name-config | GET plugins › \<name> › config |
| put-api-plugins-name-config | PUT plugins › \<name> › config |
| post-api-plugins-name-deactivate | POST plugins › \<name> › deactivate |
| get-api-plugins-marketplace | GET plugins › marketplace |
| post-api-plugins-marketplace-install | POST plugins › marketplace › install |
| post-api-plugins-scan | POST plugins › scan |

## omniroute api pricing

| **Command** | **What it does** |
| --- | --- |
| omniroute api pricing | Pricing endpoints |
| get-api-pricing | Get model pricing |
| post-api-pricing | Set model pricing |
| get-api-pricing-defaults | Get default pricing |
| get-api-pricing-models | Get pricing per model |
| get-api-pricing-unpriced-usage | List recent usage with no configured price |
| delete-api-pricing-sync | DELETE pricing › sync |
| get-api-pricing-sync | GET pricing › sync |
| post-api-pricing-sync | POST pricing › sync |

## omniroute api provider-metrics

| **Command** | **What it does** |
| --- | --- |
| omniroute api provider-metrics | Provider metrics endpoints |
| get-api-provider-metrics | GET provider metrics |

## omniroute api provider-nodes

| **Command** | **What it does** |
| --- | --- |
| omniroute api provider-nodes | Provider Nodes endpoints |
| get-api-provider-nodes | List provider nodes |
| post-api-provider-nodes | Create provider node |
| put-api-provider-nodes-id- | Update provider node |
| delete-api-provider-nodes-id- | Delete provider node |
| post-api-provider-nodes-validate | Validate a provider node |
| get-api-provider-models | List provider models |
| post-api-provider-models | Add a custom model |
| put-api-provider-models | Update model metadata or per-model overrides |
| post-api-provider-models-validate-and-add | Validate and add a custom chat model on one exact connection |

## omniroute api provider-stats

| **Command** | **What it does** |
| --- | --- |
| omniroute api provider-stats | Provider stats endpoints |
| get-api-provider-stats | GET provider stats |

## omniroute api providers

| **Command** | **What it does** |
| --- | --- |
| omniroute api providers | Providers endpoints |
| get-api-providers | List provider connections |
| post-api-providers | Create provider connection |
| get-api-providers-id- | Get provider connection |
| patch-api-providers-id- | Update provider connection |
| delete-api-providers-id- | Delete provider connection |
| post-api-providers-id-test | Test provider connection |
| get-api-providers-id-test-message | Read an account's saved test model and the global test message |
| put-api-providers-id-test-message | Save the chat model used by this account's test-message button |
| post-api-providers-id-test-message | Send one real test message through the selected account |
| get-api-providers-id-models | List models for a provider |
| get-api-providers-cursor-agent-availability | Check cursor-agent availability |
| post-api-providers-test-batch | Test multiple providers at once |
| post-api-providers-validate | Validate provider credentials |
| get-api-providers-client | Get client-side provider info |
| post-api-providers-agy-auth-import | Import an Antigravity CLI (agy) token file as an \`agy\` connection |
| post-api-providers-agy-auth-import-bulk | Bulk-import multiple Antigravity CLI (agy) token files (up to 50) |
| post-api-providers-agy-auth-zip-extract | Extract \`.json\` token files from an uploaded ZIP for agy bulk import |
| post-api-providers-agy-auth-apply-local | Auto-detect and import the local Antigravity CLI (agy) login from disk |
| get-api-v1-providers-suggested-models | Suggested media models |
| get-api-v1-provider-plugin-manifest | Provider plugin manifest |
| get-api-providers-id-cc-alias | GET providers › \<id> › cc alias |
| put-api-providers-id-cc-alias | PUT providers › \<id> › cc alias |
| get-api-providers-id-chatgpt-web-codex-doctor | GET providers › \<id> › chatgpt web codex doctor |
| post-api-providers-id-claude-auth-apply-local | POST providers › \<id> › claude auth › apply local |
| post-api-providers-id-claude-auth-export | POST providers › \<id> › claude auth › export |
| post-api-providers-id-codex-auth-apply-local | POST providers › \<id> › codex auth › apply local |
| post-api-providers-id-codex-auth-export | POST providers › \<id> › codex auth › export |
| delete-api-providers-id-interception-rules | DELETE providers › \<id> › interception rules |
| get-api-providers-id-interception-rules | GET providers › \<id> › interception rules |
| put-api-providers-id-interception-rules | PUT providers › \<id> › interception rules |
| post-api-providers-id-login | POST providers › \<id> › login |
| delete-api-providers-id-param-filters | DELETE providers › \<id> › param filters |
| get-api-providers-id-param-filters | GET providers › \<id> › param filters |
| put-api-providers-id-param-filters | PUT providers › \<id> › param filters |
| post-api-providers-id-refresh | POST providers › \<id> › refresh |
| post-api-providers-id-refresh-cursor | POST providers › \<id> › refresh cursor |
| post-api-providers-id-refresh-token | POST providers › \<id> › refresh token |
| post-api-providers-id-sync-models | POST providers › \<id> › sync models |
| post-api-providers-bulk | POST providers › bulk |
| post-api-providers-bulk-web-session | POST providers › bulk web session |
| post-api-providers-claude-auth-import | POST providers › claude auth › import |
| post-api-providers-claude-auth-import-bulk | POST providers › claude auth › import bulk |
| post-api-providers-claude-auth-zip-extract | POST providers › claude auth › zip extract |
| post-api-providers-codex-auth-import | POST providers › codex auth › import |
| post-api-providers-codex-auth-import-bulk | POST providers › codex auth › import bulk |
| post-api-providers-codex-auth-zip-extract | POST providers › codex auth › zip extract |
| post-api-providers-command-code-auth-apply | POST providers › command code › auth › apply |
| post-api-providers-command-code-auth-callback | POST providers › command code › auth › callback |
| post-api-providers-command-code-auth-start | POST providers › command code › auth › start |
| get-api-providers-command-code-auth-status | GET providers › command code › auth › status |
| post-api-providers-command-code-auth-status | POST providers › command code › auth › status |
| get-api-providers-expiration | GET providers › expiration |
| get-api-providers-free-onboarding | GET providers › free onboarding |
| post-api-providers-free-onboarding | POST providers › free onboarding |
| get-api-providers-health-autopilot | GET providers › health autopilot |
| post-api-providers-health-autopilot-actions | POST providers › health autopilot › actions |
| get-api-providers-health-matrix | GET providers › health matrix |
| post-api-providers-import | POST providers › import |
| get-api-providers-openrouter-stats | GET providers › openrouter stats |
| get-api-providers-quota-windows | GET providers › quota windows |
| post-api-providers-volcengine-plan-connect | POST providers › volcengine plan › connect |
| post-api-providers-volcengine-plan-connect-session-id-cancel | POST providers › volcengine plan › connect › \<sessionId> › cancel |
| post-api-providers-volcengine-plan-connect-session-id-code | POST providers › volcengine plan › connect › \<sessionId> › code |
| post-api-providers-volcengine-plan-connect-session-id-identity | POST providers › volcengine plan › connect › \<sessionId> › identity |
| post-api-providers-volcengine-plan-connect-session-id-resend | POST providers › volcengine plan › connect › \<sessionId> › resend |
| get-api-providers-volcengine-plan-connect-session-id-status | GET providers › volcengine plan › connect › \<sessionId> › status |
| get-api-providers-web-session-contract | GET providers › web session contract |
| post-api-providers-zed-discover | POST providers › zed › discover |
| post-api-providers-zed-import | POST providers › zed › import |
| post-api-providers-zed-manual-import | POST providers › zed › manual import |
| post-api-v1-fal-run | Execute validated native Fal model inputs |
| get-api-v1-fal-jobs-id- | Poll a saved Fal job or retrieve its result without resubmission |
| post-api-v1-fal-jobs-id- | Send one authorized invocation to an active Fal realtime or HTTP WebSocket |
| delete-api-v1-fal-jobs-id- | Cancel a saved Fal job or close its realtime session |
| get-api-providers-id-fal | Search Fal models or load a schema for a managed connection |
| put-api-providers-id-fal | Register a validated native Fal endpoint or schema override |
| delete-api-providers-id-fal | Remove a Fal endpoint override and cached schema |

## omniroute api proxy-fallback

| **Command** | **What it does** |
| --- | --- |
| omniroute api proxy-fallback | Proxy fallback endpoints |
| post-api-proxy-fallback-test | POST proxy fallback › test |

## omniroute api proxy-subscriptions

| **Command** | **What it does** |
| --- | --- |
| omniroute api proxy-subscriptions | Proxy Subscriptions endpoints |
| get-api-v1-management-proxy-subscriptions | List proxy subscriptions |
| post-api-v1-management-proxy-subscriptions | Create a proxy subscription |
| get-api-v1-management-proxy-subscriptions-id- | Get a proxy subscription |
| patch-api-v1-management-proxy-subscriptions-id- | Update a proxy subscription |
| delete-api-v1-management-proxy-subscriptions-id- | Delete a proxy subscription |
| get-api-v1-management-proxy-subscriptions-id-nodes | Get a subscription's last-parsed node summary |
| post-api-v1-management-proxy-subscriptions-id-refresh | Refresh a proxy subscription |

## omniroute api quota

| **Command** | **What it does** |
| --- | --- |
| omniroute api quota | Quota endpoints |
| get-api-quota-pools | List quota pools |
| post-api-quota-pools | Create quota pool |
| get-api-quota-pools-id- | Get quota pool by ID |
| patch-api-quota-pools-id- | Update quota pool (name or allocations) |
| delete-api-quota-pools-id- | Delete quota pool |
| get-api-quota-pools-id-usage | Get pool usage snapshot (per-key consumption + burn rate) |
| get-api-quota-plans | List resolved provider plans (catalog + manual overrides) |
| get-api-quota-plans-connection-id- | Get resolved plan for a connection |
| put-api-quota-plans-connection-id- | Upsert manual plan override for a connection |
| delete-api-quota-plans-connection-id- | Delete manual plan override (reverts to catalog/auto) |
| get-api-quota-preview | Dry-run quota enforcement check (preview only, no consumption recorded) |
| get-api-quota-groups | GET quota › groups |
| post-api-quota-groups | POST quota › groups |
| delete-api-quota-groups-id- | DELETE quota › groups › \<id> |
| patch-api-quota-groups-id- | PATCH quota › groups › \<id> |
| get-api-quota-keys-id-models | GET quota › keys › \<id> › models |
| get-api-quota-pools-id-log | GET quota › pools › \<id> › log |

## omniroute api radar

| **Command** | **What it does** |
| --- | --- |
| omniroute api radar | Radar endpoints |
| get-api-radar-catalog | GET radar › catalog |
| get-api-radar-intel | GET radar › intel |
| post-api-radar-intel-sync | POST radar › intel › sync |
| delete-api-radar-local-model-state | DELETE radar › local model state |
| get-api-radar-local-model-state | GET radar › local model state |
| patch-api-radar-local-model-state | PATCH radar › local model state |
| put-api-radar-local-model-state | PUT radar › local model state |
| get-api-radar-offers | GET radar › offers |
| post-api-radar-offers-sync | POST radar › offers › sync |
| get-api-radar-promotions | GET radar › promotions |
| post-api-radar-promotions-sync | POST radar › promotions › sync |
| post-api-radar-promotions-id-feedback | Submit anonymous feedback on a promotion |
| get-api-radar-referrals | GET radar › referrals |
| get-api-radar-settings | GET radar › settings |
| post-api-radar-settings | POST radar › settings |
| delete-radar-star | Disconnect GitHub from Radar |
| start-radar-star | Start GitHub device authorization for Radar |
| poll-radar-star | Poll GitHub device authorization and check the repository star |
| recheck-radar-star | Recheck the repository star with the stored GitHub authorization |
| get-api-radar-status | GET radar › status |
| post-api-radar-sync | POST radar › sync |
| post-api-radar-sync-all | POST radar › sync all |

## omniroute api relay

| **Command** | **What it does** |
| --- | --- |
| omniroute api relay | Relay endpoints |
| get-api-relay-tokens | GET relay › tokens |
| post-api-relay-tokens | POST relay › tokens |
| delete-api-relay-tokens-id- | DELETE relay › tokens › \<id> |
| get-api-relay-tokens-id- | GET relay › tokens › \<id> |
| patch-api-relay-tokens-id- | PATCH relay › tokens › \<id> |

## omniroute api rerank

| **Command** | **What it does** |
| --- | --- |
| omniroute api rerank | Rerank endpoints |
| post-api-v1-rerank | Rerank documents |

## omniroute api resilience

| **Command** | **What it does** |
| --- | --- |
| omniroute api resilience | Resilience endpoints |
| delete-api-resilience-model-cooldowns | DELETE resilience › model cooldowns |
| get-api-resilience-model-cooldowns | GET resilience › model cooldowns |
| get-api-resilience-cooldowns | GET resilience › cooldowns |
| post-api-resilience-cooldowns | POST resilience › cooldowns |

## omniroute api responses

| **Command** | **What it does** |
| --- | --- |
| omniroute api responses | Responses endpoints |
| post-api-v1-responses | Create response (OpenAI Responses API) |

## omniroute api routing

| **Command** | **What it does** |
| --- | --- |
| omniroute api routing | Routing endpoints |
| get-api-routing-decisions-request-id- | GET routing › decisions › \<requestId> |

## omniroute api search

| **Command** | **What it does** |
| --- | --- |
| omniroute api search | Search endpoints |
| get-api-v1-search | List search providers |
| post-api-v1-search | Run a unified search |
| get-api-search-providers | GET search › providers |
| get-api-search-stats | GET search › stats |

## omniroute api services

| **Command** | **What it does** |
| --- | --- |
| omniroute api services | Services endpoints |
| get-api-services-9router-models | GET services › 9router › models |
| post-api-services-9router-provider-expose | POST services › 9router › provider expose |
| get-api-services-cliproxy-accounts | GET services › cliproxy › accounts |
| post-api-services-cliproxy-provider-expose | POST services › cliproxy › provider expose |

## omniroute api session-leases

| **Command** | **What it does** |
| --- | --- |
| omniroute api session-leases | Session Leases endpoints |
| post-api-v1-session-leases | Acquire, inspect, renew, or release an exclusive managed connection lease |

## omniroute api session-pools

| **Command** | **What it does** |
| --- | --- |
| omniroute api session-pools | Session pools endpoints |
| get-api-session-pools | GET session pools |
| get-api-session-pools-provider- | GET session pools › \<provider> |

## omniroute api settings

| **Command** | **What it does** |
| --- | --- |
| omniroute api settings | Settings endpoints |
| get-api-settings | Get application settings |
| patch-api-settings | Update settings |
| post-api-settings-purge-request-history | Clear request log history |
| get-api-settings-payload-rules | Get payload rules configuration |
| put-api-settings-payload-rules | Update payload rules configuration |
| get-api-settings-combo-defaults | Get combo default settings |
| get-api-settings-proxy | Get proxy settings |
| put-api-settings-proxy | Update proxy settings |
| post-api-settings-proxy-test | Test proxy connection |
| post-api-settings-require-login | Set the management password and/or toggle the login requirement |
| get-api-settings-ip-filter | Get IP filter configuration |
| put-api-settings-ip-filter | Update IP filter configuration |
| get-api-settings-pii | Get PII masking settings |
| put-api-settings-pii | Update PII masking settings |
| post-api-settings-pii-test | Test a custom PII pattern |
| get-api-settings-system-prompt | Get system prompt configuration |
| put-api-settings-system-prompt | Update system prompt configuration |
| get-api-settings-thinking-budget | Get thinking budget configuration |
| put-api-settings-thinking-budget | Update thinking budget configuration |
| get-api-settings-cli-versions | Get advertised CLI client versions |
| put-api-settings-cli-versions | Set advertised CLI client versions |
| get-api-rate-limit | Get rate limit configuration |
| post-api-rate-limit | Update rate limit configuration |
| get-api-settings-quota-store | Get current quota store driver settings |
| put-api-settings-quota-store | Update quota store driver settings |
| post-api-settings-purge-usage-history | Purge usage history |
| get-api-settings-authz-inventory | GET settings › authz inventory |
| get-api-settings-auto-disable-accounts | GET settings › auto disable accounts |
| put-api-settings-auto-disable-accounts | PUT settings › auto disable accounts |
| get-api-settings-background-degradation | GET settings › background degradation |
| post-api-settings-background-degradation | POST settings › background degradation |
| put-api-settings-background-degradation | PUT settings › background degradation |
| get-api-settings-cache-config | GET settings › cache config |
| put-api-settings-cache-config | PUT settings › cache config |
| delete-api-settings-cache-metrics | DELETE settings › cache metrics |
| get-api-settings-cache-metrics | GET settings › cache metrics |
| get-api-settings-cc-discovery-metrics | GET settings › cc discovery metrics |
| get-api-settings-compression-rules | GET settings › compression › rules |
| get-api-settings-compression-run-telemetry | GET settings › compression › run telemetry |
| get-api-settings-database | GET settings › database |
| patch-api-settings-database | PATCH settings › database |
| put-api-settings-database | PUT settings › database |
| post-api-settings-database-integrity-check | POST settings › database › integrity check |
| post-api-settings-database-refresh-stats | POST settings › database › refresh stats |
| get-api-settings-database-vacuum | GET settings › database › vacuum |
| post-api-settings-database-vacuum | POST settings › database › vacuum |
| get-api-settings-export-json | GET settings › export json |
| get-api-settings-favicon | GET settings › favicon |
| delete-api-settings-feature-flags | DELETE settings › feature flags |
| get-api-settings-feature-flags | GET settings › feature flags |
| put-api-settings-feature-flags | PUT settings › feature flags |
| delete-api-settings-free-proxies | DELETE settings › free proxies |
| get-api-settings-free-proxies | GET settings › free proxies |
| post-api-settings-free-proxies-id-add-to-pool | POST settings › free proxies › \<id> › add to pool |
| post-api-settings-free-proxies-bulk-add-to-pool | POST settings › free proxies › bulk add to pool |
| get-api-settings-free-proxies-stats | GET settings › free proxies › stats |
| post-api-settings-free-proxies-sync | POST settings › free proxies › sync |
| post-api-settings-import-json | POST settings › import json |
| delete-api-settings-lkgp-cache | DELETE settings › lkgp cache |
| delete-api-settings-local-corpus | DELETE settings › local corpus |
| get-api-settings-local-corpus | GET settings › local corpus |
| post-api-settings-local-corpus | POST settings › local corpus |
| get-api-settings-mitm | GET settings › mitm |
| post-api-settings-mitm | POST settings › mitm |
| put-api-settings-mitm | PUT settings › mitm |
| delete-api-settings-model-aliases | DELETE settings › model aliases |
| get-api-settings-model-aliases | GET settings › model aliases |
| post-api-settings-model-aliases | POST settings › model aliases |
| put-api-settings-model-aliases | PUT settings › model aliases |
| get-api-settings-models-dev | GET settings › models dev |
| post-api-settings-models-dev | POST settings › models dev |
| delete-api-settings-notion | DELETE settings › notion |
| get-api-settings-notion | GET settings › notion |
| post-api-settings-notion | POST settings › notion |
| delete-api-settings-obsidian | DELETE settings › obsidian |
| get-api-settings-obsidian | GET settings › obsidian |
| post-api-settings-obsidian | POST settings › obsidian |
| delete-api-settings-obsidian-webdav | DELETE settings › obsidian › webdav |
| get-api-settings-obsidian-webdav | GET settings › obsidian › webdav |
| post-api-settings-obsidian-webdav | POST settings › obsidian › webdav |
| delete-api-settings-oneproxy | DELETE settings › oneproxy |
| get-api-settings-oneproxy | GET settings › oneproxy |
| post-api-settings-oneproxy | POST settings › oneproxy |
| post-api-settings-oneproxy-rotate | POST settings › oneproxy › rotate |
| delete-api-settings-proxies | DELETE settings › proxies |
| get-api-settings-proxies | GET settings › proxies |
| patch-api-settings-proxies | PATCH settings › proxies |
| post-api-settings-proxies | POST settings › proxies |
| post-api-settings-proxies-id-repair-relay | Check the selected relay's local credential without changing storage |
| get-api-settings-proxies-assignments | GET settings › proxies › assignments |
| put-api-settings-proxies-assignments | PUT settings › proxies › assignments |
| post-api-settings-proxies-auto-test | POST settings › proxies › auto test |
| post-api-settings-proxies-batch-activate | POST settings › proxies › batch activate |
| post-api-settings-proxies-batch-delete | POST settings › proxies › batch delete |
| put-api-settings-proxies-bulk-assign | PUT settings › proxies › bulk assign |
| post-api-settings-proxies-bulk-import | POST settings › proxies › bulk import |
| get-api-settings-proxies-egress | GET settings › proxies › egress |
| post-api-settings-proxies-egress | POST settings › proxies › egress |
| get-api-settings-proxies-health | GET settings › proxies › health |
| post-api-settings-proxies-migrate | POST settings › proxies › migrate |
| delete-api-settings-proxies-pool | DELETE settings › proxies › pool |
| get-api-settings-proxies-pool | GET settings › proxies › pool |
| patch-api-settings-proxies-pool | PATCH settings › proxies › pool |
| put-api-settings-proxies-pool | PUT settings › proxies › pool |
| get-api-settings-proxies-pool-egress-observation | GET settings › proxies › pool › egress observation |
| post-api-settings-proxy-cloudflare-deploy | POST settings › proxy › cloudflare deploy |
| post-api-settings-proxy-deno-deploy | POST settings › proxy › deno deploy |
| post-api-settings-proxy-vercel-deploy | POST settings › proxy › vercel deploy |
| post-api-settings-purge-call-logs | POST settings › purge call logs |
| post-api-settings-purge-detailed-logs | POST settings › purge detailed logs |
| post-api-settings-purge-logs | POST settings › purge logs |
| post-api-settings-purge-quota-snapshots | POST settings › purge quota snapshots |
| get-api-settings-quota-state | GET settings › quota › state |
| post-api-settings-quota-state | POST settings › quota › state |
| get-api-settings-reasoning-routing-rules | GET settings › reasoning routing rules |
| post-api-settings-reasoning-routing-rules | POST settings › reasoning routing rules |
| delete-api-settings-reasoning-routing-rules-id- | DELETE settings › reasoning routing rules › \<id> |
| get-api-settings-reasoning-routing-rules-id- | GET settings › reasoning routing rules › \<id> |
| patch-api-settings-reasoning-routing-rules-id- | PATCH settings › reasoning routing rules › \<id> |
| post-api-settings-reasoning-routing-rules-simulate | POST settings › reasoning routing rules › simulate |
| get-api-settings-task-routing | GET settings › task routing |
| post-api-settings-task-routing | POST settings › task routing |
| put-api-settings-task-routing | PUT settings › task routing |
| get-api-settings-tier-config | GET settings › tier config |
| put-api-settings-tier-config | PUT settings › tier config |
| get-api-settings-transfer-catalog | GET settings › transfer › catalog |
| post-api-settings-transfer-export | POST settings › transfer › export |
| post-api-settings-transfer-preview | POST settings › transfer › preview |
| post-api-settings-transfer-import | POST settings › transfer › import |

## omniroute api skills

| **Command** | **What it does** |
| --- | --- |
| omniroute api skills | Skills endpoints |
| get-api-skills | GET skills |
| delete-api-skills-id- | DELETE skills › \<id> |
| put-api-skills-id- | PUT skills › \<id> |
| post-api-skills-collect-chaos | POST skills › collect › chaos |
| get-api-skills-collect-detect | GET skills › collect › detect |
| post-api-skills-collect-install | POST skills › collect › install |
| get-api-skills-executions | GET skills › executions |
| post-api-skills-executions | POST skills › executions |
| post-api-skills-install | POST skills › install |
| get-api-skills-marketplace | GET skills › marketplace |
| post-api-skills-marketplace-install | POST skills › marketplace › install |
| get-api-skills-skillssh | GET skills › skillssh |
| post-api-skills-skillssh-install | POST skills › skillssh › install |

## omniroute api sync

| **Command** | **What it does** |
| --- | --- |
| omniroute api sync | Sync endpoints |
| get-api-sync-bundle | GET sync › bundle |
| get-api-sync-tokens | GET sync › tokens |
| post-api-sync-tokens | POST sync › tokens |
| delete-api-sync-tokens-id- | DELETE sync › tokens › \<id> |

## omniroute api synced-available-models

| **Command** | **What it does** |
| --- | --- |
| omniroute api synced-available-models | Synced available models endpoints |
| get-api-synced-available-models | GET synced available models |

## omniroute api system

| **Command** | **What it does** |
| --- | --- |
| omniroute api system | System endpoints |
| get-api-v1 | API v1 root endpoint |
| get-api-tags | List Ollama-compatible model tags (legacy) |
| post-api-auth-login | Authenticate user |
| post-api-auth-mfa-verify | Complete a two-factor sign-in |
| get-api-auth-mfa-status | Two-factor authentication status |
| post-api-auth-mfa-setup | Start two-factor enrollment |
| post-api-auth-mfa-enable | Finish two-factor enrollment |
| post-api-auth-mfa-disable | Turn two-factor authentication off |
| post-api-auth-logout | Log out |
| get-api-auth-oidc-login | Start OIDC login for the dashboard admin gate |
| get-api-auth-oidc-callback | Complete OIDC login for the dashboard admin gate |
| get-api-init | Initialize application |
| post-api-restart | Restart the application |
| post-api-shutdown | Shutdown the application |
| get-api-db-backups | List database backups |
| post-api-db-backups | Restore a database backup by id |
| patch-api-db-backups | Save database backup retention settings |
| get-api-storage-health | Check storage health |
| post-api-sync-cloud | Sync with cloud |
| post-api-sync-initialize | Initialize cloud sync |
| get-api-jobs | List registered background jobs |
| post-api-jobs-id-enable | Enable a background job |
| post-api-jobs-id-disable | Disable a background job |
| post-api-jobs-id-run-now | Trigger a background job |
| get-api-jobs-id-runs | Read background-job run history |
| get-api-log-export-types | List log-export destination types |
| get-api-log-export-destinations | List log-export destinations |
| post-api-log-export-destinations | Create a log-export destination |
| get-api-log-export-destinations-id- | Read one log-export destination |
| put-api-log-export-destinations-id- | Update a log-export destination |
| delete-api-log-export-destinations-id- | Delete a log-export destination |
| post-api-log-export-destinations-id-test | Test a log-export destination |
| post-api-log-export-destinations-id-run | Run a log-export destination now |
| get-api-log-export-status | Log-export scheduler status |
| get-api-resilience | Get resilience configuration |
| patch-api-resilience | Update resilience configuration |
| get-api-resilience-connections | Inspect connection resilience state |
| post-api-telegram-update | Receive Telegram updates or Mini App messages |
| post-api-resilience-reset | Reset circuit breakers |
| get-api-health | Liveness probe |
| get-api-monitoring-health | System health check |
| get-api-monitoring-model-health | Get per-model health states |
| get-api-monitoring-compression | Get compression result-memo statistics |
| get-api-rate-limits | Get per-account rate limit status |
| post-api-rate-limits | Toggle rate limit protection for a connection |
| get-api-sessions | Get active sessions |
| get-api-cache | Get cache statistics |
| delete-api-cache | Clear all caches |
| get-api-modality-bridge-stats | Get Modality Bridge telemetry |
| get-api-modality-bridge-video-runtime | Get Video Bridge runtime status |
| post-api-modality-bridge-video-extract | Extract bounded Video Bridge frames through the internal broker |
| get-api-modality-bridge-video-drilldown | Read a bounded Video Bridge drill-down slice |
| post-api-modality-bridge-video-drilldown | Store a bounded Video Bridge drill-down result |
| delete-api-modality-bridge-video-drilldown | Delete a Video Bridge drill-down session |
| get-api-cache-stats | Get detailed cache statistics |
| delete-api-cache-stats | Clear cache statistics |
| get-api-evals | List eval suites |
| post-api-evals | Run evaluation |
| get-api-evals-suite-id- | Get eval suite details |
| get-api-policies | List routing policies |
| post-api-policies | Create routing policy |
| delete-api-policies | Delete routing policy |
| get-api-compliance-audit-log | Get compliance audit log |
| get-api-openapi-spec | Get OpenAPI specification catalog |
| post-api-openapi-try | Proxy an API Explorer request to an OmniRoute endpoint |
| get-api-system-env-repair | GET system › env › repair |
| post-api-system-env-repair | POST system › env › repair |
| get-api-system-metrics | Host and OmniRoute process CPU and memory |
| get-api-system-version | GET system › version |
| post-api-system-version | POST system › version |
| get-api-v1-video-bridge-drilldown | Read authenticated tenant-bound video frame variants |
| delete-api-v1-video-bridge-drilldown | Delete an authenticated owner's video drill-down handle |

## omniroute api teams

| **Command** | **What it does** |
| --- | --- |
| omniroute api teams | Teams endpoints |
| get-api-teams | List billing Teams |
| post-api-teams | Create a billing Team with an optional soft shared budget |
| get-api-teams-id- | Get a billing Team and its active API-key assignments |
| patch-api-teams-id- | Update a billing Team |
| delete-api-teams-id- | Archive a billing Team and close its active key assignments |
| get-api-teams-id-members | List active API-key billing assignments |
| put-api-teams-id-members | Assign an API key to this billing Team |
| delete-api-teams-id-members | Close an API-key billing assignment |
| get-api-teams-id-usage | Get immutable Team usage attribution with per-key drill-down |

## omniroute api telemetry

| **Command** | **What it does** |
| --- | --- |
| omniroute api telemetry | Telemetry endpoints |
| get-api-telemetry-summary | Get telemetry summary |
| get-api-token-health | Get token health status |
| get-api-v1-explain-routing | Routing explainability snapshot |

## omniroute api tools

| **Command** | **What it does** |
| --- | --- |
| omniroute api tools | Tools endpoints |
| get-api-tools-agent-bridge-agents-id- | GET tools › agent bridge › agents › \<id> |
| patch-api-tools-agent-bridge-agents-id- | PATCH tools › agent bridge › agents › \<id> |
| get-api-tools-agent-bridge-agents-id-detect | GET tools › agent bridge › agents › \<id> › detect |
| get-api-tools-agent-bridge-agents-id-detected-models | GET tools › agent bridge › agents › \<id> › detected models |
| get-api-tools-agent-bridge-cert-download | GET tools › agent bridge › cert › download |
| post-api-tools-agent-bridge-cert-regenerate | POST tools › agent bridge › cert › regenerate |
| get-api-tools-agent-bridge-config | GET tools › agent bridge › config |
| post-api-tools-agent-bridge-config | POST tools › agent bridge › config |
| get-api-tools-agent-bridge-diagnose | GET tools › agent bridge › diagnose |
| post-api-tools-agent-bridge-repair | POST tools › agent bridge › repair |
| delete-api-tools-agent-bridge-tproxy | DELETE tools › agent bridge › tproxy |
| get-api-tools-agent-bridge-tproxy | GET tools › agent bridge › tproxy |
| post-api-tools-agent-bridge-tproxy | POST tools › agent bridge › tproxy |
| post-api-tools-agent-bridge-upstream-ca-test | POST tools › agent bridge › upstream ca › test |
| post-api-tools-traffic-inspector-sessions-id-requests | POST tools › traffic inspector › sessions › \<id> › requests |

## omniroute api traffic-inspector

| **Command** | **What it does** |
| --- | --- |
| omniroute api traffic-inspector | Traffic Inspector endpoints |
| get-api-tools-traffic-inspector-requests | List intercepted requests (filterable) |
| delete-api-tools-traffic-inspector-requests | Clear the in-memory traffic buffer |
| get-api-tools-traffic-inspector-requests-id- | Get a single intercepted request by ID |
| post-api-tools-traffic-inspector-requests-id-replay | Replay a captured request through OmniRoute router |
| put-api-tools-traffic-inspector-requests-id-annotation | Save or update annotation on a request |
| get-api-tools-traffic-inspector-ws | Live WebSocket stream of intercepted requests |
| get-api-tools-traffic-inspector-export-har | Export current filtered request list as HAR 1.2 |
| get-api-tools-traffic-inspector-hosts | List custom capture hosts |
| post-api-tools-traffic-inspector-hosts | Add a custom capture host (edits /etc/hosts) |
| delete-api-tools-traffic-inspector-hosts-host- | Remove a custom capture host |
| patch-api-tools-traffic-inspector-hosts-host- | Toggle enabled state of a custom host |
| get-api-tools-traffic-inspector-capture-modes | Get state of all 4 capture modes |
| post-api-tools-traffic-inspector-capture-modes-http-proxy | Start or stop the HTTP\_PROXY listener (port 8080) |
| post-api-tools-traffic-inspector-capture-modes-system-proxy | Apply or revert system-wide proxy settings |
| get-api-tools-traffic-inspector-sessions | List all saved recording sessions |
| post-api-tools-traffic-inspector-sessions | Start a new recording session |
| get-api-tools-traffic-inspector-sessions-id- | Get session snapshot (all captured requests) |
| patch-api-tools-traffic-inspector-sessions-id- | Stop or rename a recording session |
| delete-api-tools-traffic-inspector-sessions-id- | Delete a recording session |
| get-api-tools-traffic-inspector-sessions-id-export-har | Export a recorded session as HAR 1.2 |
| post-api-tools-traffic-inspector-internal-ingest | Internal ingest endpoint for server.cjs passthrough path |

## omniroute api translator

| **Command** | **What it does** |
| --- | --- |
| omniroute api translator | Translator endpoints |
| post-api-translator-detect | Detect request format |
| post-api-translator-translate | Translate between formats |
| post-api-translator-send | Send translated request to provider |
| get-api-translator-history | Get translation history |
| post-api-translator-transform-stream | POST translator › transform stream |

## omniroute api tunnels

| **Command** | **What it does** |
| --- | --- |
| omniroute api tunnels | Tunnels endpoints |
| get-api-tunnels-cloudflared | GET tunnels › cloudflared |
| post-api-tunnels-cloudflared | POST tunnels › cloudflared |
| get-api-tunnels-ngrok | GET tunnels › ngrok |
| post-api-tunnels-ngrok | POST tunnels › ngrok |
| get-api-tunnels-tailscale | GET tunnels › tailscale |
| get-api-tunnels-tailscale-check | GET tunnels › tailscale › check |
| post-api-tunnels-tailscale-disable | POST tunnels › tailscale › disable |
| post-api-tunnels-tailscale-enable | POST tunnels › tailscale › enable |
| post-api-tunnels-tailscale-install | POST tunnels › tailscale › install |
| post-api-tunnels-tailscale-login | POST tunnels › tailscale › login |
| post-api-tunnels-tailscale-start-daemon | POST tunnels › tailscale › start daemon |

## omniroute api upstream-proxy

| **Command** | **What it does** |
| --- | --- |
| omniroute api upstream-proxy | Upstream proxy endpoints |
| delete-api-upstream-proxy-provider-id- | DELETE upstream proxy › \<providerId> |
| get-api-upstream-proxy-provider-id- | GET upstream proxy › \<providerId> |
| put-api-upstream-proxy-provider-id- | PUT upstream proxy › \<providerId> |

## omniroute api usage

| **Command** | **What it does** |
| --- | --- |
| omniroute api usage | Usage endpoints |
| get-api-usage-analytics | Get usage analytics |
| get-api-usage-call-logs | Get call logs |
| get-api-usage-call-logs-filters | Get call log filter options |
| get-api-usage-call-logs-id- | Get a specific call log |
| get-api-usage-connection-id- | Get usage for a specific connection |
| get-api-v0-management-auth-files | CLIProxyAPI-compatible OAuth account list |
| post-api-v0-management-api-call | CLIProxyAPI-compatible upstream usage call |
| post-api-v0-management-reset-quota | CLIProxyAPI-compatible cooldown reset |
| get-api-usage-history | Get usage history |
| get-api-usage-logs | Get usage logs |
| get-api-usage-proxy-logs | Get proxy logs |
| get-api-usage-request-logs | Get request logs |
| get-api-usage-reprice | Get the repricing job cursor |
| post-api-usage-reprice | Run the repricing job |
| get-api-usage-budget | Get usage budget status |
| post-api-usage-budget | Configure usage budget |
| get-api-usage-cache-health | Get prompt-cache health summary |
| get-api-usage-model-latency-stats | Get per-model/provider latency statistics |
| get-api-usage-budget-bulk | GET usage › budget › bulk |
| get-api-usage-codex-reset-credit | GET usage › codex reset credit |
| post-api-usage-codex-reset-credit | POST usage › codex reset credit |
| get-api-usage-combo-forecast | GET usage › combo forecast |
| get-api-usage-combo-health | GET usage › combo health |
| get-api-usage-combo-health-autopilot | GET usage › combo health autopilot |
| get-api-usage-combo-health-dashboard | GET usage › combo health dashboard |
| get-api-usage-combo-scoring-inspector | GET usage › combo scoring inspector |
| get-api-usage-combo-trace-id- | GET usage › combo trace › \<id> |
| get-api-usage-om-usage | GET usage › om usage |
| get-api-usage-provider-limits | GET usage › provider limits |
| post-api-usage-provider-limits | POST usage › provider limits |
| get-api-usage-provider-window-costs | GET usage › provider window costs |
| get-api-usage-quota | GET usage › quota |
| get-api-usage-requests-by-provider-date | GET usage › requests by provider date |
| get-api-usage-route-explain-id- | GET usage › route explain › \<id> |
| delete-api-usage-token-limits | DELETE usage › token limits |
| get-api-usage-token-limits | GET usage › token limits |
| post-api-usage-token-limits | POST usage › token limits |
| get-api-usage-utilization | GET usage › utilization |

## omniroute api v1-accounts

| **Command** | **What it does** |
| --- | --- |
| omniroute api v1-accounts | V1 Accounts endpoints |
| get-api-v1-accounts-id-limits | GET accounts › \<id> › limits |
| put-api-v1-accounts-id-limits | PUT accounts › \<id> › limits |

## omniroute api v1-agents

| **Command** | **What it does** |
| --- | --- |
| omniroute api v1-agents | V1 Agents endpoints |
| get-api-v1-agents-credentials | GET agents › credentials |
| post-api-v1-agents-credentials | POST agents › credentials |
| get-api-v1-agents-health | GET agents › health |
| delete-api-v1-agents-tasks | DELETE agents › tasks |
| get-api-v1-agents-tasks | GET agents › tasks |
| post-api-v1-agents-tasks | POST agents › tasks |
| delete-api-v1-agents-tasks-id- | DELETE agents › tasks › \<id> |
| get-api-v1-agents-tasks-id- | GET agents › tasks › \<id> |
| post-api-v1-agents-tasks-id- | POST agents › tasks › \<id> |

## omniroute api v1-antigravity

| **Command** | **What it does** |
| --- | --- |
| omniroute api v1-antigravity | V1 Antigravity endpoints |
| post-api-v1-antigravity | POST antigravity |

## omniroute api v1-auto-combo

| **Command** | **What it does** |
| --- | --- |
| omniroute api v1-auto-combo | V1 Auto-combo endpoints |
| get-api-v1-auto-combo-channel-candidates | GET auto combo › \<channel> › candidates |

## omniroute api v1-batches

| **Command** | **What it does** |
| --- | --- |
| omniroute api v1-batches | V1 Batches endpoints |
| get-api-v1-batches | GET batches |
| post-api-v1-batches | POST batches |
| delete-api-v1-batches-id- | DELETE batches › \<id> |
| get-api-v1-batches-id- | GET batches › \<id> |
| post-api-v1-batches-id-cancel | POST batches › \<id> › cancel |
| delete-api-v1-batches-delete-completed | DELETE batches › delete completed |

## omniroute api v1-classify

| **Command** | **What it does** |
| --- | --- |
| omniroute api v1-classify | V1 Classify endpoints |
| post-api-v1-classify | POST classify |

## omniroute api v1-combos

| **Command** | **What it does** |
| --- | --- |
| omniroute api v1-combos | V1 Combos endpoints |
| get-api-v1-combos | GET combos |

## omniroute api v1-completions

| **Command** | **What it does** |
| --- | --- |
| omniroute api v1-completions | V1 Completions endpoints |
| post-api-v1-completions | POST completions |

## omniroute api v1-files

| **Command** | **What it does** |
| --- | --- |
| omniroute api v1-files | V1 Files endpoints |
| get-api-v1-files | GET files |
| post-api-v1-files | POST files |
| delete-api-v1-files-id- | DELETE files › \<id> |
| get-api-v1-files-id- | GET files › \<id> |
| get-api-v1-files-id-content | GET files › \<id> › content |

## omniroute api v1-images

| **Command** | **What it does** |
| --- | --- |
| omniroute api v1-images | V1 Images endpoints |
| post-api-v1-images-edits | POST images › edits |
| get-api-v1-images-upscale | GET images › upscale |
| post-api-v1-images-upscale | POST images › upscale |

## omniroute api v1-issues

| **Command** | **What it does** |
| --- | --- |
| omniroute api v1-issues | V1 Issues endpoints |
| post-api-v1-issues-report | POST issues › report |

## omniroute api v1-management

| **Command** | **What it does** |
| --- | --- |
| omniroute api v1-management | V1 Management endpoints |
| delete-api-v1-management-proxies | DELETE management › proxies |
| get-api-v1-management-proxies | GET management › proxies |
| patch-api-v1-management-proxies | PATCH management › proxies |
| post-api-v1-management-proxies | POST management › proxies |
| get-api-v1-management-proxies-assignments | GET management › proxies › assignments |
| put-api-v1-management-proxies-assignments | PUT management › proxies › assignments |
| put-api-v1-management-proxies-bulk-assign | PUT management › proxies › bulk assign |
| get-api-v1-management-proxies-health | GET management › proxies › health |

## omniroute api v1-me

| **Command** | **What it does** |
| --- | --- |
| omniroute api v1-me | V1 Me endpoints |
| get-api-v1-me-status | GET me › status |
| get-api-v1-me-quota-provider- | GET me › quota |
| patch-api-v1-me-quota-provider- | PATCH me › quota |
| get-api-v1-me-sessions | GET me › sessions |
| get-api-v1-me-sessions-id- | GET me › sessions › \<id> |
| get-api-v1-me-usage | GET me › usage |
| get-api-v1-me-sessions-id-messages | GET me › sessions › \<id> › messages |

## omniroute api v1-media

| **Command** | **What it does** |
| --- | --- |
| omniroute api v1-media | V1 Media endpoints |
| get-api-v1-media-id- | GET media › \<id> |

## omniroute api v1-models

| **Command** | **What it does** |
| --- | --- |
| omniroute api v1-models | V1 Models endpoints |
| get-api-v1-models-model- | GET models › \<model> |

## omniroute api v1-muse-code

| **Command** | **What it does** |
| --- | --- |
| omniroute api v1-muse-code | V1 Muse-code endpoints |
| get-api-v1-muse-code-models | GET muse code › models |

## omniroute api v1-music

| **Command** | **What it does** |
| --- | --- |
| omniroute api v1-music | V1 Music endpoints |
| get-api-v1-music-generations | GET music › generations |
| post-api-v1-music-generations | POST music › generations |

## omniroute api v1-omniroutecatchall

| **Command** | **What it does** |
| --- | --- |
| omniroute api v1-omniroutecatchall | V1 OmnirouteCatchAll endpoints |
| delete-api-v1-omniroute-catch-all- | DELETE \<omnirouteCatchAll> |
| get-api-v1-omniroute-catch-all- | GET \<omnirouteCatchAll> |
| patch-api-v1-omniroute-catch-all- | PATCH \<omnirouteCatchAll> |
| post-api-v1-omniroute-catch-all- | POST \<omnirouteCatchAll> |
| put-api-v1-omniroute-catch-all- | PUT \<omnirouteCatchAll> |

## omniroute api v1-providers

| **Command** | **What it does** |
| --- | --- |
| omniroute api v1-providers | V1 Providers endpoints |
| get-api-v1-providers-provider-limits | GET providers › \<provider> › limits |
| put-api-v1-providers-provider-limits | PUT providers › \<provider> › limits |

## omniroute api v1-quota-recoveries

| **Command** | **What it does** |
| --- | --- |
| omniroute api v1-quota-recoveries | V1 Quota Recoveries endpoints |
| get-api-v1-quota-recoveries-id- | Poll a quota recovery ticket |
| delete-api-v1-quota-recoveries-id- | Cancel a quota recovery ticket |

## omniroute api v1-quotas

| **Command** | **What it does** |
| --- | --- |
| omniroute api v1-quotas | V1 Quotas endpoints |
| get-api-v1-quotas-check | GET quotas › check |

## omniroute api v1-registered-keys

| **Command** | **What it does** |
| --- | --- |
| omniroute api v1-registered-keys | V1 Registered-keys endpoints |
| get-api-v1-registered-keys | GET registered keys |
| post-api-v1-registered-keys | POST registered keys |
| delete-api-v1-registered-keys-id- | DELETE registered keys › \<id> |
| get-api-v1-registered-keys-id- | GET registered keys › \<id> |
| post-api-v1-registered-keys-id-revoke | POST registered keys › \<id> › revoke |

## omniroute api v1-relay

| **Command** | **What it does** |
| --- | --- |
| omniroute api v1-relay | V1 Relay endpoints |
| post-api-v1-relay-chat-completions | POST relay › chat › completions |
| post-api-v1-relay-chat-completions-bifrost | POST relay › chat › completions › bifrost |

## omniroute api v1-responses

| **Command** | **What it does** |
| --- | --- |
| omniroute api v1-responses | V1 Responses endpoints |
| post-api-v1-responses-path- | POST responses › \<path> |

## omniroute api v1-search

| **Command** | **What it does** |
| --- | --- |
| omniroute api v1-search | V1 Search endpoints |
| get-api-v1-search-analytics | GET search › analytics |

## omniroute api v1-segment

| **Command** | **What it does** |
| --- | --- |
| omniroute api v1-segment | V1 Segment endpoints |
| post-api-v1-segment | POST segment |

## omniroute api v1-videos

| **Command** | **What it does** |
| --- | --- |
| omniroute api v1-videos | V1 Videos endpoints |
| get-api-v1-videos-generations | GET videos › generations |
| post-api-v1-videos-generations | POST videos › generations |

## omniroute api v1-vscode

| **Command** | **What it does** |
| --- | --- |
| omniroute api v1-vscode | V1 Vscode endpoints |
| get-api-v1-vscode-token- | GET vscode › \<token> |
| post-api-v1-vscode-token-api-chat | POST vscode › \<token> › api › chat |
| post-api-v1-vscode-token-api-show | POST vscode › \<token> › api › show |
| get-api-v1-vscode-token-api-tags | GET vscode › \<token> › api › tags |
| get-api-v1-vscode-token-api-version | GET vscode › \<token> › api › version |
| post-api-v1-vscode-token-chat-completions | POST vscode › \<token> › chat › completions |
| get-api-v1-vscode-token-combos | GET vscode › \<token> › combos |
| get-api-v1-vscode-token-models | GET vscode › \<token> › models |
| post-api-v1-vscode-token-responses | POST vscode › \<token> › responses |
| post-api-v1-vscode-token-v1-chat-completions | POST vscode › \<token> › v1 › chat › completions |
| get-api-v1-vscode-token-v1-models | GET vscode › \<token> › v1 › models |
| get-api-v1-vscode-combos-token- | List the VS Code combo catalog |
| get-api-v1-vscode-combos-token-api-version | Read the Ollama compatibility version for the combo endpoint |
| get-api-v1-vscode-combos-token-api-tags | List the combo catalog in Ollama format |
| post-api-v1-vscode-combos-token-api-show | Describe one combo in Ollama format |
| get-api-v1-vscode-raw-token- | GET vscode › raw › \<token> |
| post-api-v1-vscode-raw-token-api-chat | POST vscode › raw › \<token> › api › chat |
| post-api-v1-vscode-raw-token-api-show | POST vscode › raw › \<token> › api › show |
| get-api-v1-vscode-raw-token-api-tags | GET vscode › raw › \<token> › api › tags |
| get-api-v1-vscode-raw-token-api-version | GET vscode › raw › \<token> › api › version |
| post-api-v1-vscode-raw-token-chat-completions | POST vscode › raw › \<token> › chat › completions |
| get-api-v1-vscode-raw-token-combos | GET vscode › raw › \<token> › combos |
| get-api-v1-vscode-raw-token-models | GET vscode › raw › \<token> › models |
| post-api-v1-vscode-raw-token-responses | POST vscode › raw › \<token> › responses |
| post-api-v1-vscode-raw-token-v1-chat-completions | POST vscode › raw › \<token> › v1 › chat › completions |
| get-api-v1-vscode-raw-token-v1-models | GET vscode › raw › \<token> › v1 › models |

## omniroute api v1-web

| **Command** | **What it does** |
| --- | --- |
| omniroute api v1-web | V1 Web endpoints |
| post-api-v1-web-fetch | POST web › fetch |

## omniroute api version-manager

| **Command** | **What it does** |
| --- | --- |
| omniroute api version-manager | Version manager endpoints |
| get-api-version-manager-check-update | GET version manager › check update |
| post-api-version-manager-install | POST version manager › install |
| post-api-version-manager-restart | POST version manager › restart |
| post-api-version-manager-start | POST version manager › start |
| get-api-version-manager-status | GET version manager › status |
| post-api-version-manager-stop | POST version manager › stop |

## omniroute api vnc-session

| **Command** | **What it does** |
| --- | --- |
| omniroute api vnc-session | Vnc session endpoints |
| get-api-vnc-session | GET vnc session |
| delete-api-vnc-session-params- | DELETE vnc session › \<params> |
| get-api-vnc-session-params- | GET vnc session › \<params> |
| post-api-vnc-session-params- | POST vnc session › \<params> |

## omniroute api webhooks

| **Command** | **What it does** |
| --- | --- |
| omniroute api webhooks | Webhooks endpoints |
| get-api-webhooks | GET webhooks |
| post-api-webhooks | POST webhooks |
| delete-api-webhooks-id- | DELETE webhooks › \<id> |
| get-api-webhooks-id- | GET webhooks › \<id> |
| put-api-webhooks-id- | PUT webhooks › \<id> |
| get-api-webhooks-id-deliveries | GET webhooks › \<id> › deliveries |
| post-api-webhooks-id-test | POST webhooks › \<id> › test |
| post-api-webhooks-validate-url | POST webhooks › validate url |
