---
name: deliberate-bugs
description: Show that new tests can fail, as phase-kit asks for tests that pass on their first run. Write the bugs to a file, each a small edit to one source file; the runner checks that the tests pass, applies the bugs one at a time, runs the given test command, puts the file back (checked byte for byte), and prints which tests caught each bug with the first line of each failure, or NOT CAUGHT. Works with any test runner whose command exits non-zero on a failure. Use in a phase-kit project after writing tests that passed on their first run, before committing the task, or in any project when the user asks to show that its tests can fail.
---

# Deliberate bugs

A test that passes on its first run may be testing nothing. Show it can fail: one deliberate bug at a time in the code under test, the tests run, the file put back. [deliberate_bugs.py](${CLAUDE_PLUGIN_ROOT}/scripts/deliberate_bugs.py) does the loop. `<python>` is Python's command from CLAUDE.md's Environment.

## Steps

1. **Check that each test builds its own state,** inside the test, not in shared setup that runs once for a whole file or class. Otherwise one bug can break every test of the file at once, which then reads as a file that didn't load, not as a catch.
2. **Find the test command:** the one CLAUDE.md's Commands records for deliberate bugs. If there is none yet, add the row: `| Run the tests for deliberate bugs | <command> |`. In a project that isn't built with phase-kit, one whose CLAUDE.md has no Kit line, add nothing: work the command out, or ask for it. A test runner whose failure lines `deliberate_bugs.py` reads from the console (step 5) needs no report; for any other, use the runner's option that writes a JUnit XML or TRX report. Filter the command to the new tests' module or class: each bug is a build and a test run.
3. **Pick the bugs.** One per rule the new tests claim to check, each the smallest change that breaks that rule: a condition dropped, a comparison flipped, a value off by one, a call removed. A bug that breaks compilation proves nothing: prefer edits that still build.
4. **Write the bugs file** outside the repository, in the session's scratch folder. One or more `old`/`new` pairs per bug:

   ```text
   # Ignored: lines before the first bug, blank and # lines between a bug's === line and its first block,
   # and blank lines at the end of a block.
   === no-clear
   file: src/app/Screen.kt
   --- old
           onOpened = { pending = null }
   --- new
           onOpened = {}

   === off-by-one
   file: src/core/Schedule.kt
   --- old
       while (time < end) {
   --- new
       while (time <= end) {
   ```

   - The ID follows `=== `: letters, digits, `.`, `_` and `-`. `file:` is relative to the repository's root.
   - The lines after `--- old` and `--- new`, up to the next marker, are the text, indentation included, up to its last line that isn't blank. Blank lines inside a block are kept, and so is a `#` line, which may be code. An empty `new` deletes the old text.
   - Each `old` text must appear exactly once in the file, or the bug isn't applied, and the run says so. A file with Windows line endings is matched as it is.
5. **Run it** from the repository's root, with an output folder outside the repository, and the test command in single quotes:

   ```bash
   <python> -I "${CLAUDE_PLUGIN_ROOT}/scripts/deliberate_bugs.py" run <scratch>/bugs.txt <scratch>/bugs-out '<test command>'
   ```

   - **The first run:** the runner runs the command once with no bug. If it fails, no bug is applied: the tests must pass first. Its log is `<output folder>/first-run.log`.
   - **The command must exit non-zero when a test fails.** Most runners do. One that doesn't (some device test runners report failures in their output and exit 0) needs a wrapper in the command, for example `… | tee <log>; ! grep -q 'FAILURES' <log>`.
   - **`--by-exit-code`,** for a check without tests, such as a type check or a linter: a bug whose command fails is caught, whether or not a test is named.
   - **The failing tests' names** come from JUnit XML or TRX reports that the bug's own run wrote or changed, found anywhere in the repository; pass `--results '<glob>'` to narrow the search to where your runner writes them, such as `--results 'build/test-results/**/*.xml'`. Otherwise they come from the console: JUnit's, pytest's, dotnet's and Python `unittest`'s failure lines.
   - **The shell:** the command runs in Bash. On Windows, that is the Git Bash next to git, found from `git --exec-path`, whether the session runs in Git Bash or in PowerShell; elsewhere, `bash` from PATH. `PHASE_KIT_BASH`, a full path, overrides it.
   - **Timing:** each write of a bug's file lands in a later whole second than the one before, so that no cache that trusts a file's time, such as Python's bytecode, serves the bug's code after the restore. A run takes about a second more per bug when the tests are quick.
   - **The results go into a file too,** `<output folder>/results.txt`: every line of the console, as it is printed. A console can cut off a long run's lines, so read that file for a long run, or for one in the background. Run it in the background when it takes minutes.
   - The command gets no stdin, so a tool that reads input (a device bridge) can't swallow anything.
6. **Read the result,** on the console or in `results.txt`. The first run's line, one line per bug, then the total:
   - `caught by Class > test; …`: the tests that failed. Under it, one line per test, `  Class > test: <the first line of its failure>`.
   - `caught by the exit code (exit N)`: with `--by-exit-code`, the command failed. Any failing test is listed under it.
   - `NOT CAUGHT`: no test noticed. Add or sharpen a test, or explain why the bug can't be seen. It can also mean a test read its result too early.
   - `failed with no failing test found`: most likely the bug doesn't compile, or a test file didn't load, which the line names. Its log, `<output folder>/<ID>.log`, says.
   - `not applied`: its `old` text isn't in the file exactly once.

   **Check that each catching test's first line fits its bug.** An assertion about what the bug broke is a catch. So is an exception that the bug itself causes, even when the test expected another one. A timeout, or an error that has nothing to do with the bug, isn't: sharpen the test or its waits, and run again.

   Every bug's line ends with `restored`, or `NOT RESTORED`. That should never happen; if it does, the run stops, and the file's original is in the output folder: put it back, or take it from git, and say so. An interrupted run also puts back the file it was changing.

   **The exit code** is 0 only when every bug was applied and caught; 1 otherwise, with the reason on its line; 130 when interrupted.
7. **Check the working tree:** `git status --short` shows only your own changes.
8. **Record the bugs in the handover,** in the session's entry of its session log, under their task: each bug, and the tests that caught it. A project that isn't built with phase-kit has no handover: say it to the user, and change none of its documents.

## Notes

- **On a device,** the device still holds the last bug's build after the run, though every file is restored: build and install again before any other device run.
- **The bugs file stays out of the repository,** like its output folder.
