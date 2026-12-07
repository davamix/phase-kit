---
name: deliberate-bugs
description: Show that new tests can fail, as phase-kit asks for tests that pass on their first run. Write the bugs to a file, each a small edit to one source file; the runner applies them one at a time, runs the given test command, puts the file back (checked byte for byte), and prints which tests caught each bug, or NOT CAUGHT. Works with any test runner whose command exits non-zero on a failure. Use after writing tests, before committing a task.
---

# Deliberate bugs

A test that passes on its first run may be testing nothing. Show it can fail: one deliberate bug at a time in the code under test, the tests run, the file put back. [deliberate_bugs.py](${CLAUDE_PLUGIN_ROOT}/scripts/deliberate_bugs.py) does the loop. `<python>` is Python's command from CLAUDE.md's Environment.

## Steps

1. **Pick the bugs.** One per rule the new tests claim to check, each the smallest change that breaks that rule: a condition dropped, a comparison flipped, a value off by one, a call removed. A bug that breaks compilation proves nothing: prefer edits that still build.
2. **Write the bugs file** outside the repository, in the session's scratch folder. One or more `old`/`new` pairs per bug:

   ```text
   # Lines before the first bug, and blank or # lines between blocks, are ignored.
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
   - The lines after `--- old` and `--- new`, up to the next marker, are the text, indentation included. An empty `new` deletes the old text.
   - Each `old` text must appear exactly once in the file, or the bug isn't applied, and the run says so. A file with Windows line endings is matched as it is.
3. **Run it** from the repository's root, with an output folder outside the repository, and the test command in single quotes:

   ```bash
   <python> -I "${CLAUDE_PLUGIN_ROOT}/scripts/deliberate_bugs.py" run <scratch>/bugs.txt <scratch>/bugs-out '<test command>'
   ```

   - **Run only the tests that can catch the bugs,** filtered to their module or class: each bug is a build and a test run.
   - **The command must exit non-zero when a test fails.** Most runners do. One that doesn't (some device test runners report failures in their output and exit 0) needs a wrapper in the command, for example `… | tee <log>; ! grep -q 'FAILURES' <log>`.
   - **The failing tests' names** come from JUnit XML or TRX reports written during the bug's run, found anywhere in the repository; pass `--results '<glob>'` to narrow the search to where your runner writes them, such as `--results 'build/test-results/**/*.xml'`. Otherwise they come from the console output.
   - Run it in the background when it takes minutes.
   - The command gets no stdin, so a tool that reads input (a device bridge) can't swallow anything.
4. **Read the result.** One line per bug, then the total:
   - `caught by Class > test; …`: the tests that failed.
   - `NOT CAUGHT`: no test noticed. Add or sharpen a test, or explain why the bug can't be seen. It can also mean a test read its result too early.
   - `failed with no failing test found`: most likely the bug doesn't compile. Its log, `<output folder>/<ID>.log`, says.
   - `not applied`: its `old` text isn't in the file exactly once.

   Every line ends with `restored`, or `NOT RESTORED`. That should never happen; if it does, the run stops, and the file's original is in the output folder: put it back, or take it from git, and say so. An interrupted run also puts back the file it was changing.
5. **Check the working tree:** `git status --short` shows only your own changes.
6. **Record the bugs in the handover,** in the task's session-log entry: each bug, and the tests that caught it.

## Notes

- **On a device,** the device still holds the last bug's build after the run, though every file is restored: build and install again before any other device run.
- **The bugs file stays out of the repository,** like its output folder.
