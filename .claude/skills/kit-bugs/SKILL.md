---
name: kit-bugs
description: "Run deliberate bugs on this repository's own tests, to show that new tests can fail (TE-1). Use after writing tests for the kit's scripts, before the task's commit. It gives the test command, plain unittest, and the runner, this checkout's, on every system."
---

# Deliberate bugs on the kit's own tests

The runner is this checkout's `plugins/phase-kit/scripts/deliberate_bugs.py`, used as the `phase-kit:deliberate-bugs` skill says. Since P2, it starts Git Bash on Windows and reads `unittest`'s own failure lines, so this repository needs no wrapper and no copy of it. Below, `<scratch>` is a folder outside the repository, such as the session's scratchpad, and `<python>` Python's full path with forward slashes, quoted.

## Steps

1. **Write the bugs** in `<scratch>`, one file per target script, in the runner's format. Each bug is one small edit that a new test should catch, named after what it breaks: `B3-source`. Write the file with the Write tool, not a heredoc: bugs often hold backslashes. Check that each bug's old text occurs exactly once in the target; `list` shows the bugs.
2. **The test command** is plain `unittest`, filtered to the new tests' file, as CLAUDE.md's Commands give it: `'<python>' -I -m unittest discover -s tests -p 'test_<name>.py'`. Its `FAIL:` and `ERROR:` lines name the failing tests, with the first line of each failure.
3. **The runner,** from the repository's root, on every system: `<python> -I plugins/phase-kit/scripts/deliberate_bugs.py run <bugs> <scratch>/out '<command>'`.
   - **Group the bugs** by the test classes that can catch them, one bugs file and one output folder per group, and filter each group's command with `-k <Class>` (several `-k` add up). A run of `test_deliberate_bugs.py` takes about a minute, so 47 bugs on the whole file would take most of an hour; in groups, P2's took about 15 minutes. Run the groups side by side, each in a clone of its own, in the background: `git clone -q -c core.autocrlf=false <checkout> <scratch>/clone-<n>`, copy the changed script and test file into it, and run that group's runner from the clone's root. A runner changes only its own clone's files, so no group's tests load another's bug. In P10's T3, three clones took a third of the time. Delete the clones afterwards.
   - **Nothing else runs meanwhile in the same checkout or clone:** not the tests, and not a second runner. While a bug is applied, a script started there loads the bug's code.
   - **Not `python -I -m unittest test_<name>`** from `tests/`: with `-I`, the folder isn't on the import path. Use `discover -s tests`, with `-p` and `-k`.
   - **A file that isn't text,** such as the plugin's icon: the runner edits text only. A small script of your own does the same in a clone: it writes the changed bytes, runs the test file, and puts the original bytes back (P12's T6).
   - **Bugs on `deliberate_bugs.py` itself** run the same way. The running runner has already loaded its code, and the tests start the changed file as a new process.
4. **Check the run:**
   - The exit code is 0, and `git status` shows the target as it was.
   - Every test of the new test file is named in at least one "caught by" line.
   - Each catching test's first line fits its bug. A bug caught by every test, or by tests that have nothing to do with it, most likely breaks the file's syntax: read its log, `<scratch>/out/<ID>.log`, before counting it.
   - A bug `NOT CAUGHT` means a missing test, or a bug that changes nothing: fix one or the other, and run again.
5. **Record it** in the handover's session log: each bug, what it breaks, and the tests that caught it, as P1's handover does.
