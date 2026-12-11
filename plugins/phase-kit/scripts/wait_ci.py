#!/usr/bin/env python3
"""Waits for every GitHub Actions run of one commit, then prints each run's result and "CI exit=<code>".

    python3 -I wait_ci.py [<commit>] [--interval SECONDS] [--timeout SECONDS]

<commit> defaults to HEAD. It polls `gh run list` every --interval seconds (default 15), and waits up to --timeout
seconds (default 600) for a first run. Once one appears, it reads the list at least once more, since other workflows
of the same push can register a little later, and waits until every run listed has completed.

It waits on the commit's SHA, not on the pull request: right after a push, `gh pr checks` can still show the previous
commit's finished run, a false green, and before the new run registers it reports "no checks", which `--watch` also
treats as done. CI runs on pull requests and on pushes to main, so a push to a branch with no pull request starts no
run, and the wait gives up after --timeout.

Output: one line per run, "run <id> (<workflow>) for <short sha>: <conclusion>", then "CI exit=<code>". Exit codes:
0 every run passed (success, skipped or neutral); 1 a run failed, with the command that shows why; 2 no run before
the timeout, or the commit, git or gh not found.
"""
import argparse
import json
import shutil
import subprocess
import sys
import time

PASSED = {"success", "skipped", "neutral"}
FIELDS = "databaseId,workflowName,status,conclusion"


def finish(code, *lines):
    for line in lines:
        print(line, flush=True)
    print(f"CI exit={code}", flush=True)
    sys.exit(code)


def poll(gh, sha):
    """The commit's runs, as gh lists them, and gh's message if the call failed. A failed call lists no run."""
    try:
        result = subprocess.run([gh, "run", "list", "--commit", sha, "--json", FIELDS], stdin=subprocess.DEVNULL,
                                capture_output=True, text=True, encoding="utf-8", errors="replace")
    except OSError as error:
        return [], str(error)
    if result.returncode != 0:
        return [], (result.stderr or result.stdout).strip() or f"gh exited with {result.returncode}"
    try:
        runs = json.loads(result.stdout or "[]")
    except ValueError:
        return [], f"gh's output isn't JSON: {result.stdout.strip()[:200]}"
    return (runs if isinstance(runs, list) else []), None


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("commit", nargs="?", default="HEAD")
    parser.add_argument("--interval", type=float, default=15, help="seconds between two polls (default 15)")
    parser.add_argument("--timeout", type=float, default=600, help="seconds to wait for a first run (default 600)")
    args = parser.parse_args()

    # Found by their full paths, never by a bare name the system may resolve to another program (NF-1).
    git, gh = shutil.which("git"), shutil.which("gh")
    if not git:
        finish(2, "git not found on PATH")
    if not gh:
        finish(2, "gh, the GitHub CLI, not found on PATH")
    resolved = subprocess.run([git, "rev-parse", "--verify", "--quiet", args.commit + "^{commit}"],
                              stdin=subprocess.DEVNULL, capture_output=True, text=True)
    sha = resolved.stdout.strip()
    if resolved.returncode != 0 or not sha:
        finish(2, f"no commit {args.commit} in this repository")
    short = sha[:7]

    started = time.monotonic()
    runs, reads, problem = [], 0, None
    while True:
        listed, problem = poll(gh, sha)
        if listed:
            runs, reads = listed, reads + 1
            if reads >= 2 and all(run.get("status") == "completed" for run in runs):
                break
        elif not runs and time.monotonic() - started >= args.timeout:
            finish(2, f"no CI run for {short} after {args.timeout:g} seconds: is a pull request open for this branch,"
                      " and does CI run on it?", *([f"gh said: {problem}"] if problem else []))
        time.sleep(args.interval)

    lines, failed = [], []
    for run in sorted(runs, key=lambda run: run.get("databaseId") or 0):
        conclusion = run.get("conclusion") or "unknown"
        lines.append(f"run {run.get('databaseId')} ({run.get('workflowName')}) for {short}: {conclusion}")
        if conclusion not in PASSED:
            failed.append(run.get("databaseId"))
    lines += [f"see why with: gh run view {run_id} --log-failed" for run_id in failed]
    finish(1 if failed else 0, *lines)


if __name__ == "__main__":
    main()
