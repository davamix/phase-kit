---
name: kit-checks
description: "Run every check of this repository's CLAUDE.md at once: both check_docs.py runs, both plugin validations, the plugin's with the plugin directory's local checks, the search for positional parameters, and all the tests, side by side in about 20 seconds. Use before a commit, at the end of a task, and when the handover skill runs the checks."
---

# Run this repository's checks

[checks.py](checks.py) runs CLAUDE.md's Checks side by side, and splits the slow test file over several processes. `<python>` is `python` on Windows and `python3` elsewhere.

The plugin's validation is the directory's, `--profile directory --strict`, which needs Claude Code 2.1.305 or later: an older one fails with its own message. It is a subset of what the directory runs: it doesn't see, for one, that the directory refuses scripts (P12-D10).

## Steps

1. **Run it** from any folder of this repository: `<python> -I .claude/skills/kit-checks/checks.py`, with the path from where you are. It takes about 20 seconds on Daniel's PC, where the tests alone, one after another, take more than a minute.
   - **Not while deliberate bugs run** (`kit-bugs`), or while another session changes a script: the tests would load the changed code.
2. **Read the result:** one line per check, `ok` or `FAIL`, then the output of each one that failed. The last line counts the tests that ran against those `unittest` finds. The exit code is 0 only when every check passed and every test ran.
   - A test that fails here but not alone may depend on time: run its file by itself, with CLAUDE.md's command, before calling it either way.
3. **When a script of the kit changed,** run the tests from the other Windows shell too: `--tests-only` leaves the other checks out. From Git Bash, `pwsh -NoProfile -Command "python -I .claude/skills/kit-checks/checks.py --tests-only"`. If PowerShell 7 doesn't start, `powershell.exe` is Windows PowerShell 5.1: say in the handover which one ran (P7-D11).
4. **Record it** in the handover: the counts, the commit, and the shells. CI runs the same tests on Linux and on Windows, each file whole.

A new check in CLAUDE.md goes into `checks.py` too. A test file that becomes slow goes into its `SPLIT`.
