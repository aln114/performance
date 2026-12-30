"""One prompt in, one answer out, using graphify, agent-skills, ponytail, OmniRoute and Paperclip.

Run Ask.bat, or: python ask.py "your prompt"      Check itself: python ask.py --selftest
"""
import datetime
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request
import webbrowser
from http.client import HTTPException
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
PLUGINS = Path.home() / ".claude/plugins/cache"
OMNI = "http://127.0.0.1:20128"
PAPERCLIP = "http://127.0.0.1:3100"
BASE_MODEL, LOCAL_MODEL = "qwen3.5:4b", "one-prompt"
# Only the AI on this PC, so it can never cost money. Never "auto": it can pick online providers.

# (skill, clear words, everyday words). First match wins, so specific jobs come before general ones.
# Everyday words, as in "how do metals react", count only when the prompt is about code.
SKILLS = [
    ("debugging-and-error-recovery", r"debug|traceback|not working", r"error|bug|fix|crash\w*|broken|exception"),
    ("security-and-hardening", r"vulnerab\w*", r"security|secure|hack\w*"),
    ("performance-optimization", r"optimi[sz]e", r"slow|faster|speed up|performance"),
    ("code-simplification", r"refactor", r"simplify|clean ?up"),
    ("code-review-and-quality", r"code review", r"review\w*"),
    ("test-driven-development", r"pytest|junit", r"unit tests?|tests? for"),
    ("documentation-and-adrs", r"readme|document this", r"documentation"),
    ("frontend-ui-engineering", r"website|web ?page|landing page|html|css|frontend", r"react|ui|button|form|page"),
    ("api-and-interface-design", r"api|endpoint|backend", r"server"),
    ("planning-and-task-breakdown", r"plan|roadmap|break down|steps to build", None),
    ("idea-refine", r"ideas?|brainstorm", None),
    ("incremental-implementation", r"app|javascript|sql",
     r"algorithm|code|program|script|function|game|calculator|python|java"),
]
ABOUT_CODE = re.compile(
    r"\b(?:(?:my|this|the|source) (?:code|script)|my (?:program|function)|app|software|website|web ?page|login|html|css|"
    r"\w{3,}error|error (?:in|on) line|(?:fix|solve) (?:the|this|my|an) (?:error|bug)|javascript|sql|api|"
    r"(?:java|python|react|c\+\+) (?:code|program|script|function|class|game|app|project)|in python|"
    # "make a small game", but not "write an essay on the game of cricket"
    r"(?:make|build|create|write|develop|design|add|code)(?:\W+(?!(?:about|on|essay|letter|paragraph|story|speech|notes|"
    r"poem)\b)\w+){0,4}\W+(?:code|program|script|function|game|calculator|button|form|server|ui))\b", re.I)
SKIP_FOLDERS = {"node_modules", "venv", "__pycache__", "dist", "build", "target", "bin", "obj"}
CODE_ENDINGS = set(".py .js .jsx .ts .tsx .html .css .java .kt .c .h .cpp .cs .go .rs .php .rb .sql .sh .bat .ps1".split())
NOT_CODE = {"planning-and-task-breakdown", "idea-refine"}


def say(tool, text):
    print(f"  [{tool}] {text}", flush=True)


def run(args, timeout=60, **kw):
    """Run a command quietly. Returns (exit code, output); a missing program is code 127."""
    try:
        r = subprocess.run(args, capture_output=True, text=True, encoding="utf-8", errors="replace",
                           stdin=subprocess.DEVNULL, timeout=timeout, **kw)
        return r.returncode, r.stdout + r.stderr
    except FileNotFoundError:
        return 127, f"{args[0]} is not installed"
    except subprocess.TimeoutExpired:
        return 124, f"{args[0]} took too long"


def http(url, body=None, timeout=5):
    data = None if body is None else json.dumps(body).encode()
    req = urllib.request.Request(url, data, {"Content-Type": "application/json"})
    return urllib.request.urlopen(req, timeout=timeout)


def get_json(url):
    try:
        with http(url) as r:
            return json.load(r)
    except (OSError, ValueError):
        return None


# ---------- what goes into the prompt ----------

def find_path(prompt):
    """The first real folder or file named in the prompt. Paths may contain spaces."""
    for m in re.finditer(r"[A-Za-z]:[\\/]", prompt):
        words = re.split(r'["\n]', prompt[m.start():])[0].split(" ")
        for n in range(len(words), 0, -1):
            p = Path(" ".join(words[:n]).rstrip(" .,;:?!'"))
            if p.exists():
                return p
    return None


def pick_skill(prompt, has_path=False):
    about_code = has_path or ABOUT_CODE.search(prompt)
    for name, clear, everyday in SKILLS:
        words = f"{clear}|{everyday}" if about_code and everyday else clear
        if re.search(rf"\b(?:{words})\b", prompt, re.I):
            return name
    return None


def newest(pattern):
    """Plugin folders carry a version number, so take the latest one."""
    return max(PLUGINS.glob(pattern), key=lambda p: p.stat().st_mtime, default=None)


def code_files(folder):
    """The folder's own code files, smallest first, for when no word in the prompt matches the code."""
    found = []
    for root, dirs, names in os.walk(folder):
        dirs[:] = [d for d in dirs if not d.startswith(".") and d not in SKIP_FOLDERS]
        found += [Path(root, n) for n in names if Path(n).suffix.lower() in CODE_ENDINGS]
    return sorted((f for f in found if f.stat().st_size), key=lambda f: f.stat().st_size)


def ask_graphify(path, prompt, limit):
    """Map the folder, then return the parts of the code that match the prompt."""
    folder = path if path.is_dir() else path.parent
    if folder == Path(folder.anchor) or folder == Path.home():
        say("graphify", "skipped: that folder is too big, name one project folder")
        return ""
    files = [path] if path.is_file() else []
    out = HERE / "graphs" / f"{folder.name}-{hashlib.sha1(str(folder).lower().encode()).hexdigest()[:8]}"
    # GRAPHIFY_OUT keeps the map here, so nothing is written into the user's project.
    code, text = run(["graphify", "update", "."], 180, cwd=folder, env={**os.environ, "GRAPHIFY_OUT": str(out)})
    graph = ""
    if code:
        say("graphify", f"could not map the folder: {text.strip()[-200:]}")
    else:
        code, graph = run(["graphify", "query", prompt.replace(str(path), " "), "--graph", str(out / "graph.json")])
        if code:
            graph = (out / "GRAPH_REPORT.md").read_text("utf-8", "replace")[:3000]
        for name in dict.fromkeys(re.findall(r"\[src=(.+?) loc=", graph)):
            files.append(folder / name)
    if not any(f.is_file() for f in files):
        files = code_files(folder)
    context, used = f"Code map from graphify:\n{graph[:4000]}\n", []
    for f in dict.fromkeys(files):
        # Whole files only: half a file makes the AI guess the rest.
        if f.is_file() and f.stat().st_size <= limit - len(context):
            name = f.relative_to(folder).as_posix()  # with its folder, so two util.py files stay apart
            context += f"\nFile {name}:\n```\n{f.read_text('utf-8', 'replace')}\n```\n"
            used.append(name)
    say("graphify", f"mapped {folder.name}, reading: {', '.join(used) or 'no files small enough'}")
    return context


def build(prompt, limit):
    """Put the prompt together. Returns (instructions, message)."""
    rules, message = ["Answer in simple words that a beginner can follow."], prompt
    path = find_path(prompt)
    skill = pick_skill(prompt, bool(path))
    if path:
        message = f"{prompt}\n\n{ask_graphify(path, prompt, limit)}"
    else:
        say("graphify", "not needed: no folder in your prompt")
    if skill:
        f = newest(f"addy-agent-skills/agent-skills/*/skills/{skill}/SKILL.md")
        if f:
            rules.append(f"Follow this way of working:\n{f.read_text('utf-8')[:limit // 2]}")
            say("agent-skills", f"using {skill}")
        else:
            say("agent-skills", "not found on this PC, going on without it")
    else:
        say("agent-skills", "not needed: no skill fits this prompt")
    if path or (skill and skill not in NOT_CODE):
        f = newest("ponytail/ponytail/*/AGENTS.md")
        if f:
            rules.append(f.read_text("utf-8"))
            say("ponytail", "on: asking for the smallest code that works")
        else:
            say("ponytail", "not found on this PC, going on without it")
        rules.append("You cannot run commands or open files, so do not claim that you did. Do the task now, do not "
                     "ask questions first. Write every file in full. Put a line `FILE: name.ext` right before each "
                     "file's code block. Use plain, simple code: no classes or wrappers unless they are needed.")
    else:
        say("ponytail", "not needed: this is not a coding prompt")
    return "\n\n".join(rules), message


# ---------- the AI ----------

def start_omniroute():
    if get_json(OMNI + "/v1/models"):
        return True
    say("omniroute", "starting, this can take a minute...")
    os.environ["OMNIROUTE_EMERGENCY_FALLBACK"] = "false"  # it is on by default and resends failed prompts to NVIDIA
    os.environ["OMNIROUTE_FETCH_START_TIMEOUT_CAP_MS"] = "600000"  # a busy PC can need over its usual 110 seconds
    code, text = run(["cmd", "/c", "omniroute.cmd", "serve", "--daemon", "--no-open"], 90)
    for _ in range(30):
        if get_json(OMNI + "/v1/models"):
            return True
        time.sleep(2)
    say("omniroute", f"did not start: {text.strip()[-300:]}")
    return False


def setup_local():
    """Get the free AI that runs on this PC. Downloads only after the user says yes."""
    code, have = run(["ollama", "list"])
    if code:
        print("\n  Ollama is not ready. Install or open it from https://ollama.com, then try again.")
        return None
    if LOCAL_MODEL not in have:
        if BASE_MODEL not in have:
            print(f"\n  The free AI ({BASE_MODEL}) is not on this PC yet. It is about 3.4 GB, from ollama.com.")
            if input("  Download it now? (y/n) ").strip().lower() != "y":
                return None
            if subprocess.run(["ollama", "pull", BASE_MODEL]).returncode:
                return None
        # A copy with room for the skill text (num_ctx), and steadier than the default, which broke code in testing.
        modelfile = HERE / "Modelfile"
        modelfile.write_text(f"FROM {BASE_MODEL}\nPARAMETER num_ctx 12288\nPARAMETER temperature 0.2\n"
                             "PARAMETER presence_penalty 0\n", "utf-8")
        code, text = run(["ollama", "create", LOCAL_MODEL, "-f", str(modelfile)], 300)
        if code:
            print("  Could not prepare the AI:", text.strip()[-300:])
            return None
    omni = ["cmd", "/c", "omniroute.cmd", "providers"]
    code, text = run([*omni, "list", "--json"])
    if code or "{" not in text:
        print("  Could not read OmniRoute's connections:", text.strip()[-300:])
        return None
    found = [p for p in json.loads(text[text.index("{"):])["providers"] if p["provider"] == "ollama-local"]
    if not any(p["isActive"] for p in found):
        if any(p["name"] == LOCAL_MODEL for p in found):  # ours, switched off after a failed try
            run([*omni, "remove", LOCAL_MODEL, "--yes"])
        # Without the address OmniRoute fails its own check and switches the connection off.
        code, text = run([*omni, "add", "ollama-local", "--name", LOCAL_MODEL, "--no-credential", "--default-model",
                          LOCAL_MODEL, "--yes", "--provider-specific-data",
                          json.dumps({"baseUrl": "http://127.0.0.1:11434/v1"}, separators=(",", ":"))])
        if code:
            print("  Could not connect Ollama to OmniRoute:", text.strip()[-300:])
            return None
    return f"ollama-local/{LOCAL_MODEL}"


def ask_ai(model, rules, message):
    """Send it through OmniRoute and print the answer as it arrives. Returns (answer, True if it is complete)."""
    body = {"model": model, "stream": True,
            "reasoning_effort": "none",  # long hidden thinking is too slow on a laptop
            "messages": [{"role": "system", "content": rules}, {"role": "user", "content": message}]}
    answer, ending = [], None
    with http(OMNI + "/v1/chat/completions", body, timeout=600) as r:
        try:
            for raw in r:
                line = raw.decode("utf-8", "replace").strip()
                if not line.startswith("data:") or line == "data: [DONE]":
                    continue
                chunk = json.loads(line[5:])
                if chunk.get("error"):
                    raise OSError(chunk["error"])
                for choice in chunk.get("choices") or []:
                    text = (choice.get("delta") or {}).get("content") or ""
                    answer.append(text)
                    print(text, end="", flush=True)
                    ending = choice.get("finish_reason") or ending
        except (OSError, ValueError, HTTPException) as e:
            if not "".join(answer).strip():
                raise OSError(e) from e
            ending = None  # keep the part that did arrive
    if not "".join(answer).strip():
        raise OSError("the AI sent back an empty answer")
    return "".join(answer), ending == "stop"


# ---------- what comes out ----------

def split_files(answer):
    """{name: text} for each code block with a file name on the line above it. Folders in names are dropped."""
    files, paths = {}, {}
    for above, _, text in re.findall(r"([^\n]*)\n+(`{3,})[^\n]*\n(.*?)\n\2", "\n" + answer, re.S):
        # Small models often forget `FILE:` and write "Here is the fixed `marks.py`:" instead.
        sure = re.search(r"FILE:[ \t]*[`*]*([^`*]+)", above)
        found = sure or re.search(r"`([^`]+\.\w{1,5})`[^`]*$", above)
        if not found:
            continue
        path = re.sub(r"[^\w.\-/ ]", "_", found[1].strip().replace("\\", "/"))
        name = path.split("/")[-1].strip(". ")
        if name in files and not sure:
            continue  # "To run `app.py`:" must not replace the real app.py
        if paths.get(name, path) != path:  # same name, other folder
            name = path.replace("/", "_").strip("._ ")
        if name:
            files[name], paths[name] = text + "\n", path
    return files


def save(prompt, answer):
    slug = re.sub(r"\W+", "-", prompt.lower()).strip("-")[:40].strip("-")
    folder = HERE / "results" / f"{datetime.datetime.now():%Y-%m-%d %H-%M-%S} {slug}"
    folder.mkdir(parents=True)
    # First, so that a bad file name below cannot lose the answer.
    (folder / "answer.md").write_text(f"# Prompt\n\n{prompt}\n\n# Answer\n\n{answer}\n", "utf-8")
    for name, text in split_files(answer).items():
        if name.lower() == "answer.md":
            name = "answer_file.md"
        try:
            (folder / name).write_text(text, "utf-8")
        except OSError as e:
            print(f"\n  Could not save the file {name[:60]}: {e.strerror}. Its text is in answer.md.")
    return folder


def open_paperclip():
    """Start the board in its own small window. Only after the answer: the AI needs the memory first."""
    if get_json(PAPERCLIP + "/api/health"):
        return
    run(["ollama", "stop", LOCAL_MODEL])  # the board opens too late while the AI still fills the memory
    window = subprocess.STARTUPINFO(dwFlags=subprocess.STARTF_USESHOWWINDOW, wShowWindow=7)  # 7 = minimized
    subprocess.Popen(["cmd", "/c", "paperclipai.cmd", "run"], startupinfo=window,
                     creationflags=subprocess.CREATE_NEW_CONSOLE)
    say("paperclip", "opening your board in a small window. Your answer is saved; this can take up to 5 minutes...")


def log_paperclip(prompt, folder):
    """Write the finished job on the Paperclip board."""
    if run(["where", "paperclipai.cmd"])[0]:
        return say("paperclip", "skipped: not installed")
    open_paperclip()
    for _ in range(75):  # about 5 minutes (4 seconds a try): with little free memory it took over 3
        companies = get_json(PAPERCLIP + "/api/companies")
        if companies is not None:
            break
        time.sleep(2)
    else:
        return say("paperclip", "skipped: its board did not open")
    try:
        if not companies:  # a new board is empty, and jobs must belong to a company
            with http(PAPERCLIP + "/api/companies", {"name": "One Prompt"}, 20) as r:
                companies = [json.load(r)]
        http(f"{PAPERCLIP}/api/companies/{companies[0]['id']}/issues",
             {"title": prompt[:100], "description": f"{prompt}\n\nResult: {folder}", "status": "done"}, 20).close()
        say("paperclip", f"job written on your board: {PAPERCLIP}")
    except (OSError, ValueError) as e:
        say("paperclip", f"could not write the job: {e}")


def copy_for_claude(prompt):
    """Free claude.ai plan: copy the finished prompt so the user can paste it themselves."""
    rules, message = build(prompt, 40000)
    # Not clip.exe: it leaves an invisible extra character at the start.
    subprocess.run(["powershell", "-NoProfile", "-Command", "[Console]::InputEncoding=[Text.UTF8Encoding]::new($false);"
                    "Set-Clipboard ([Console]::In.ReadToEnd())"],
                   input=f"{rules}\n\n---\n\nMy request:\n{message}".encode(), check=True)
    webbrowser.open("https://claude.ai/new")
    print("\n  Copied. In the Claude page that opened, press Ctrl+V, then Enter.")


def answer_here(prompt):
    if not start_omniroute():
        return
    model = setup_local()
    if not model:
        print("  No free AI is ready. You can still start your prompt with  claude:  to use claude.ai.")
        return
    rules, message = build(prompt, 12000)
    say("omniroute", f"sending to {model} (stays on this PC)")
    print("  The answer appears below. The first words can take one or two minutes.")
    print("\n" + "-" * 60)
    answer, complete = ask_ai(model, rules, message)
    print("\n" + "-" * 60)
    if not complete:
        print("\n  This answer was cut short, so its end is missing. Ask again, or ask for something smaller.")
        answer += "\n\n(This answer was cut short, so its end is missing.)"
    folder = save(prompt, answer)
    print(f"\n  Saved in: {folder}")
    if sys.stdin.isatty():
        os.startfile(folder)
    log_paperclip(prompt, folder)


def handle(prompt):
    try:
        if prompt.lower().startswith("claude:"):
            copy_for_claude(prompt[7:].strip())
        else:
            answer_here(prompt)
    except urllib.error.HTTPError as e:
        print(f"\n  The AI service said no ({e.code}): {e.read().decode('utf-8', 'replace')[:400]}")
    except (OSError, ValueError, subprocess.SubprocessError) as e:
        print(f"\n  Something went wrong: {e}")


def selftest():
    assert pick_skill("fix the error in my login page") == "debugging-and-error-recovery"
    assert pick_skill("make a website for my shop") == "frontend-ui-engineering"
    assert pick_skill("write a python calculator") == "incremental-implementation"
    assert pick_skill("write an application letter to my school") is None
    assert pick_skill("explain photosynthesis") is None
    # 7: everyday words in school questions do not mean coding
    for school in ("how do metals react with acid", "what form of energy is heat", "explain the game of cricket",
                   "why is java island famous", "who was the server in tennis", "how do plants fix nitrogen",
                   "why is light faster than sound", "simplify 3x + 2x", "tests for starch", "what is genetic code",
                   "write an essay on the game of cricket", "what is the function of the heart",
                   "what is an algorithm", "the reign of terror"):
        assert pick_skill(school) is None, school
    for job, skill in (("make a small game", "incremental-implementation"), ("create a login page", "frontend-ui-engineering"),
                       ("make a contact form", "frontend-ui-engineering"),
                       ("java program to add two numbers", "incremental-implementation"),
                       ("make a react button", "frontend-ui-engineering"), ("my code has a bug", "debugging-and-error-recovery"),
                       ("i got an error in line 5", "debugging-and-error-recovery"),
                       ("fix this error: NameError x is not defined", "debugging-and-error-recovery"),
                       ("write unit tests for my function", "test-driven-development"),
                       ("make a small web page with a button that counts clicks", "frontend-ui-engineering"),
                       ("my app is slow", "performance-optimization"), ("build a chat server", "api-and-interface-design")):
        assert pick_skill(job) == skill, (job, pick_skill(job))
    assert pick_skill("fix the crash", has_path=True) == "debugging-and-error-recovery"
    assert find_path(f"explain {HERE} please") == HERE
    assert find_path(f'look at "{HERE / "ask.py"}".') == HERE / "ask.py"
    assert find_path("no path here") is None
    got = split_files("Hi\nFILE: index.html\n```html\n<b>x</b>\n```\n**FILE: `../../evil.py`**\n\n```\na\n```")
    assert got == {"index.html": "<b>x</b>\n", "evil.py": "a\n"}, got
    assert split_files("Fixed `a.py`:\n\n```python\nx\n```\nRun it:\n```\npython a.py\n```") == {"a.py": "x\n"}
    # 1: a folder whose code matches no word still sends its code, with folder names (5)
    with tempfile.TemporaryDirectory() as tmp:
        for name in ("a/util.py", "b/util.py", "node_modules/x.js"):
            Path(tmp, name).parent.mkdir()
            Path(tmp, name).write_text(f"# {name}", "utf-8")
        with mock.patch(f"{__name__}.run", return_value=(0, "No matching nodes")):
            sent = ask_graphify(Path(tmp), f"fix the crash in {tmp}", 12000)
        assert "File a/util.py:" in sent and "# b/util.py" in sent and "x.js" not in sent, sent
    # 2: a command shown after the file does not replace it
    got = split_files("FILE: app.py\n```\nx = 1\n```\nTo run `app.py`:\n```\npython app.py\n```")
    assert got == {"app.py": "x = 1\n"}, got
    # 5: the same name in two folders gives two files
    got = split_files("FILE: a/util.py\n```\n1\n```\nFILE: b/util.py\n```\n2\n```")
    assert got == {"util.py": "1\n", "b_util.py": "2\n"}, got
    # 3: one bad file name does not lose the answer or the other files
    with tempfile.TemporaryDirectory() as tmp, mock.patch(f"{__name__}.HERE", Path(tmp)):
        folder = save("hi", f"FILE: {'x' * 300}.py\n```\n1\n```\nFILE: ok.py\n```\n2\n```")
        assert sorted(f.name for f in folder.iterdir()) == ["answer.md", "ok.py"]
    # 4: only an answer that ends normally counts as complete
    part = b'data: {"choices":[{"delta":{"content":"hi"}}]}'
    for end, complete in ((b"stop", True), (b"length", False), (None, False)):
        lines = [part] + ([b'data: {"choices":[{"delta":{},"finish_reason":"%s"}]}' % end] if end else [])
        reply = mock.MagicMock()
        reply.__enter__.return_value = lines
        with mock.patch(f"{__name__}.http", return_value=reply):
            assert ask_ai("m", "", "") == ("hi", complete), end
    # 6: the AI leaves the memory before the board opens
    steps = mock.Mock()
    with mock.patch(f"{__name__}.get_json", return_value=None), mock.patch(f"{__name__}.run", steps.run), \
            mock.patch("subprocess.Popen", steps.open):
        open_paperclip()
    assert [c[0] for c in steps.mock_calls] == ["run", "open"], steps.mock_calls
    print("\nselftest passed")


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if sys.argv[1:] == ["--selftest"]:
        return selftest()
    if sys.argv[1:]:
        return handle(" ".join(sys.argv[1:]))
    print("\n  ONE PROMPT\n  Type what you want and press Enter. Type  exit  to close."
          "\n  Start with  claude:  to use your free claude.ai plan instead.")
    while True:
        prompt = input("\n> ").strip()
        if prompt.lower() in ("exit", "quit"):
            return
        if prompt:
            handle(prompt)


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\n  Bye!")
