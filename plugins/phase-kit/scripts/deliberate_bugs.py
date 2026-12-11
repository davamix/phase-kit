#!/usr/bin/env python3
"""Shows that tests can fail: applies each bug of a bugs file on its own, runs the test command, puts the file back
and checks it byte for byte. See the deliberate-bugs skill.

    python3 -I deliberate_bugs.py run <bugs file> <output folder> '<test command>' [--results GLOB ...]
    python3 -I deliberate_bugs.py list <bugs file>

Run it from the repository's root. The test command runs with `bash -c`, once per bug, with no stdin. It must exit
non-zero when a test fails. Bash is the one PHASE_KIT_BASH names, by its full path; otherwise, on Windows, the Git
Bash next to git (a bare `bash` there can be WSL's launcher), and elsewhere `bash` from PATH. One line per bug: "caught by <tests>", "NOT CAUGHT", "failed with no failing test found"
(most likely the bug doesn't compile; its log says), or "not applied". Every line ends with "restored" or
"NOT RESTORED". The logs go in the output folder, one per bug.

The failing tests' names come from test reports written during the bug's run (JUnit XML, which most test runners
can write, and .NET's TRX), searched under the repository or only under --results globs, and otherwise from common
console formats (JUnit's "1) name(Class)", pytest's "FAILED", dotnet's "Failed").
"""
import argparse
import os
import pathlib
import re
import shutil
import signal
import subprocess
import sys
import time
import xml.etree.ElementTree as ET

SKIP_DIRS = {".git", "node_modules", ".gradle", ".venv", "venv", "__pycache__", ".idea", ".vs"}
CONSOLE = [
    (re.compile(r"^\d+\) (\S+)\((?:.*\.)?([A-Za-z0-9_$]+)\)\s*$"), lambda m: f"{m.group(2)} > {m.group(1)}"),
    (re.compile(r"^FAILED (\S+?)(?: - .*)?$"), lambda m: m.group(1)),
    (re.compile(r"^\s*Failed (\S+) \["), lambda m: m.group(1)),
]


def parse(path):
    """The bugs, in order: dicts with id, file and pairs [(old, new), ...]."""
    bugs, bug, block, lines = [], None, None, []

    def close_block():
        nonlocal block, lines
        if block is None:
            return
        text = "\n".join(lines)
        if block == "old":
            bug["pairs"].append([text, None])
        else:
            if not bug["pairs"] or bug["pairs"][-1][1] is not None:
                sys.exit(f"{bug['id']}: a '--- new' block without its '--- old' block")
            bug["pairs"][-1][1] = text
        block, lines = None, []

    for raw in pathlib.Path(path).read_text(encoding="utf-8").split("\n"):
        line = raw.rstrip("\r")
        if line.startswith("=== "):
            close_block()
            bug = {"id": line[4:].strip(), "file": None, "pairs": []}
            bugs.append(bug)
        elif bug is None or (block is None and (line.startswith("#") or not line.strip())):
            continue
        elif block is None and line.startswith("file:"):
            bug["file"] = line[5:].strip()
        elif line in ("--- old", "--- new"):
            close_block()
            block = line[4:]
        elif block is not None:
            lines.append(line)
        else:
            sys.exit(f"{bug['id']}: unexpected line outside a block: {line}")
    close_block()

    seen = set()
    for b in bugs:
        if not re.fullmatch(r"[A-Za-z0-9._-]+", b["id"] or "") or b["id"] in seen:
            sys.exit(f"a bug ID is empty, repeated or has characters other than letters, digits, '.', '_' and '-': '{b['id']}'")
        seen.add(b["id"])
        if not b["file"]:
            sys.exit(f"{b['id']}: no 'file:' line")
        if not b["pairs"] or any(new is None for _, new in b["pairs"]):
            sys.exit(f"{b['id']}: needs '--- old' and '--- new' blocks, in pairs")
    return bugs


def find_bash():
    """The full path of the Bash that runs the test command, or exits saying why there is none (NF-1)."""
    named = os.environ.get("PHASE_KIT_BASH")
    if named:
        if not pathlib.Path(named).is_file():
            sys.exit(f"deliberate_bugs.py: PHASE_KIT_BASH names no file: {named}")
        return named
    if os.name == "nt":
        # Git for Windows: git --exec-path is <Git>/<mingw64 or ucrt64>/libexec/git-core, and Git Bash is
        # <Git>/bin/bash.exe. A bare `bash` would be System32's WSL launcher, which Windows finds before PATH.
        git, bash = shutil.which("git"), None
        if git:
            exec_path = subprocess.run([git, "--exec-path"], stdin=subprocess.DEVNULL, capture_output=True,
                                       text=True).stdout.strip()
            parents = pathlib.Path(exec_path).parents
            if exec_path and len(parents) >= 3:
                bash = parents[2] / "bin" / "bash.exe"
        if bash is None or not bash.is_file():
            sys.exit("deliberate_bugs.py: Git Bash not found: install Git for Windows, "
                     "or set PHASE_KIT_BASH to bash.exe's full path")
        return str(bash)
    bash = shutil.which("bash")
    if not bash:
        sys.exit("deliberate_bugs.py: bash not found on PATH: install it, or set PHASE_KIT_BASH to its full path")
    return bash


def apply(bug):
    """The file's text with the bug applied, keeping its line endings; or an error message."""
    target = pathlib.Path(bug["file"])
    data = target.read_bytes()
    text = data.decode("utf-8")
    crlf = "\r\n" in text
    for old, new in bug["pairs"]:
        if crlf:
            old, new = old.replace("\n", "\r\n"), new.replace("\n", "\r\n")
        count = text.count(old)
        if count != 1:
            return None, f"its old text is in {target} {count} times, not once: {old.strip()[:80]!r}"
        text = text.replace(old, new, 1)
    return text.encode("utf-8"), None


def reports(root, since, globs):
    """Test report files written since the given time."""
    if globs:
        candidates = [p for g in globs for p in root.glob(g)]
    else:
        candidates = []
        for folder, dirs, files in os.walk(root):
            dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
            candidates += [pathlib.Path(folder, f) for f in files if f.endswith((".xml", ".trx"))]
    found = []
    for path in candidates:
        try:
            if path.is_file() and path.stat().st_mtime >= since:
                found.append(path)
        except OSError:
            pass
    return found


def failing_tests(paths):
    names = []
    for path in paths:
        try:
            tree = ET.parse(path)
        except (ET.ParseError, OSError):
            continue
        root = tree.getroot()
        tag = root.tag.split("}")[-1]
        if tag in ("testsuite", "testsuites"):
            for case in root.iter("testcase"):
                problem = case.find("failure") if case.find("failure") is not None else case.find("error")
                # A test file that doesn't load (pytest's "collection failure") is a compile error, not a caught bug.
                if problem is not None and not (problem.get("message") or "").startswith("collection failure"):
                    cls = (case.get("classname") or "").split(".")[-1]
                    names.append(f"{cls} > {case.get('name')}" if cls else case.get("name"))
        elif tag == "TestRun":
            for result in root.iter():
                if result.tag.split("}")[-1] == "UnitTestResult" and result.get("outcome") == "Failed":
                    names.append(result.get("testName"))
    return names


def console_failures(log):
    names = []
    for line in log.splitlines():
        for pattern, name in CONSOLE:
            match = pattern.match(line)
            if match:
                names.append(name(match))
                break
    return names


def run(args):
    root = pathlib.Path.cwd()
    if not (root / ".git").exists():
        sys.exit("deliberate_bugs.py: run it from the repository's root")
    bugs = parse(args.bugs)
    bash = find_bash()
    out = pathlib.Path(args.output)
    out.mkdir(parents=True, exist_ok=True)
    current = {"file": None, "original": None}

    def restore():
        if current["file"] is None:
            return "restored"
        target = current["file"]
        try:
            target.write_bytes(current["original"])
            ok = target.read_bytes() == current["original"]
        except OSError:
            ok = False
        current["file"] = None
        return "restored" if ok else "NOT RESTORED"

    def interrupted(*_):
        state = restore()
        print(f"deliberate_bugs.py: interrupted, {state}", flush=True)
        sys.exit(130)

    signal.signal(signal.SIGINT, interrupted)
    if hasattr(signal, "SIGTERM"):
        signal.signal(signal.SIGTERM, interrupted)

    caught = 0
    for bug in bugs:
        target = root / bug["file"]
        log_path = out / f"{bug['id']}.log"
        if not target.is_file():
            print(f"{bug['id']}: not applied (no file {bug['file']}); restored", flush=True)
            continue
        original = target.read_bytes()
        mutated, problem = apply(bug)
        if problem:
            print(f"{bug['id']}: not applied ({problem}); restored", flush=True)
            continue
        (out / f"{bug['id']}.original").write_bytes(original)
        current["file"], current["original"] = target, original
        target.write_bytes(mutated)
        started = time.time() - 1
        with open(log_path, "w", encoding="utf-8", errors="replace") as log:
            code = subprocess.run([bash, "-c", args.command], stdin=subprocess.DEVNULL, stdout=log,
                                  stderr=subprocess.STDOUT).returncode
        state = restore()
        text = log_path.read_text(encoding="utf-8", errors="replace")
        names = failing_tests(reports(root, started, args.results)) or console_failures(text)
        if code == 0:
            print(f"{bug['id']}: NOT CAUGHT; {state}", flush=True)
        elif names:
            caught += 1
            print(f"{bug['id']}: caught by {'; '.join(dict.fromkeys(names))}; {state}", flush=True)
        else:
            print(f"{bug['id']}: failed with no failing test found (exit {code}: a compile error? see {log_path}); {state}", flush=True)
        if state != "restored":
            sys.exit(f"deliberate_bugs.py: {bug['file']} NOT RESTORED: stopping; its original is {out / (bug['id'] + '.original')}")
        (out / f"{bug['id']}.original").unlink()
    print(f"caught {caught} of {len(bugs)}")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="action", required=True)
    listing = sub.add_parser("list", help="list the bugs: ID, a tab, the file")
    listing.add_argument("bugs")
    running = sub.add_parser("run", help="apply each bug, run the tests, restore the file")
    running.add_argument("bugs")
    running.add_argument("output")
    running.add_argument("command")
    running.add_argument("--results", action="append", default=[], help="glob of test report files, from the root")
    args = parser.parse_args()
    if args.action == "list":
        for bug in parse(args.bugs):
            print(f"{bug['id']}\t{bug['file']}")
    else:
        run(args)


if __name__ == "__main__":
    main()
