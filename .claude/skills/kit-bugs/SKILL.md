---
name: kit-bugs
description: "Run deliberate bugs on this repository's own tests, to show that new tests can fail (TE-1). Use after writing tests for the kit's scripts, before the task's commit. It covers the unittest wrapper the kit's runner needs and, until P2 is merged, running the runner on Windows."
---

# Deliberate bugs on the kit's own tests

The kit's runner, `plugins/phase-kit/scripts/deliberate_bugs.py`, is used as the `phase-kit:deliberate-bugs` skill says, with three differences for this repository, all found in P1's T8 (P1-D8). Below, `<checkout>` is this repository's root, `<scratch>` a folder outside it, such as the session's scratchpad, and `<python>` Python's full path with forward slashes, quoted.

## Steps

1. **Write the bugs** in `<scratch>`, one file per target script, in the runner's format. Each bug is one small edit that a new test should catch, named after what it breaks: `B3-source`. Write the file with the Write tool, not a heredoc: bugs often hold backslashes. Leave no blank line anywhere in it, not even between bugs: the runner keeps a blank line after a `--- new` block as part of the new text, which splits the line when a bug changes part of one (`FB-28`, until P2 fixes it). Check that each bug's old text occurs exactly once in the target; `list` shows the bugs.
2. **The test command** runs the wrapper beside this skill, which prints `FAILED <test id>` for each failing test: `'<python>' -I '<checkout>/.claude/skills/kit-bugs/unittest_report.py' tests test_<name>.py`. Plain `unittest` won't do: the runner takes its summary line, `FAILED (failures=1)`, for a test's name (`FB-26`).
3. **The runner,** from the repository's root: `python3 -I plugins/phase-kit/scripts/deliberate_bugs.py run <bugs> <scratch>/out '<command>'`.
   - **On Windows, until P2 is merged,** its bare `bash` is WSL's launcher (`FB-1`). Run a copy in `<scratch>` whose only change is `"C:/Program Files/Git/bin/bash.exe"` in place of `"bash"`.
4. **Bugs on `deliberate_bugs.py` itself,** on Windows while `W-1`'s marks are in `tests/test_deliberate_bugs.py`: the two marked tests fail whatever the code does, so run these bugs in a mirror. Copy `tests/` and `plugins/phase-kit/` into `<scratch>/mirror`, run `git init` there, make the mirror's `deliberate_bugs.py` start Git Bash as above, and replace the mark with `lambda test: test`. Once P2 is merged, none of this is needed.
5. **Check the run:**
   - `git status` shows the target as it was.
   - Every test of the new test file is named in at least one "caught by" line.
   - A bug `NOT CAUGHT` means a missing test, or a bug that changes nothing: fix one or the other, and run again.
   - A bug caught by every test, or by tests that have nothing to do with it: read its log, `<scratch>/out/<ID>.log`, before counting it. The wrapper names the failing tests, not why they failed, and a bug that breaks the file's syntax fails them all.
6. **Record it** in the handover's session log: each bug, what it breaks, and the tests that caught it, as P1's handover does.
