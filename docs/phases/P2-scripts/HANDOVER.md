# P2 — Scripts on Windows, and the bug runner: Handover

| | |
|---|---|
| **Status** | In progress: all tasks done; pull request [#3](https://github.com/davamix/phase-kit/pull/3) is open |
| **Spec** | [SPEC.md](SPEC.md), version v0.4 |
| **Branch** | `phase/p2-scripts` |
| **Last session** | 2026-12-11 |

This document tracks the phase as it's built. Update it at the end of every session, so the next one can continue from here.

## Prompt to start or continue

Paste this prompt into a new Claude Code session to start or continue the phase. When the phase is done, replace it with "Phase done: no prompt needed."

```text
Start or continue phase P2 (Scripts on Windows, and the bug runner) of phase-kit.

1. Use the phase-kit:phase-start skill for P2. Read only docs/phases/P2-scripts/HANDOVER.md and SPEC.md; they contain everything needed. If "Next steps" starts with a question for me, ask it first.
2. Carry on from "Next steps" in the handover. Work through the tasks in SPEC.md §7 in order, on branch phase/p2-scripts. Commit after each task, once the checks pass.
3. Follow SPEC.md. If something in it is wrong or unclear, follow the review gates in CLAUDE.md: with the deviation gate on, stop and ask me before changing course. Record every decision or deviation in the handover.
4. Notes for this phase:
   - P2 is built in the main checkout, F:\Development\phase-kit, on its branch, as P3 was: P4 waits for P2 (plan v0.7 §6.1). That folder is switched to the phase-kit-dev marketplace, so sessions there load this branch's kit, P2's changed skills included. Documents for main go through a temporary worktree on origin/main.
   - The installed phase-kit 0.1.0 stops on this repository's contract 2. If a session in the main checkout lists no phase-kit skills, check the phase-kit-dev junction first (SPEC §2.2).
   - To try a changed skill on a scratch project, use try-kit's new-session way (SPEC §2.2).
   - Deliberate bugs: the kit-bugs skill as it is now, with this checkout's runner and plain unittest (SPEC §4.3.9).
   - Pull request #3 is open and ready for review: first see whether it was merged or has review comments. After the merge, phase-close closes P2 on main. Until P4, the handover skill would create a second pull request (FB-27): if the description needs changing, use `gh pr edit 3 --body-file` (P2-D6).
   - P2-D16 is marked To review: ask me whether SPEC §4.3.4's wording follows the code.
5. Before the session ends, or once all tasks are done, use the phase-kit:handover skill. When the done criteria pass, it opens the pull request; with the pr gate on, wait for me to merge it.
```

## Current state

All tasks done; pull request [#3](https://github.com/davamix/phase-kit/pull/3) is open and ready for review, with CI passing on its head, `8db14f5`: all six jobs, 72 tests each, no expected failure. The handover's own commit runs CI once more.

- `deliberate_bugs.py` finds Bash (Git Bash on Windows, or `PHASE_KIT_BASH`), runs the tests once before any bug, credits a bug only with its own run's reports, writes each change of a file in a later whole second, shows each catching test's first line, reads `unittest`'s lines, treats files that didn't load as files, drops a block's trailing blank lines, and exits 0 only when every bug was caught. `W-1`'s marks are gone.
- `wait_ci.py` replaces `wait_ci.sh`, and `handover` starts it with Python.
- The `deliberate-bugs` skill, the CLAUDE.md template's Commands row, `kit-bugs` and this repository's CLAUDE.md follow.
- Every check in CLAUDE.md passes from Git Bash and from PowerShell. 47 deliberate bugs, all caught. Daniel's check passed in both VS Code terminals.
- SPEC.md v0.4, `Ready`. One decision is marked `To review`: P2-D16.

## Next steps

1. Daniel reviews pull request [#3](https://github.com/davamix/phase-kit/pull/3). Deal with review comments on the branch; a change to the description goes through `gh pr edit 3 --body-file` (P2-D6).
2. P2-D16: Daniel says whether SPEC §4.3.4's "the first run included" should follow the code (a wording change at the close, no new behaviour) or the code should record the reports before the first run too.
3. After the merge, `phase-close` on `main`: SPEC §9.1's Q2, "Yes until T1 measures it", can say it was measured: yes, from both shells; `W-1` is done; the pending-wiring row for P6 is registered; the "For later phases" rows are completed.
4. `F:\Development\phase-kit-p2-check`, the toy repository of Daniel's check, can be deleted.

## Tasks

The task IDs come from SPEC.md §7.

| Task | Status | Notes |
|---|---|---|
| T1 | Done | Q2 measured: yes, from both shells (session log). Draft pull request [#3](https://github.com/davamix/phase-kit/pull/3) opened. |
| T2 | Done | `find_bash()` in `deliberate_bugs.py`; `W-1`'s marks removed; 3 new tests in `FindingBash` (P2-D8). CLAUDE.md's Checks lose the `W-1` exception (P2-D9). CI's six jobs passed on the draft, 42 tests each, with no expected failure. |
| T3 | Done | The first run, `--by-exit-code`, the exit code, and a block's trailing blank lines dropped (`TE-13`); 9 new tests. A bugs file with no bug is refused (P2-D10). CI's six jobs passed. |
| T4 | Done | Reports compared by size and time before and after each bug's run; each write of a bug's file in a later whole second (P2-D11); 3 new tests (P2-D12). CI's six jobs passed. |
| T5 | Done | Failures read as name, first line, and file or test, from JUnit, TRX and the console, `unittest`'s lines included (P2-D13); 9 new tests, with a real `unittest` module in the toy repository (P2-D4). CI's six jobs passed; `test_unittest_for_real` passed on 3.9's lines and the latest's. |
| T6 | Done | `wait_ci.py`, 9 tests in `tests/test_wait_ci.py` with a stand-in `gh` (P2-D5); `wait_ci.sh` deleted; `handover`'s two lines and CLAUDE.md's `scripts/` line (P2-D14). Details in P2-D15. CI's six jobs passed, waited for with `wait_ci.py` itself. |
| T7 | Done | The `deliberate-bugs` skill rewritten (`TE-10`, `TE-13`); the template's Commands row; `kit-bugs` with plain `unittest` and no wrapper; CLAUDE.md's `kit-bugs` line and Commands row. Tried with `try-kit` (session log). |
| T8 | In review | 47 deliberate bugs on `deliberate_bugs.py` and `wait_ci.py`, all caught (session log). The toy check passed from Claude's Git Bash and PowerShell, then from Daniel's VS Code terminals. Pull request [#3](https://github.com/davamix/phase-kit/pull/3) described and made ready (P2-D6); CI passed. |

## Decisions and deviations

Anything decided during implementation that SPEC.md doesn't say, or that changes it. A change to a requirement goes into SPEC.md, the plan or the specification first. Review: `—` when the decision settles a point SPEC.md left open; `To review` when it was taken with a review gate off, or the user should see it; `Agreed` once they have.

| ID | Date | Decision | Reason | Review |
|---|---|---|---|---|
| P2-D7 | 2026-12-11 | Outside Windows, with no `bash` on PATH, the runner stops with "bash not found on PATH: install it, or set PHASE_KIT_BASH to its full path". An empty `PHASE_KIT_BASH` counts as unset. | SPEC §4.3.1 gives Windows' message only, and says "if set". | — |
| P2-D8 | 2026-12-11 | Besides §6.1's test of a missing file, two tests for finding Bash: Python stands in for Bash through `PHASE_KIT_BASH`, running a command written in Python, so the variable is shown to choose the program on every system; and with an empty PATH, no Bash is found and no bug is applied. | Q1 says the Linux jobs test the variable too; §4.3.1 says a missing Bash applies no bug. | — |
| P2-D9 | 2026-12-11 | CLAUDE.md's Checks lose the `W-1` exception in T2, not T7. | T2 removes the marks, so the line would be wrong from then on. | — |
| P2-D10 | 2026-12-11 | A bugs file with no bug in it is refused: "no bugs in <file>: each bug starts with a '=== <ID>' line", exit 1, for `run` and `list`. | With no bug, "every bug was applied and caught" would hold, and the run would exit 0 having shown nothing (`TE-5`). | — |
| P2-D11 | 2026-12-11 | A write that lands in the same whole second is repeated after the clock's next second, at most three writes in all; then the runner goes on. | Three writes cover a file system with 2-second times, such as FAT. A file timestamped ahead of the clock would otherwise make the runner wait until that time. | — |
| P2-D12 | 2026-12-11 | The toy repository's `src/plants.py` is dated a minute back in `setUp`, so a bug's write never waits; the `TE-11` test touches it first, so both its writes can. The old-report test dates its report 30 seconds ahead, so only the before-and-after comparison keeps it out. | Without it, the waits took the file's tests from 7 s to 44 s (30 s with it). Each test still fails on T3's runner for its own reason. | — |
| P2-D13 | 2026-12-11 | Reading failures, where SPEC §4.3.5 leaves it open: a bug with both tests and files that didn't load is caught by the tests, and its line doesn't name the files; with several files, the line says "files didn't load: a, b"; a first line is cut at 160 characters with no mark. dotnet's console gives no first line, as the SPEC's table has none. | The SPEC gives the one-file form and the cut only. | — |
| P2-D14 | 2026-12-11 | CLAUDE.md's Code structure names `wait_ci.py` in T6, not T7. | T6 deletes `wait_ci.sh`. | — |
| P2-D15 | 2026-12-11 | `wait_ci.py`'s details: `--interval` and `--timeout` take fractions of a second, which the tests use; runs are listed by ID, with one `see why with` line per failed run after them; a run with no conclusion counts as failed; once a run appears there's no time limit, as `gh run watch` had none; "git not found on PATH" and "gh, the GitHub CLI, not found on PATH" end with `CI exit=2`. No test hides `gh`: on Linux it sits next to git, in `/usr/bin`. | SPEC §4.3.7 leaves them open. | — |
| P2-D16 | 2026-12-11 | The runner records the report files before each bug's run, not before the first run, though SPEC §4.3.4 says "the first run included". | The first run reads no report, only its exit code, so that record would never be read. Nothing observable changes. | To review |

## Known issues

- None.

## Pending wiring

Connections to other phases left for later. ID `—` until `phase-close` registers the item in plan §5.4. For: the phase that completes it, or `—` if not chosen yet.

| ID | What | For |
|---|---|---|
| — | The specification's §4.2 and §6 describe 0.1.0's scripts and name `wait_ci.sh`, which P2 replaces with `wait_ci.py`. P6 brings them to 0.2.0 with the release, as it does the README and the CHANGELOG. | P6 |

## For later phases

What this phase leaves for a later one: a decision, a limit, something left out of scope, a pitfall. `handover` adds items as they come up, `phase-close` completes the section, and `phase-docs` reads it when it writes a later phase's documents. For: a phase ID, several (`P4, P5`), or `Any`. What: the knowledge itself, in a sentence or two. Where: the exact place that says more, a file and section, or an ID.

| For | What | Where |
|---|---|---|
| P4 | Until `WF-17`, the `handover` skill creates a pull request even when one is open as a draft. P2 updated its draft with `gh pr edit --body-file`, then `gh pr ready`; marking it ready started no CI run. `handover`'s CI wait is now `<python> -I "${CLAUDE_PLUGIN_ROOT}/scripts/wait_ci.py"`: P4 keeps that line as it changes the skill. | P2-D6; SPEC §4.2 |
| P4, P5 | The CLAUDE.md template's Commands table now holds one row, for the test command that writes a report for deliberate bugs (`TE-10`). A skill that fills in Commands keeps it, with the project's command. | `plugins/phase-kit/templates/PROJECT_CLAUDE.md`; SPEC §4.2 |
| Any | Deliberate bugs on this repository: `kit-bugs` as it is, this checkout's runner on plain `unittest`, filtered with `-k` to the classes that can catch each group, so a group of 15 bugs takes minutes. Bugs files may have blank lines now. Never run the tests while a bug run changes a script they start. | `.claude/skills/kit-bugs`; session log, T8 |
| Any | `test_deliberate_bugs.py` takes about a minute: each restore after a quick command waits for the clock's next second (`TE-11`). A new test there dates its toy files back, as `setUp` does, unless it tests the waits. | P2-D12 |
| Any | A `claude -p` session for `try-kit` allowed `Bash(python *)` can't run `python …; echo $?`: a compound command needs its own approval. Ask the session for the output only, and check the exit code by rerunning the command. | Session log, T7 |

## How to verify

- The tests: `python -I -m unittest discover -s tests -v` from the repository's root, in Git Bash and in PowerShell (`python3` on Linux).
- The documents: `python -I plugins/phase-kit/scripts/check_docs.py`.
- Daniel's check (SPEC §6.2, Q3), from `F:\Development\phase-kit-p2-check\toy`:
  - Git Bash: `python -I /f/Development/phase-kit/plugins/phase-kit/scripts/deliberate_bugs.py run ../bugs.txt ../out-gitbash 'python -I -B run_checks.py --junit reports/junit.xml' --results 'reports/*.xml'; echo "exit=$?"; git status --short`
  - PowerShell: `python -I F:\Development\phase-kit\plugins\phase-kit\scripts\deliberate_bugs.py run ..\bugs.txt ..\out-pwsh 'python -I -B run_checks.py --junit reports/junit.xml' --results 'reports/*.xml'; "exit=$LASTEXITCODE"; git status --short`
  - Expected: `first run: passed`; `water-day-excluded` caught by `check_needs_water_on_the_day`, `days-off-by-one` by `check_days_until_watering`, `no-clamp` by `check_never_negative`, `label-brackets` by `check_label`, each with its `AssertionError` line under it; `caught 4 of 4`; `exit=0`; no file changed. Passed in both, on 2026-12-11.
- CI on the pull request: `python -I plugins/phase-kit/scripts/wait_ci.py` from the repository's root, which waits for `HEAD`'s runs and ends with `CI exit=0`.

## Session log

Newest first.

### 2026-12-11, P2's first session

- The end, with `handover`: Daniel's check passed in his VS Code terminals with Git Bash and with PowerShell, with the same output as Claude's (4 of 4 caught, exit 0, `toy` left clean). Then every check in CLAUDE.md, on `8db14f5`, from Git Bash and from PowerShell: both `check_docs.py` runs 0 errors and 0 warnings; both validations passed; no positional parameters; 72 tests passed in each shell, with no expected failure. Pull request #3's description rewritten with `gh pr edit 3 --body-file` and the draft marked ready with `gh pr ready 3` (P2-D6). CI on `8db14f5`, waited for with `wait_ci.py` as `handover`'s new line says: `run 48786803647 (CI) for 8db14f5: success`, `CI exit=0`; all six jobs passed, 72 tests each.
- Decision to review: P2-D16 (SPEC §4.3.4's "the first run included").
- Left behind: `F:\Development\phase-kit-p2-check`, the toy repository of Daniel's check, and its output folders; nothing in this repository, no device, no service. The `try-kit` scratch project was deleted, and its `claude -p` session saved no memory notes.
- `FB-28` triaged with Daniel before the phase started: accepted as `TE-13`, for T3 (specification v0.8, plan v0.8, SPEC v0.4, all on `main`). P2 marked in progress on `main`; branch created in the main checkout.
- T1, the measurements for Q2, on Daniel's PC with Python 3.12.8 and Git 2.47.1.windows.1. A throwaway probe in the session's scratchpad found Bash as SPEC §4.3.1 says, then ran 14 commands the way the runner runs them: `[<bash>, "-c", <command>]`, no stdin, output to a log read as UTF-8. Run from Git Bash and from PowerShell, with the same result:
  - `git --exec-path` is `C:/Program Files/Git/mingw64/libexec/git-core`; three folders up, `bin/bash.exe` exists.
  - All 14 commands passed from both shells: single and double quotes; `$` expanded in double quotes and kept in single quotes; a pipe into `grep`; backslashes inside quotes; a quoted Windows path with spaces, with backslashes in double or single quotes, and with forward slashes; `grep` and `tee` on PATH; a glob; a double quote inside the command; exit code 3 passed through; UTF-8 output; `python` resolves to the caller's own Python; `git` resolves.
  - `shutil.which("bash")` differs by shell: from PowerShell it is `C:\windows\system32\bash.EXE`, WSL's launcher; from Git Bash, Git's `usr\bin\bash.EXE`. Neither is what a bare `bash` starts (P1 measured System32's in both), so the runner never looks Bash up by name on Windows, as D-3 says.
  - Q2 settled: yes. Git's `bin/bash.exe -c`, started from Python, runs a command unchanged from both shells, with Git's tools on its PATH. The design stands; `phase-close` records Q2 as measured.
- T2: the runner finds Bash as SPEC §4.3.1 says, before it creates the output folder. The tests were written first and run on the old runner, where all 5 failed for the expected reason (`TE-1`): the 2 `W-1` tests and the `PHASE_KIT_BASH` test got "failed with no failing test found" from WSL's launcher, and the other 2 found no message. With the change, the 12 tests of `test_deliberate_bugs.py` pass from Git Bash and from PowerShell. T8 still runs deliberate bugs on `find_bash()`.
- T3: tests first again. On T2's runner, 8 of the 9 new tests failed for the expected reason (`TE-1`). The ninth, `test_every_bug_caught_exits_0`, can't fail on a runner that always exits 0: T8's deliberate bugs cover it. A side effect of `TE-13`: the last bug of a bugs file that ends with a newline no longer gains a trailing newline in its new text. With the change, the 51 tests pass from Git Bash and from PowerShell.
- T4: tests first. On T3's runner, all 3 new tests failed in each of three runs: the bug with no report was credited with the previous bug's report, so was the old report, and the bytecode test saw `flipped` NOT CAUGHT or `plus` caught by `flipped`'s check. With the change, they passed three runs in a row, and the 54 tests pass from Git Bash and from PowerShell (36 s: each restore after a quick command waits for the next second).
- T5: tests first. The toy repository's stand-in runner gained `--trx`, `--classname` and `--unloaded class|path`, with messages on its checks, and the repository a real `unittest` module, `unit_tests/test_plants.py`, with a subtest. On T4's runner, all 9 new tests failed for their own reason: no first lines, `py > check_needs_water`, files read as tests, and `caught by (failures=1)` (`FB-26`). With the change, the 63 tests pass from Git Bash and from PowerShell on Python 3.12; there's no 3.9 on the PC, so CI's 3.9 jobs check `unittest`'s older lines.
- T6: `wait_ci.py` written from SPEC §4.3.7, then its 9 tests, which passed at once from Git Bash and from PowerShell (on Windows through the stand-in's `gh.cmd`): T8's deliberate bugs show they can fail. The 72 tests pass from both shells. Then the phase's own CI, waited for as `handover`'s new line says, `<python> -I "${CLAUDE_PLUGIN_ROOT}/scripts/wait_ci.py"`, from PowerShell, in the background: `run 48763988014 (CI) for 1572d32: success`, `CI exit=0`.
- T7: the `deliberate-bugs` skill (SPEC §4.3.8): each test's own state, the test command from Commands, the bugs file's blank and `#` lines, the first run, `--by-exit-code`, the shell, the timing, first lines to check against each bug, the exit code. `kit-bugs` as SPEC §4.3.9 says, its wrapper deleted. Both descriptions loaded, so their YAML parses; CLAUDE.md is 10.1 KB.
  - Tried with `try-kit`, the new-session way: the sample project, with a toy `src/plants.py` and a stand-in checker whose `--junit` option writes a report, then `claude -p` there with `--plugin-dir` and `--add-dir` on this checkout's kit, asked to follow the skill. It filled the template's placeholder Commands row with `python -I -B run_checks.py --junit reports/junit.xml`, with `--results 'reports/*.xml'`; wrote 4 bugs, with blank lines between bugs and `#` lines after each `===` line; and ran the branch's runner. All 4 were caught, each by its own check only, with first lines that fit (`AssertionError: 4 days until watering, expected 5` for an off-by-one). It checked each first line against its bug, as step 6 asks. Rerun by hand: the same output, exit 0, `git status` showing only its CLAUDE.md row. It added `-B` because the scratch project tracked a `.pyc` by mistake; nothing in the skill was unclear.
- T8, deliberate bugs with `kit-bugs` as it now is: this checkout's runner, from Git Bash, with plain `unittest` filtered with `-k` to the classes that can catch each group. Bugs files with blank lines between bugs (`TE-13`). 47 bugs, all caught, each group's run exiting 0 and leaving `git status` clean; each catching test's first line fits its bug. Every new test is named in at least one "caught by" line.
  - Finding Bash (`FindingBash`, `Results`): D1 `PHASE_KIT_BASH` ignored, caught by `test_phase_kit_bash_names_the_program_that_runs_the_command` and `..._naming_a_missing_file_is_refused`; D2 a missing file accepted, by the latter; D3 two folders up instead of three, and D4 a bare `bash`, by every test that runs a command (the `W-1` tests among them; D4's first lines show WSL's `execvpe(/bin/bash) failed`); D5 another message, by `test_with_no_bash_to_find_no_bug_is_applied`; D6 Bash found after the output folder, by the missing-file and no-Bash tests.
  - The bugs file, the first run, the exit code (`BugsFiles`, `FirstRun`, `ExitCode`): D7 trailing blank lines kept, by `test_blank_lines_that_end_a_block_are_not_part_of_the_bug`; D8 an empty bugs file accepted, by `test_a_bugs_file_with_no_bug_is_refused`; D9 a failed first run goes on, and D10 exits 0, by `test_a_command_that_fails_before_any_bug_applies_no_bug`; D11 `--by-exit-code` ignored, by `test_by_exit_code_a_failing_command_without_tests_catches_a_bug`; D12 always exit 0, by `test_a_bug_not_caught_exits_1`, `..._not_applied_exits_1` and both `--by-exit-code` tests; D13 always exit 1, by `test_every_bug_caught_exits_0` and the blank-lines test.
  - Own reports and waits (`OwnReports`, `Timestamps`): D14 every report read, by both `OwnReports` tests; D15 no wait, D16 the same second taken as later, D17 the restore written without waiting and D18 the bug written without waiting, each by `test_python_never_runs_a_bugs_bytecode_after_its_file_is_restored` (`flipped: NOT CAUGHT`, or a run after the restore using a bug's bytecode).
  - Reading failures (`ReadingFailures`): D19 no first lines, by the 6 tests that check them; D20 no cut, by `test_a_long_first_line_is_cut_at_160_characters`; D21 no file rule, by both file tests; D22 only the whole class name, by `test_a_case_named_like_its_class_...`; D23 a path is a test, by `test_a_case_named_by_a_file_path_...`; D24 a path class keeps its last dotted part, and D25 `\` not split, by `test_a_class_name_that_is_a_file_path_keeps_its_files_name` (each subtest); D26 TRX's message not read, by the TRX test; D27 JUnit's message not read, by the 4 JUnit first-line tests; D28 the summary line read (`(failures=1)`), D29 `unittest`'s lines not read, D30 3.11's test part kept as the class, D31 `_FailedTest` read as a test, D32 the first frame taken for the exception and D33 the console never read, each by `test_unittest_for_real`.
  - `wait_ci.py` (`WaitCiTest`): W1 one read is enough, by the late-workflow test and `test_every_run_passes`; W2 one finished run is enough, by the late-workflow test; W3 `skipped` fails, by `test_every_run_passes`; W4 only `failure` fails, by the cancelled test; W5 no hint, by both failure tests; W6 a failure exits 0, by the 3 failure tests; W7 never gives up, by the no-run and failing-`gh` tests (timed out); W8 `gh`'s message dropped, and W9 a failing `gh` not seen, by the failing-`gh` test; W10 an 8-character SHA, by 6 tests; W11 the commit not resolved, by `test_a_commit_that_does_not_exist`; W12 `--commit` not passed, by `test_a_commit_given_by_name` and `test_every_run_passes`; W13 runs in reverse, by 3 tests; W14, added because `test_a_run_in_progress_is_waited_for` was caught only by W10, a run in progress taken as finished, by that test and the late-workflow test.
- T8, the toy check (SPEC §6.2, Q3), run first by Claude from its Git Bash and PowerShell tools, with the commands in "How to verify": the same output in both, each bug caught by its own check with its `AssertionError` line, `caught 4 of 4`, exit 0, `toy` left clean.

### 2026-12-11, after P3's close

- Daniel's decision: P2 starts now, built in the main checkout, and P4 waits for it (plan v0.7). SPEC v0.3 says so, and takes P3's "For later phases" rows for P2 and `Any`. `FB-28` is triaged first, in P2's first session.

### 2026-12-11

- Done: SPEC.md v0.1 and this handover written, with `phase-docs`, after the triage of `FB-26` and `FB-27` (specification v0.7, plan v0.4). Then the SPEC's review: Q1 to Q4 answered as drafted, D-3 clarified in plan v0.5 (Q1), SPEC v0.2 `Ready`.
- Notes: Daniel asked to review P3's SPEC too before either phase starts.
