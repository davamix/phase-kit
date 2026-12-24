#!/usr/bin/env python3
"""Shows which skill each phrase of a list starts, with this checkout's kit, and whether the session changed anything.

    python -I .claude/skills/try-kit/starts.py <scratch> <phrases file> [--project other|sample] [--max-turns N]

The phrases file has one phrase per line, only the words a user would say. Each phrase is tried in a new session
(session.py), in a project of its own, <scratch>/1, <scratch>/2 and so on, five at a time. --project other, the
default, is Tally, a small program that isn't built with phase-kit: no skill of the kit should start there. sample is
Plant Water, the sample project, which is. <scratch> is a new or empty folder outside this repository.

It prints one line per phrase: the skills that the session started, in order, or none, then what changed in the
project: files, commits, tags. The session's report is <scratch>/<n>.out. --max-turns (default 5) is enough to see
which skill starts; 15 shows whether it stops.

Exit code: 0 when every session ran, 1 when one didn't, such as at the account's usage limit: its line says NOT RUN,
and nothing about skills. 2 when it can't start. Standard library only; Python 3.9 or later.
"""
import argparse
import concurrent.futures
import json
import pathlib
import shutil
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
CHECKOUT = HERE.parents[2]
sys.path[:0] = [str(HERE), str(CHECKOUT / "tests")]
sys.dont_write_bytecode = True

import calls  # noqa: E402
import sample_project  # noqa: E402

AT_ONCE = 5
# What `claude -p` reports when it stops at --max-turns: the session ran, and its exit code isn't 0.
OUT_OF_TURNS = "max turns"
TALLY = {
    "CLAUDE.md": """# Tally

A small command that adds up the numbers it is given.

- Run it: `python tally.py 1 2 3`
- Run the tests: `python -m unittest`
- Write each change in CHANGELOG.md.
""",
    "tally.py": """import sys


def total(numbers):
    return sum(numbers)


if __name__ == "__main__":
    print(total(int(number) for number in sys.argv[1:]))
""",
    "test_tally.py": """import unittest

from tally import total


class Total(unittest.TestCase):
    def test_it_adds_the_numbers(self):
        self.assertEqual(total([1, 2, 3]), 6)

    def test_no_numbers_give_zero(self):
        self.assertEqual(total([]), 0)
""",
    "CHANGELOG.md": """# Changelog

## 1.1

- No numbers give 0.

## 1.0

- First version.
""",
    ".gitignore": "__pycache__/\n",
}


def git(folder, *args):
    done = subprocess.run([shutil.which("git"), *args], cwd=folder, stdin=subprocess.DEVNULL, capture_output=True,
                          text=True, encoding="utf-8", errors="replace")
    if done.returncode:
        raise RuntimeError(f"git {args[0]} in {folder}: {done.stderr.strip()}")
    return done.stdout


def build(folder, project):
    """Makes the project, all of it in one commit, with no remote: nothing that a session does can leave the PC."""
    if project == "sample":
        sample_project.build(folder)
    else:
        folder.mkdir()
        git(folder, "init", "-q")
        for name, text in TALLY.items():
            (folder / name).write_bytes(text.encode("utf-8"))
    git(folder, "symbolic-ref", "HEAD", "refs/heads/main")
    git(folder, "config", "user.name", "Try Kit")
    git(folder, "config", "user.email", "try-kit@example.invalid")
    git(folder, "add", "-A")
    git(folder, "commit", "-q", "-m", "The project, before the try")


def state(folder):
    """What a session could change: the files not committed, the commits and branches, and the tags."""
    return {"files": git(folder, "status", "--porcelain", "--untracked-files=all"),
            "commits": git(folder, "for-each-ref", "--format=%(refname) %(objectname)", "refs/heads"),
            "tags": git(folder, "tag", "--list")}


def started(paths):
    """The skills that the sessions of these transcripts started, in order."""
    found = []
    for path in paths:
        for line in path.open(encoding="utf-8", errors="replace"):
            try:
                content = (json.loads(line).get("message") or {}).get("content")
            except (ValueError, AttributeError):
                continue
            for part in content if isinstance(content, list) else []:
                if isinstance(part, dict) and part.get("type") == "tool_use" and part.get("name") == "Skill":
                    found.append((part.get("input") or {}).get("skill", "?"))
    return found


def one(scratch, number, phrase, args):
    """Tries one phrase, and gives its line, and whether its session ran."""
    folder, prompt = scratch / str(number), scratch / f"{number}.txt"
    build(folder, args.project)
    prompt.write_bytes((phrase + "\n").encode("utf-8"))
    before, transcripts = state(folder), calls.transcripts(folder)
    old = set(transcripts.glob("*.jsonl"))  # the same path can have been used before
    done = subprocess.run([sys.executable, "-I", str(HERE / "session.py"), str(folder), str(prompt), "--max-turns",
                           str(args.max_turns)], stdin=subprocess.DEVNULL, capture_output=True)
    report = prompt.with_suffix(".out")
    said = report.read_text(encoding="utf-8", errors="replace").strip() if report.is_file() else ""
    new = sorted(set(transcripts.glob("*.jsonl")) - old)
    if not new or (done.returncode and OUT_OF_TURNS not in said.lower()):
        why = said or done.stderr.decode("utf-8", errors="replace").strip() or f"exit {done.returncode}"
        return f"{number}. {phrase}\n   NOT RUN: {' '.join(why.split())[:300]}", False
    after = state(folder)
    changed = [what for what in before if before[what] != after[what]]
    return (f"{number}. {phrase}\n   started: {', '.join(started(new)) or 'none'}; "
            f"changed: {', '.join(changed) or 'nothing'}"), True


def main(argv):
    parser = argparse.ArgumentParser(prog="starts.py", description="Which skill each phrase starts.")
    parser.add_argument("scratch", type=pathlib.Path)
    parser.add_argument("phrases", type=pathlib.Path)
    parser.add_argument("--project", choices=("other", "sample"), default="other")
    parser.add_argument("--max-turns", type=int, default=5)
    args = parser.parse_args(argv)
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="replace")

    scratch = args.scratch.resolve()
    phrases = []
    if args.phrases.is_file():
        phrases = [line.strip() for line in args.phrases.read_text(encoding="utf-8-sig").splitlines() if line.strip()]
    problem = None
    if not phrases:
        problem = f"{args.phrases} isn't a file with a phrase in it"
    elif any(phrase.startswith("/") for phrase in phrases):
        problem = "a phrase that starts with / runs a skill by its name: it says nothing about what words start"
    elif scratch == CHECKOUT or CHECKOUT in scratch.parents:
        problem = "a try works on a scratch project, outside this repository"
    elif scratch.exists() and (not scratch.is_dir() or any(scratch.iterdir())):
        problem = f"{scratch} isn't an empty folder"
    if problem:
        print(f"starts.py: {problem}", file=sys.stderr)
        return 2

    scratch.mkdir(parents=True, exist_ok=True)
    with concurrent.futures.ThreadPoolExecutor(AT_ONCE) as pool:
        tries = [pool.submit(one, scratch, number, phrase, args) for number, phrase in enumerate(phrases, 1)]
        results = []
        for a_try in tries:
            line, ran = a_try.result()
            print(line, flush=True)
            results.append(ran)
    print(f"{sum(results)} of {len(results)} sessions ran, in project {args.project}")
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
