# P2 — Scripts on Windows, and the bug runner: Specification

| | |
|---|---|
| **Status** | Ready v0.5 |
| **Phase** | P2, see [implementation plan §5](../../IMPLEMENTATION_PLAN.md#5-phases) |
| **Depends on** | P1 |
| **Branch** | `phase/p2-scripts` |
| **Handover** | [HANDOVER.md](HANDOVER.md) |

This document holds everything needed to implement the phase. Working on it shouldn't require reading the full specification or plan.

## 1. Goal

Deliberate bugs give results that can be trusted, with any test runner, on Windows from Git Bash and from PowerShell as well as on Linux and macOS. The runner finds Git Bash itself, checks that the tests pass before any bug, credits a bug only with its own run's failures, shows why each test failed, and exits non-zero unless every bug was caught. The CI wait becomes a Python script, so it needs no shell. Afterwards, the kit's own deliberate bugs run on plain `unittest`, with no wrapper and no Windows workaround.

## 2. Requirements covered

The text of each requirement is quoted from [SPECIFICATION.md](../../SPECIFICATION.md) (version v0.8). This phase settles the feedback items `FB-1` (with D-2 and D-3), `FB-2`, `FB-3`, `FB-4`, `FB-11`, `FB-12`, `FB-20`, `FB-22`, `FB-25`, `FB-26` and `FB-28`.

| ID | Requirement (quoted) | What this phase does for it |
|---|---|---|
| TE-2 | The runner works with any test command that exits non-zero when a test fails. It names the failing tests from JUnit XML or TRX reports, or from common console formats. | The runner finds Bash explicitly (`NF-1`), so a test command runs on Windows at all. The console formats gain `unittest`'s (`TE-12`). |
| TE-3 | The runner first runs the command without any bug, and stops if it fails. | A first run before any bug, logged to `first-run.log`. If it fails, no bug is applied. |
| TE-4 | A bug is credited only with test reports written or changed during its own run. | The runner records every report file before each run, and reads only those that are new or changed afterwards. |
| TE-5 | The runner exits non-zero unless every bug was applied and caught. | Exit 0 only when every bug is caught; otherwise 1 (§4.2). |
| TE-6 | Next to each test that caught a bug, the runner shows the first line of its failure, so a timeout stands out from a failed check. | One indented line per catching test, under the bug's line (Q4). |
| TE-7 | A failed report case whose name is its class name, or a file path, is a file that didn't load, not a test: the bug counts as "failed with no failing test found". | The same rule for report cases, and for `unittest`'s `_FailedTest` lines. |
| TE-8 | When a report's class name is a file path, the test's name keeps the file's name. | `src/plants.test.ts` gives `plants.test.ts > <test>`, not `ts > <test>`. |
| TE-9 | A mode for commands that check without tests, such as a type check, where a failing command alone counts as a caught bug. It needs the first run of `TE-3`. | `--by-exit-code`. |
| TE-10 | The `deliberate-bugs` skill says to check that each catching test fits its bug, to build a test's state inside the test, and to record in CLAUDE.md's Commands the test command that writes a report. | The skill's steps, and one row in the CLAUDE.md template's Commands. This repository's CLAUDE.md gets its own row. |
| TE-11 | Each write of a bug's file, the bug and the restore, lands in a later whole second than the file's previous write, the runner waiting if needed. So a cache that checks a file's modification time, such as Python's `__pycache__`, never serves the bug's code once the file is restored. The file's original modification time isn't put back: tools that rebuild only what is newer than its output, such as `make`, would then keep the bug's build. | The runner checks each write's modification time, and waits and writes again if needed (§4.3.3). |
| TE-12 | The runner reads a console line as a failing test only when the line names one: a summary line such as `FAILED (failures=1)` never does. Its common console formats (`TE-2`) include Python's `unittest`, whose `FAIL:` and `ERROR:` lines name each failing test. A test module that didn't load counts as a file, as `TE-7` says. | A console name never starts with `(`. The runner reads `unittest`'s lines in their Python 3.9 form and their 3.11+ form. |
| TE-13 | A blank line at the end of a bugs file's `old` or `new` block isn't part of its text: a block's text ends at its last line that isn't blank. Blank lines inside a block are kept. | The runner drops a block's trailing blank lines as it reads the bugs file (§4.3.10). |
| NF-1 | Windows first: every script and skill works on Windows 11 from Git Bash and from PowerShell, as well as on macOS and Linux. A script that runs a project's command finds its shell explicitly, never by a bare name the system may resolve to another program. | Git Bash is found from `git --exec-path` (D-3), and `PHASE_KIT_BASH` overrides it on every system (Q1). `wait_ci.py` finds `git` and `gh` by their full paths. The tests run in CI from both Windows shells. |
| WF-6, the CI wait | `handover` ends a session: the checks from CLAUDE.md, the handover, commit and push. When the done criteria pass, it opens the pull request and waits for CI on its commit. | `wait_ci.py` replaces `wait_ci.sh` (D-2), and `handover`'s two lines that start it use Python. The rest of `WF-6` belongs to P4. |

### 2.1 Quoted from the specification and the plan

- **The core test** (specification §4.3, rule 1, v0.8): "A piece belongs in the core kit only if it would read the same in a project on any stack, on any machine. It names no language, framework, build tool, test runner, device or vendor tool. Open formats and the platform the kit is built on are fine: Markdown, git, GitHub, Python for the kit's own scripts, JUnit XML and TRX as test report formats, and the common console formats from which the deliberate-bugs runner reads failing tests (`TE-2`, `TE-12`)." The runner's options for one stack's reporters stay out of the kit: they go in a project's Commands, or in a stack kit.
- **Rule 7:** "A fault in the core is fixed in the core, even when only one environment or stack shows it. If the core's own code assumed something about a stack or a machine, removing the assumption is a core fix. Only the stack's or machine's knowledge stays outside."
- **Test evidence** (`TE-1`): "A new test that passes on its first run is shown able to fail with deliberate bugs, one at a time, each file restored byte for byte, and the handover records which tests caught each bug."
- **Dependencies** (`NF-2`): "The scripts need only Python 3.9 or later with its standard library, git, and the GitHub CLI for pull requests, CI and releases."
- **Test data** (`NF-5`): "A public project gets no personal data or secrets. Examples and test data use its specification's example." The toy repository uses Plant Water, the tests' invented app.
- **D-2:** "Every script is Python with its standard library only. `wait_ci.sh` becomes `wait_ci.py`." Reason: "Python is already required (`NF-2`). A shell script isn't started the same way from Git Bash and from PowerShell (`FB-1`, `NF-1`)."
- **D-3** (plan v0.5): "On Windows, `deliberate_bugs.py` runs the project's command with the Git Bash next to git: `git --exec-path`, three folders up, then `bin/bash.exe`. Elsewhere it runs `bash` from PATH. On every system, a variable, `PHASE_KIT_BASH`, overrides the path (P2 Q1)." Reason: "A bare `bash` is WSL's launcher on Windows, and `shutil.which` finds that one from PowerShell (`FB-1`). A project's commands are written for Bash, as CLAUDE.md's Commands list them."
- **D-8:** "The tests live in `tests/` at the repository's root, outside the plugin, so installs don't carry them. They build every project they need in temporary folders, from the kit's templates, with invented data."
- **Plan §4, testing:**
  - "`deliberate_bugs.py`: a toy repository with a stand-in test command that writes JUnit XML or TRX reports, covering `FB-1` to `FB-4`, `FB-11`, `FB-12`, `FB-20`, `FB-22`, `FB-25`, `FB-26` and `FB-28`, and files with Windows line endings."
  - "`wait_ci.py`: with a stand-in for `gh`."
  - "Deliberate bugs on the kit's own scripts: new tests that pass at once are shown able to fail with the kit's runner (`TE-1`)."
  - "Skills can't be unit-tested. Each phase that changes a skill tries it in a session that loads the kit being built, on a scratch project made with `SK-1`, and its handover says what was tried."
- **Plan §5.1, parallel work** (plan v0.7: "P2 starts once P3 is merged, and P4 waits for P2 to be done"):
  - "P2 owns `deliberate_bugs.py`, `wait_ci.py` and the `deliberate-bugs` skill; P3 owns `check_docs.py` and CONTRACT.md during its phase. A change to a file another phase owns is listed line by line in both SPECs: P2 changes only the lines of `handover` that start the CI wait, and one Commands row of the CLAUDE.md template."
  - "Each script has its own test file, so P2 and P3 don't edit the same tests."
  - "P2's branch starts from `main` after P3 is merged, so its handover follows contract 2 from the start."
- **Plan §6.1:** "From P3 on, sessions load the kit being built. Once this repository follows contract 2, the installed 0.1.0 stops on it (`CT-3`). […] In VS Code, the `phase-kit-dev` junction serves the main checkout's kit, so P3 is built in the main checkout, on its branch (P3 Q1). P2 follows it there, since P4 waits for P2: with one phase at a time, the junction serves the branch being built."
- **Plan §7:**
  - `SK-1`, `try-kit`: "Builds a scratch project from the kit's templates in a temporary folder, and runs the kit being built on it: the checker, a skill's steps, a deliberate-bugs run."
  - `SK-2`, `kit-bugs`: "Runs deliberate bugs on this repository's own tests. Until P2, it needs a `unittest` wrapper that prints `FAILED <test id>` (`FB-26`) and, on Windows, a runner that starts Git Bash; P2 removes both."
- **The runner today** (release 0.1.0, 238 lines):
  - `run <bugs> <out> '<command>' [--results GLOB …]` and `list <bugs>`.
  - It starts the command with a bare `bash -c`, once per bug.
  - It credits a bug with any report whose modification time is no more than one second before the run started (`FB-3`).
  - It exits 0 whatever happened (`FB-4`).
  - It keeps the last dotted part of a class name (`FB-11`).
  - It reads pytest's `FAILED`, JUnit's `1) name(Class)` and dotnet's `Failed` console lines.
  - In a bugs file, it ignores blank and `#` lines only before a bug's first block. A blank line after a block's text is part of it (`FB-28`).
- **The CI wait today:** `wait_ci.sh [<commit>]`, 38 lines.
  - It waits on the commit's SHA, not on the pull request: right after a push, `gh pr checks` can still show the previous commit's finished run, a false green.
  - It polls `gh run list` every 10 seconds for up to 10 minutes, then waits 15 seconds for other workflows of the same push, and watches each run with `gh run watch`.
  - It prints `run <id> (<workflow>) for <short sha>: exit=<n>` per run, then `CI exit=<code>`: 0 if every run passed, 2 if no run appeared, otherwise the failing run's code.

### 2.2 From earlier phases

From P1 (Test harness), all in its [HANDOVER.md](../P1-test-harness/HANDOVER.md):

- **Pending wiring this phase completes:** `W-1` (plan §5.4): "P1 measured that a bare `bash` isn't Git Bash on GitHub's Windows runners, so the 2 `deliberate_bugs.py` tests that need the test command to run are marked as expected to fail on Windows (`needs_the_test_command` in `tests/test_deliberate_bugs.py`). P2 finds Git Bash (D-3) and removes the marks." The two tests are `test_a_bug_a_check_catches` and `test_a_bug_no_check_catches`.
- **T1's measurements, for D-3** (P1 Known issues and P1-D5):
  - On `windows-latest`, Windows Server 2025 (image `win25-vs2026`), `C:\Windows\System32\bash.exe` is WSL's launcher, with no Linux distribution installed. Windows looks in System32 before PATH, so a bare `bash` from Python starts it under Git Bash and under PowerShell alike, and it exits 1. Daniel's PC is the same.
  - `git --exec-path` is `C:/Program Files/Git/ucrt64/libexec/git-core` on the runners and `C:/Program Files/Git/mingw64/libexec/git-core` on Daniel's PC. On both, Git Bash is `C:/Program Files/Git/bin/bash.exe`, three folders above it.
  - CI's Git Bash jobs run in `C:\Program Files\Git\bin\bash.EXE`.
- **How P1 ran its deliberate bugs** (P1-D8, agreed): a scratch copy of the runner that starts `C:/Program Files/Git/bin/bash.exe` by its full path, and a test command that prints `FAILED <test id>` per failure (`.claude/skills/kit-bugs/unittest_report.py`). The bugs on `deliberate_bugs.py` itself ran in a mirror whose tests had no `W-1` mark. `kit-bugs` (`SK-2`) records this, and P2 uses it until its own runner works (§4.3.9).
- **Pitfalls for the tests:**
  - The toy repository's test command runs Python with `-B`, so that a bug that keeps the file's size can't run stale bytecode (`FB-25`). The test for `TE-11` must run without it.
  - In P1's T8, a one-line bug in the CRLF test never used the runner's conversion of LF to CRLF, so that test's bug spans two lines. Keep it that way.
  - Bugs files hold backslashes: write them with the Write tool, not a heredoc, whose backslashes Claude's Bash tool changes (`kit-bugs`, step 1).
  - The tests run the scripts as subprocesses with `python -I` (P1-D1), each in its own temporary folder, with the output folder outside the toy repository.
- **Trying a changed skill** (P1 SPEC Q2, and `try-kit`): in VS Code, the `phase-kit-dev` marketplace loads the kit through a junction to the main checkout, `F:\Development\phase-kit`. P2 is built there, on its branch, so a new session there loads this branch's kit, P2's changed skills included (plan v0.7 §6.1). To try them on a scratch project, use `try-kit`'s new-session way, or follow the SKILL.md in the session itself. To try `deliberate_bugs.py`, make a toy repository like the tests' (`try-kit`, step 2).
- **A draft pull request** (P1 T5): CI runs only on pull requests and on `main`, so P1 opened its pull request as a draft early. The installed `handover` then tries to create a second one (`FB-27`). P4 fixes that (`WF-17`). Until then, update the draft by hand at the end (§4.5, P2-D6). P3 did the same: marking its pull request ready started no CI run.

From P3 (Contract 2), its [HANDOVER.md](../P3-contract-2/HANDOVER.md)'s "For later phases", the rows for P2 and `Any`:

- **The kit being built:** `main` follows contract 2, where the installed 0.1.0 stops; P2's sessions load the kit being built, in the main checkout. If a session there lists no `phase-kit` skills, check the `phase-kit-dev` junction first: it disappeared once between sessions. A session whose skills came from the installed kit stops here: start a new one in the main checkout.
- **`FB-28`, for the runner P2 owns:** `deliberate_bugs.py` keeps a blank line after a `--- new` block as part of the new text, so a bug that changes part of a line splits it, and the syntax error counts as a catch. Triaged before T1 with Daniel: accepted as `TE-13`, for T3 (specification v0.8, plan v0.8). Until T3 is committed, bugs files have no blank lines (`kit-bugs`, step 1).
- **New sessions on a scratch project:** a `claude -p` session can't read the kit's files outside its folder: start it with `--plugin-dir` and `--add-dir`, both `<checkout>/plugins/phase-kit` (`try-kit`).
- **Shared lines:** P3 added the contract check as the first bullet of `handover`'s step 1, and a "For later phases" bullet in its step 4. P2's two lines, the "Scripts" line and step 3's "Wait for CI", are as P1 left them.

## 3. Scope

### In scope

- `deliberate_bugs.py`:
  - Git Bash on Windows (D-3), and `PHASE_KIT_BASH`.
  - A first run without any bug, and `--by-exit-code`.
  - Only the reports of each bug's own run.
  - An exit code that says whether every bug was caught.
  - Each failure's first line.
  - Files that didn't load, and class names that are file paths.
  - Each write of a bug's file in a later whole second than the one before.
  - No summary line read as a test, and `unittest`'s failure lines read.
  - No blank line that ends a bugs file's block read as part of the bug.
- `wait_ci.py` in place of `wait_ci.sh`, and `handover`'s two lines that start it.
- The `deliberate-bugs` skill (`TE-10`), and one Commands row in the CLAUDE.md template.
- Tests for every change, in `tests/test_deliberate_bugs.py` and a new `tests/test_wait_ci.py`; `W-1`'s marks removed.
- `kit-bugs` (`SK-2`) without its wrapper and its Windows steps.
- This repository's CLAUDE.md: the lines that name these scripts and skills (§4.1).

### Out of scope

- `check_docs.py`, CONTRACT.md, and the templates apart from one Commands row: P3 to P5.
- `handover` apart from its two CI-wait lines: P3 (`WF-16`) and P4, including using a pull request that is already open (`WF-17`).
- The specification's §4.2 and §6, which describe 0.1.0's scripts and name `wait_ci.sh`, and the README and CHANGELOG: P6 brings them to 0.2.0 with the release. A pending-wiring item records it.
- One stack's reporter options, such as Vitest's: a project's Commands, or a stack kit (§4.3).
- `tests/support.py` and `tests/sample_project.py`: unchanged. P3's tests use them too. A helper that only P2's tests need lives in their own files.

## 4. Design

### 4.1 Packages and files owned

New:

- `plugins/phase-kit/scripts/wait_ci.py`.
- `tests/test_wait_ci.py`.

Changed:

- `plugins/phase-kit/scripts/deliberate_bugs.py`.
- `plugins/phase-kit/skills/deliberate-bugs/SKILL.md`.
- `tests/test_deliberate_bugs.py`.
- `.claude/skills/kit-bugs/SKILL.md`.

Deleted:

- `plugins/phase-kit/scripts/wait_ci.sh`.
- `.claude/skills/kit-bugs/unittest_report.py`.

Shared files changed, line by line (P3's SPEC lists them too):

- `plugins/phase-kit/skills/handover/SKILL.md`:
  - The "Scripts" line at the top names `wait_ci.py`.
  - The "Wait for CI" bullet of step 3 starts it as `<python> -I "${CLAUDE_PLUGIN_ROOT}/scripts/wait_ci.py"`.
  - Nothing else.
- `plugins/phase-kit/templates/PROJECT_CLAUDE.md`: one row in the Commands table (§4.2).
- `CLAUDE.md`:
  - In Skills, the `kit-bugs` line.
  - In Commands, a row for one test file, for deliberate bugs.
  - In Checks, step 4 without the `W-1` exception.
  - In Code structure, the `scripts/` line (`wait_ci.py`).

### 4.2 Interfaces and data

**`deliberate_bugs.py`**

```
python3 -I deliberate_bugs.py run <bugs file> <output folder> '<test command>' [--results GLOB ...] [--by-exit-code]
python3 -I deliberate_bugs.py list <bugs file>
```

- The bugs file's format and `list` are unchanged, except that blank lines at the end of a block are no longer part of its text (§4.3.10).
- **`PHASE_KIT_BASH`:** the full path of the Bash that runs the test command, on every system (Q1). If it is not set, the runner finds Bash as §4.3.1 says.
- **Output of `run`:** the first run's line, one line per bug, then the total. Under a caught bug, one line per catching test, indented by two spaces, with the first line of its failure, cut at 160 characters (Q4):

  ```text
  first run: passed (exit 0, 3 s)
  caught: caught by PlantChecks > check_needs_water; restored
    PlantChecks > check_needs_water: AssertionError: 7 days since, interval 7
  not-caught: NOT CAUGHT; restored
  broken: failed with no failing test found (exit 1; a file didn't load: test_plants; see <out>/broken.log); restored
  not-once: not applied (its old text is in src/plants.py 3 times, not once: 'return'); restored
  caught 1 of 4
  ```

  - With `--by-exit-code`, a bug whose command fails is `caught by the exit code (exit 2); restored`.
  - If the first run fails, the runner prints `first run: FAILED (exit 1): the tests must pass before any bug; see <out>/first-run.log` and applies no bug.
- **Logs** in the output folder: `first-run.log`, and `<ID>.log` per bug that was applied.
- **Exit code:**
  - 0: every bug was applied and caught.
  - 1: anything else. A bug not applied, not caught, or failed with no failing test found. A bugs file refused. No Bash found. A first run that failed. A file `NOT RESTORED`. Each has its own line in the output.
  - 130: interrupted, after the file it was changing is put back.

**`wait_ci.py`**

```
python3 -I wait_ci.py [<commit>] [--interval SECONDS] [--timeout SECONDS]
```

- `<commit>` defaults to `HEAD`.
- `--interval` is the time between two polls, default 15 seconds.
- `--timeout` is how long to wait for a first run, default 600 seconds.
- **Output:** `run <id> (<workflow>) for <short sha>: <conclusion>` per run, then `CI exit=<code>`. A failure adds `see why with: gh run view <id> --log-failed`.
- **Exit code:** 0 when every run passed; 1 when a run failed; 2 when no run appeared before the timeout, or the commit, `git` or `gh` couldn't be found.
  - Passed means a conclusion of `success`, `skipped` or `neutral`.
  - Failed means any other conclusion: `failure`, `cancelled`, `timed_out` and the rest.

**`handover`'s two lines**, as they will read:

- "**Scripts:** `<python>` is Python's command from CLAUDE.md's Environment. [wait_ci.py](${CLAUDE_PLUGIN_ROOT}/scripts/wait_ci.py) waits for CI."
- "**Wait for CI:** run `<python> -I "${CLAUDE_PLUGIN_ROOT}/scripts/wait_ci.py"` in the background, and wait for it. …" The rest of the bullet is unchanged.

**The CLAUDE.md template's Commands row** (suggested wording):

`| Run the tests with a report, for deliberate bugs | <the test command, filtered to one module or class, that writes JUnit XML or TRX>, with --results '<where the reports go>' |`

**This repository's CLAUDE.md Commands row:**

`| Run one test file, for deliberate bugs | python3 -I -m unittest discover -s tests -p 'test_<name>.py', whose FAIL: and ERROR: lines name the tests (TE-12) |`

### 4.3 Behaviour

#### 4.3.1 Finding Bash (`NF-1`, D-3)

1. **`PHASE_KIT_BASH`, if set:** it must name a file that exists. If it doesn't, the runner stops and names the variable.
2. **Otherwise, on Windows:**
   - The runner finds `git` with `shutil.which`, runs `git --exec-path`, goes three folders up and adds `bin/bash.exe`.
   - If `git` or that file is missing, it stops: "Git Bash not found: install Git for Windows, or set PHASE_KIT_BASH to bash.exe's full path".
3. **Otherwise, elsewhere:** `shutil.which("bash")`, a full path from PATH.

The runner finds Bash before the first run, so a missing Bash applies no bug. It starts the command as `[<bash>, "-c", <command>]`, with no stdin, as now. T1 measures that Git's `bin/bash.exe` runs the command unchanged from both Windows shells (Q2).

#### 4.3.2 The first run and `--by-exit-code` (`TE-3`, `TE-9`)

- Before any bug, the runner runs the command once, with every file as it is, logging to `first-run.log`.
- If the command exits non-zero, it prints the `first run: FAILED` line, applies no bug, and exits 1.
- With `--by-exit-code`, a bug's run that exits non-zero counts as caught, whatever the reports say. The reports and console are still read, and any failing test is shown under the bug's line. The first run is what makes this mode safe: a command that always fails never gets that far.

#### 4.3.3 Writing and restoring a file (`TE-11`)

- Each write of the bug's file, the bug and then the restore, must leave the file's modification time in a later whole second than the write before it. For the bug, that is the file's original modification time.
- After each write, the runner reads the file's modification time. If it is in the same whole second, the runner waits until the clock is in the next second and writes the same bytes again. Each write waits at most about a second.
- The restore is still checked byte for byte. The original modification time isn't put back.

#### 4.3.4 Only the bug's own reports (`TE-4`)

- Before each bug's run, the runner records every report file it can see: under `--results` globs, or anywhere under the repository's root outside `SKIP_DIRS`. For each it keeps the path, size and modification time in nanoseconds.
- After the run, it reads only reports that are new, or whose size or modification time changed.
- A bug whose command fails without writing a report, such as one that breaks an import, is never credited with the previous bug's report.

#### 4.3.5 Reading the failing tests (`TE-6`, `TE-7`, `TE-8`, `TE-12`)

- **Where names come from:** first the bug's own reports, JUnit XML and TRX. If they name no failing test, the run's console output.
- **Not a test (`TE-7`):** a failed entry that is a file that didn't load. If every failed entry is one, the bug is "failed with no failing test found", and the line names the file. Such an entry is:
  - a JUnit case whose name equals its class name, or the class name's last part;
  - a JUnit case whose name is a path: it contains `/` or `\` and ends in a file extension;
  - a case whose message starts with pytest's "collection failure", as now;
  - a `unittest` line for `unittest.loader._FailedTest`.
- **Test names:**
  - The form stays `<class> > <test>`.
  - A class name that contains `/` or `\` keeps its file's name (`TE-8`): `src/plants.test.ts` gives `plants.test.ts`.
  - Any other class name keeps its last dotted part, as now.
- **Console formats:**
  - JUnit's `1) name(Class)`, as now.
  - pytest's `FAILED <id> - <message>`, whose `<id>` may not start with `(`. So `unittest`'s `FAILED (failures=1)` is no longer read as a test (`TE-12`).
  - dotnet's `Failed <name> [`, as now.
  - `unittest`'s `FAIL: <test> (<dotted path>)` and `ERROR: <test> (<dotted path>)`, with anything after the closing bracket ignored, such as a subtest's parameters. The dotted path is `module.Class` up to Python 3.10, and `module.Class.test` from 3.11. The class is its last part that isn't the test's name.
- **First lines (`TE-6`):**

  | Source | First line |
  |---|---|
  | JUnit | the `failure` or `error` element's `message`, or else its text |
  | TRX | `ErrorInfo/Message` |
  | pytest | the text after ` - ` |
  | `unittest` | the exception line that ends the test's traceback |
  | JUnit's console | the line after the test's |

  When there is none, the line says `(no message)`. The first line is shown as it is, so a timeout reads as a timeout.

#### 4.3.6 Exit code (`TE-5`)

As §4.2 says. The total line, `caught N of M`, stays.

#### 4.3.7 `wait_ci.py`

1. It resolves `<commit>` with `git rev-parse`, finding `git` and `gh` with `shutil.which`.
2. It polls `gh run list --commit <sha> --json databaseId,workflowName,status,conclusion` every `--interval`, and parses the JSON itself. There's no `-q` expression to quote through a shell.
3. If no run appears within `--timeout`, it prints the hint `wait_ci.sh` gives today ("is a pull request open for this branch, and does CI run on it?") and `CI exit=2`.
4. Once a run appears, it polls until every run listed is `completed`. It reads the list at least once more after the first run appears, since other workflows of the same push can register later.
5. It prints each run's line and `CI exit=<code>`.
6. A `gh` call that fails, for example a lost network, counts as an empty poll. Its message is printed if the wait ends with no run.
7. The comment explaining why it waits on the SHA, not on the pull request, moves over from `wait_ci.sh`.

#### 4.3.8 The `deliberate-bugs` skill (`TE-10`)

The steps stay. They change where the runner changed, and gain what `TE-10` asks for:

- **The bugs file:** its example's comment says where blank and `#` lines are ignored: before the first bug, between a bug's `=== ` line and its first block, and, for blank lines only, at the end of a block (`TE-13`). A `#` line inside a block is text, since it may be code.
- **Before writing tests' bugs:** build each test's state inside the test, not in shared setup that loads once. Otherwise one failure can break a whole file's tests, which then reads as a file that didn't load (`FB-20`).
- **The test command:** use the one CLAUDE.md's Commands records for deliberate bugs, the command that writes a report. If there is none yet, find the runner's report option, then add the row.
- **The run:**
  - The first run and what its failure means.
  - `--by-exit-code` for checks without tests, such as a type check.
  - On Windows, the command runs in Git Bash, found from git. `PHASE_KIT_BASH` overrides it.
  - The exit code.
- **Reading the result:** check that each catching test's first line fits its bug. A timeout, or an error unrelated to the bug, isn't a catch: sharpen the test or its waits, and run again.
- **The description:** if it gains a colon followed by a space, it must be quoted (CLAUDE.md's Conventions).

#### 4.3.9 `kit-bugs` after P2

- **The test command:** `'<python>' -I -m unittest discover -s tests -p 'test_<name>.py'`.
- **The runner:** this checkout's `deliberate_bugs.py`, from the repository's root, on every system.
- **What goes:**
  - the wrapper `unittest_report.py`;
  - the copy of the runner that starts Git Bash;
  - the mirror for bugs on `deliberate_bugs.py`.
- **Bugs on `deliberate_bugs.py` itself:** the runner can apply them. The running runner has already loaded its code, and the tests start the changed file as a new process.
- **Blank lines:** step 1's rule against blank lines in a bugs file goes (`FB-28`, `TE-13`).
- **Until each part is on the branch:** P2's own tasks use the old steps until T2 (Git Bash) and T5 (`unittest`'s lines) are committed, then the branch's runner. Their bugs files have no blank lines until T3 is committed.

#### 4.3.10 Reading the bugs file (`TE-13`)

- A block's text, `old` or `new`, ends at its last line that isn't blank. Blank lines between it and the next marker (`--- old`, `--- new`, `=== `) or the file's end are dropped. A line of only spaces or tabs is blank, as it is between blocks today.
- Blank lines inside a block, between two lines that aren't blank, are kept.
- A block of only blank lines is empty: a `new` one deletes the old text, as an empty `new` does today.
- A bug whose text must end in a blank line takes in the next line too, so that its last line isn't blank.
- Nothing else in the format changes: a `#` line inside a block is still text.

### 4.4 Dependencies

- **Software:** Python's standard library only, in the scripts and the tests. git everywhere, and on Windows Git for Windows, for its Bash. `gh` for `wait_ci.py`, never started by the tests, which use a stand-in.
- **From P1:** `tests/support.py` (`run_script`, `script`, `edit`), unchanged; CI's six jobs; `try-kit` and `kit-bugs`.
- **P3, merged on 2026-12-11:**
  - This repository follows contract 2. P2's branch starts from it, with this phase's HANDOVER.md already holding its "For later phases" section.
  - The installed 0.1.0 stops on a contract-2 repository, so P2's sessions load the kit being built, in the main checkout.
  - The shared files of §4.1 still change only on the lines listed: P4 changes `handover` and the CLAUDE.md template later.

### 4.5 Decisions made in this phase

| ID | Decision | Reason |
|---|---|---|
| P2-D1 | `wait_ci.py` polls `gh run list --json` itself, instead of `gh run watch`. | One `gh` command, whose JSON Python parses: the tests need one stand-in, and no `jq` expression has to pass through a shell. |
| P2-D2 | The runner exits 1 for every kind of failure, and 130 when interrupted. | `TE-5` needs only "non-zero"; each reason already has its own line in the output, which the skill reads. |
| P2-D3 | The toy repository's test commands keep `-B`, apart from the `TE-11` test, which runs without it. | One test pins the bytecode case down; the others don't depend on timing. |
| P2-D4 | The toy repository also holds a real `unittest` test module, run with `python -m unittest`. | CI runs Python 3.9 and the latest, so both forms of `unittest`'s lines are tested on the real thing, not on copied text. |
| P2-D5 | The stand-in for `gh` is a script first on PATH: `gh`, a shell script, on Linux and macOS, and `gh.cmd` on Windows. Both start a Python file that answers from a JSON file of states. | `wait_ci.py` finds `gh` with `shutil.which`, as it will find the real one, so the tests exercise that too. |
| P2-D6 | The pull request opens as a draft in T1, so CI's Windows jobs run on every push. At the end, its description is updated with `gh pr edit --body-file` and it is marked ready with `gh pr ready`, instead of `handover`'s `gh pr create`. | The Windows jobs are this phase's main evidence. The installed `handover` can't use an open pull request yet (`FB-27`, `WF-17` in P4). |

## 5. Security and privacy

As plan §3 says:

- **The runner** changes one file at a time and puts it back, byte for byte. It runs only the command the session gives it, with the Bash that `PHASE_KIT_BASH` names, or the one next to git.
- **`wait_ci.py`** only reads: `git rev-parse` and `gh run list`. It handles no token: `gh` keeps its own sign-in.
- **The tests** never start the real `gh`, and use no network. They write only in their temporary folders, with invented data (`NF-5`).
- **No new dependency.** CI is unchanged.

## 6. Testing

### 6.1 Automated tests

Unless the table says otherwise, the toy repository's test command runs with `-B` (P2-D3).

| Test | Type | Covers |
|---|---|---|
| `test_deliberate_bugs.py`: the two `W-1` tests, without their marks, pass on Windows in both shells | unit, CI | `NF-1`, `TE-2`, `W-1` |
| `PHASE_KIT_BASH` naming a missing file: refused, naming the variable; exit 1; no bug applied; files as before | unit | `NF-1` |
| A command that fails before any bug: `first run: FAILED`, exit 1, no bug's log, files as before | unit | `TE-3` |
| `--by-exit-code`: a bug whose command fails without any report is caught; one that keeps it passing is `NOT CAUGHT` | unit | `TE-9` |
| A bug caught, then a bug that breaks the stand-in's import (no report): the second is "failed with no failing test found", not credited with the first's report | unit | `TE-4` |
| An old failing report left in `reports/` before the run isn't credited | unit | `TE-4` |
| Exit codes: 0 when every bug is caught; 1 with one not caught; 1 with one not applied | unit | `TE-5` |
| Each catching test's first line under the bug's line, from JUnit and from TRX; a timeout's message shown as it is | unit | `TE-6` |
| A report case named like its class, and one named by a file path: "failed with no failing test found", naming the file | unit | `TE-7` |
| A class name that is a file path keeps its file's name | unit | `TE-8` |
| Two bugs on the same file that keep its size, with a command under a second and without `-B`: each caught by its own check; a run of the tests after the restore passes; the restored file's modification time is in a later second than before | unit | `TE-11` |
| `unittest` for real: a bug caught is named `<Class> > <test>`, never `(failures=1)`; a bug that stops the test module from loading is "failed with no failing test found" | unit, on 3.9 and the latest in CI | `TE-12`, `TE-7` |
| A bugs file with blank lines between bugs and between a bug's blocks, and one inside a `new` block: a bug that changes part of a line keeps the line whole and is caught only by its own check; the blank line inside the block is kept | unit | `TE-13` |
| The behaviour P1 tested, unchanged: not caught, not applied, no file, CRLF restored byte for byte, several bugs, `list`, refused bugs files | unit | `TE-1`, `TE-2` |
| `test_wait_ci.py`, with the stand-in `gh`: every run passes (exit 0); one fails (exit 1, and the `--log-failed` hint); no run before the timeout (exit 2); a run in progress, then completed; a second workflow that registers late is waited for; a commit that doesn't exist (exit 2) | unit | `WF-6`, `NF-1`, D-2 |
| CI, all six jobs, with no expected failure left | CI | `NF-1`, `NF-4` |

### 6.2 Manual checks

- **(Claude, before the pull request)** T1's measurements on Daniel's PC, from Git Bash and from PowerShell (Q2).
- **(Claude, before the pull request)** Deliberate bugs on the new tests' targets, `deliberate_bugs.py` and `wait_ci.py`, with `kit-bugs` after P2: the branch's runner, and plain `unittest` as the test command. Each new test is shown able to fail (`TE-1`).
- **(Claude, before the pull request)** `try-kit`, for the changed skills:
  - the `deliberate-bugs` skill's steps on a toy repository with a test command that writes a JUnit report, with the branch's runner;
  - `handover`'s CI wait, run as its new line says, on this phase's own pull request.
- **(Claude, before the pull request)** CI's six jobs pass on the pull request, with the `W-1` marks gone. The tests also run locally in both Windows shells (CLAUDE.md's Checks).
- **(User, before the pull request)** On Daniel's PC, in a VS Code terminal with Git Bash and in one with PowerShell: a deliberate-bugs run on a toy repository Claude prepares, with the command the handover gives. Each bug's line is as expected, and the exit code is 0 (Q3).

## 7. Tasks

In order. Each task takes one working session or less. T1 measures what the design relies on.

| ID | Task |
|---|---|
| T1 | Measure, on Daniel's PC, from Git Bash and from PowerShell, with a throwaway script in the scratchpad: starting `<git>/bin/bash.exe -c` from Python passes a command unchanged, with single and double quotes, `$`, a pipe and a quoted Windows path; `grep` and `tee` are on its PATH; `python` and `git` resolve. Record the results in the handover and settle Q2. Then push the branch and open the draft pull request (P2-D6). |
| T2 | Finding Bash (§4.3.1) and `PHASE_KIT_BASH`; `W-1`'s marks removed; tests. CI's Windows jobs pass on the draft. |
| T3 | The first run, `--by-exit-code` and the exit code (§4.3.2, §4.3.6); a block's trailing blank lines in the bugs file (§4.3.10); tests. |
| T4 | Only the bug's own reports, and each write in a later second (§4.3.3, §4.3.4); tests. |
| T5 | Reading the failing tests: first lines, files that didn't load, file-path class names, console summary lines and `unittest`'s lines (§4.3.5); tests. |
| T6 | `wait_ci.py` and `tests/test_wait_ci.py`; `wait_ci.sh` deleted; `handover`'s two lines. Wait for this phase's own CI with it. |
| T7 | The `deliberate-bugs` skill, the template's Commands row, `kit-bugs` without its wrapper, and CLAUDE.md's lines (§4.1); tried with `try-kit`. |
| T8 | Deliberate bugs on the new tests (§6.2), recorded in the handover; Daniel's check in both shells; the pull request made ready (P2-D6). |

## 8. Done criteria

The checks that must all pass before the phase is merged.

- [x] All tasks done
- [x] The checks in CLAUDE.md pass locally, from Git Bash and from PowerShell, and CI's six jobs pass on the pull request, with no expected failure left
- [x] The manual checks of §6.2 pass, the user's one included
- [x] Each new test is shown able to fail, and the handover lists the bugs and the tests that caught them
- [x] Each changed skill was tried with `try-kit`, and the handover says how
- [x] CLAUDE.md is within its budget
- [x] HANDOVER.md is up to date, with every decision and the pending wiring left for later

## 9. Open questions

| # | Question | Draft assumption |
|---|---|---|

### 9.1 Answered questions

| # | Question | Decision |
|---|---|---|
| Q1 | Does `PHASE_KIT_BASH` work on every system, or only on Windows? D-3, as plan v0.4 had it, left it open. | On every system: the skill says one thing everywhere, and the Linux CI jobs test the variable too. Plan v0.5's D-3 says so. |
| Q2 | Does Git's `bin/bash.exe -c`, started from Python, run a command unchanged, with Git's tools on its PATH, under Git Bash and under PowerShell? | Yes: T1 measured it on Daniel's PC, from both shells, with 14 commands (handover, session log). Before that: yes until T1 measures it, as P1's T8 ran its test command this way from both shells; if it finds a difference, it is recorded, and the design changes through the `deviation` gate. |
| Q3 | Who makes the check that plan §5.2 gives P2: "on Daniel's PC, a deliberate-bugs run works from Git Bash and from PowerShell (User, before the pull request)"? | Both. Claude runs it from its Git Bash and PowerShell tools in T8, then Daniel repeats it in VS Code's terminals, with the commands the handover gives. |
| Q4 | Where does each catching test's first line go (`TE-6`)? | On its own line under the bug's line, indented by two spaces: `<test>: <first line>`, cut at 160 characters. The bug's line stays as it is today. |
| Q5 | §4.3.4 said the runner records the report files before each run, "the first run included". The first run reads no report, only its exit code, so nothing would read that record (P2-D16). | Before each bug's run only: the SPEC follows the code, and nothing observable changes. Daniel agreed at the phase's close. |

## 10. Change log

| Version | Date | Changes |
|---|---|---|
| 0.5 | 2026-12-11 | At the close, Daniel agreed P2-D16 (Q5): §4.3.4's runner records the report files before each bug's run, not before the first run, which reads none. Wording only. |
| 0.4 | 2026-12-11 | `FB-28` triaged with Daniel before T1: accepted as `TE-13` (specification v0.8, plan v0.8), for T3. §2 quotes v0.8 and adds `TE-13`; new §4.3.10; one test in §6.1; T3's scope; §4.3.8 and §4.3.9 say what the skill and `kit-bugs` say about blank lines. |
| 0.3 | 2026-12-11 | After P3's merge, Daniel's decision (plan v0.7): P2 is built in the main checkout, not a worktree, and P4 waits for it. §2.1 quotes plan v0.7; §2.2 takes P3's "For later phases" rows for P2 and `Any`, `FB-28` to triage before T1 among them; §4.4 says P3 is merged. |
| 0.2 | 2026-12-11 | Review: agreed, Ready. Q1 to Q4 answered as drafted; D-3 quoted from plan v0.5, where `PHASE_KIT_BASH` works on every system (Q1). T1 still measures Q2. |
| 0.1 | 2026-12-11 | First draft |
