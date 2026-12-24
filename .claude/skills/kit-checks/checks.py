#!/usr/bin/env python3
"""Runs the Checks of this repository's CLAUDE.md side by side: both check_docs.py runs, both plugin validations,
the search for positional parameters in the kit's skills, and every test.

    python -I .claude/skills/kit-checks/checks.py [--tests-only]

The tests of a slow file are split over several processes. The tests run are then counted against unittest's own
list, so a test that a split leaves out fails the run. It changes nothing in the repository: the tests work in
temporary folders.

Exit code: 0 when every check passed, 1 otherwise, with the output of each one that didn't.
Standard library only; Python 3.9 or later.
"""
import concurrent.futures
import os
import pathlib
import re
import shutil
import subprocess
import sys
import time
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[3]
KIT = ROOT / "plugins" / "phase-kit"
# Test files whose tests are split, and how many go to one process. The others run whole.
SPLIT = {"test_deliberate_bugs": 4}


def run(command):
    """(exit code, output) of a command run from the repository's root."""
    done = subprocess.run(command, cwd=ROOT, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return done.returncode, done.stdout.decode("utf-8", "replace").replace("\r\n", "\n")


def validate(path, *options):
    claude = shutil.which("claude")
    if claude is None:
        return 1, "claude isn't on PATH, so the plugin can't be validated"
    return run([claude, "plugin", "validate", path, *options])


def positional():
    """A dollar sign followed by a digit in a SKILL.md is replaced when the skill loads (NF-7)."""
    found = []
    for path in sorted(KIT.glob("skills/*/SKILL.md")):
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if re.search(r"\$[0-9]", line):
                found.append(f"{path.relative_to(ROOT).as_posix()}:{number}: {line.strip()}")
    return (1 if found else 0), "\n".join(found) or "none found"


def test_ids():
    """Every test's ID, by file, from unittest itself, and what it couldn't load."""
    loader = unittest.TestLoader()
    ids, suites = {}, [loader.discover(str(ROOT / "tests"))]
    while suites:
        for item in suites.pop():
            if isinstance(item, unittest.TestSuite):
                suites.append(item)
            elif not item.id().startswith("unittest.loader."):  # a file that didn't load: it is in loader.errors
                ids.setdefault(item.id().split(".")[0], []).append(item.id())
    return ids, loader.errors


def test_parts(ids):
    """[(name, command, tests expected)], one per process."""
    parts = []
    for name, tests in sorted(ids.items()):
        base = [sys.executable, "-I", "-m", "unittest", "discover", "-s", "tests", "-p", f"{name}.py"]
        size = SPLIT.get(name)
        if size is None:
            parts.append((name, base, len(tests)))
            continue
        tests = sorted(tests)
        for start in range(0, len(tests), size):
            group = tests[start : start + size]
            # A pattern with a * must match the whole name, so it never picks up a longer one.
            chosen = [arg for test in group for arg in ("-k", "*" + test[len(name):])]
            parts.append((f"{name} {start // size + 1}", base + chosen, len(group)))
    return parts


def main(argv):
    if argv not in ([], ["--tests-only"]):
        print(__doc__.strip().split("\n\n")[1].strip(), file=sys.stderr)
        return 2
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(errors="replace")
    began = time.monotonic()
    check_docs = [sys.executable, "-I", str(KIT / "scripts" / "check_docs.py")]
    checks = [] if argv else [
        ("the kit's templates", lambda: run(check_docs + ["--templates"])),
        ("this repository's documents", lambda: run(check_docs)),
        ("the marketplace", lambda: validate(".")),
        ("the plugin, as the directory checks it", lambda: validate("./plugins/phase-kit", "--profile", "directory", "--strict")),
        ("positional parameters", positional),
    ]
    ids, errors = test_ids()
    parts = test_parts(ids)
    defined = sum(len(tests) for tests in ids.values())
    failed, ran = [], 0
    with concurrent.futures.ThreadPoolExecutor(max_workers=max(4, os.cpu_count() or 1)) as pool:
        waiting = [(name, None, pool.submit(check)) for name, check in checks]
        waiting += [(name, expected, pool.submit(run, command)) for name, command, expected in parts]
        for name, expected, future in waiting:
            code, output = future.result()
            note = ""
            if expected is not None:
                count = re.search(r"^Ran (\d+) tests?\b", output, re.M)
                count = int(count.group(1)) if count else 0
                ran += count
                note = f", {count} of {expected} tests"
                if count != expected:
                    code = code or 1
            else:
                summary = re.findall(r"^check_docs: .*$", output, re.M)
                note = f", {summary[-1][len('check_docs: '):]}" if summary else ""
            print(f"{'ok  ' if code == 0 else 'FAIL'} {name}{note}", flush=True)
            if code != 0:
                failed.append((name, output))
    for name, output in failed:
        print(f"\n--- {name}\n{output.strip()}")
    for error in errors:
        print(f"\n--- a test file that doesn't load\n{error.strip()}")
    if ran != defined:
        print(f"\n{defined - ran} of the {defined} tests didn't run")
    good = not failed and not errors and ran == defined and defined > 0
    print(f"\n{'every check passed' if good else 'FAILED'}: {ran} of {defined} tests ran, in {time.monotonic() - began:.0f} s")
    return 0 if good else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
