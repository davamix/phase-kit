# P1 — Test harness: Handover

| | |
|---|---|
| **Status** | Done. Merged in pull request [#1](https://github.com/davamix/phase-kit/pull/1) on 2026-12-10. |
| **Spec** | [SPEC.md](SPEC.md), version v0.4 |
| **Branch** | `phase/p1-test-harness` |
| **Last session** | 2026-12-10 |

This document tracks the phase as it's built. Update it at the end of every session, so the next one can continue from here.

## Prompt to start or continue

Phase done: no prompt needed.

## Current state

Merged into `main` in pull request [#1](https://github.com/davamix/phase-kit/pull/1) on 2026-12-10, as `97670e7`. SPEC.md v0.4; all done criteria pass.

- **Tests:** `tests/` has 31: 21 for `check_docs.py`, 9 for `deliberate_bugs.py` and 1 for line endings. They run as users run the scripts: as subprocesses, on a sample project, Plant Water, that `tests/sample_project.py` builds from the kit's templates. On Windows, the 2 tests that need `deliberate_bugs.py` to run its test command fail as expected (`W-1`).
- **CI:** `.github/workflows/ci.yml`, six jobs. On the branch's last code commit, `f754a1c`, run 48638216519 passed in all six:
  - Ubuntu 24.04 with Python 3.9.25, and Ubuntu 26.04 with 3.15.2: all 31 tests pass.
  - Windows, in Git Bash (`C:\Program Files\Git\bin\bash.EXE`) and in PowerShell 7, with 3.9.13 and 3.15.2: 29 pass, 2 fail as expected.
  - The search for positional parameters runs in the four Bash jobs. The line-endings test passes on Windows, where `core.autocrlf` is on (`NF-8`).
- **Deliberate bugs:** 29, all caught, and every new test failed on at least one (session log).
- **Elsewhere:**
  - `.gitattributes` keeps LF everywhere.
  - `try-kit` (`SK-1`) is in `.claude/skills/`.
  - CLAUDE.md lists the tests, CI and the skill, at 9.3 KB of its 12 KB.
  - Loading the kit being built in VS Code is in SPEC.md §9.1, Q2.

## Next steps

None for P1.

The phases that can start now, with every dependency `Done` in plan §5.1: P2 (Scripts on Windows, and the bug runner) and P3 (Contract 2). Plan PQ-3 runs them in parallel, each in its own worktree. Neither has its SPEC.md and HANDOVER.md yet: `phase-docs` writes them.

## Tasks

The task IDs come from SPEC.md §7.

| Task | Status | Notes |
|---|---|---|
| T1 | Done | (a) on the runners, (b) with Daniel: see Current state. |
| T2 | Done | The builder fills each template's header rows and the tables under given headings, and stops with `TemplateChanged` when a template no longer has them. |
| T3 | Done | 21 tests: the templates and the sample project pass, with LF and CRLF; `--list-assumed`; each of the 17 errors and warnings, with its exit code. |
| T4 | Done | 9 tests. The mark `needs_the_test_command` is on the 2 whose result needs the command to run: caught, and not caught. The others don't start it, or check only the restore, which works either way. |
| T5 | Done | Six jobs pass on [#1](https://github.com/davamix/phase-kit/pull/1), a draft until the phase is done. |
| T6 | Done | `* text=auto eol=lf`. The renormalisation changed nothing: all 38 tracked files were already LF in git; only working copies made with `core.autocrlf` had CRLF. The new test failed on Daniel's CRLF working copy, listing the 29 files, and passes once it was refreshed with `git rm -r --cached .` and `git reset --hard`, on a clean tree. |
| T7 | Done | Tried as its steps say, on 2026-12-10: see the session log. |
| T8 | Done | 29 bugs, all caught; each of the 31 new tests failed on at least one, or on a CRLF working copy (P1-D8). See the session log. |

## Decisions and deviations

Anything decided during implementation that SPEC.md doesn't say, or that changes it. A change to a requirement goes into SPEC.md, the plan or the specification first. Review: `—` when the decision settles a point SPEC.md left open; `To review` when it was taken with a review gate off, or the user should see it; `Agreed` once they have.

| ID | Date | Decision | Reason | Review |
|---|---|---|---|---|
| P1-D5 | 2026-12-10 | `W-1`'s marks are needed: the `deliberate_bugs.py` tests whose result depends on the test command running are marked as expected to fail on Windows. | T1(a): from Python, a bare `bash` is WSL's launcher on the Windows runners, from both shells, and on Daniel's PC. | — |
| P1-D6 | 2026-12-10 | The Linux 3.9 job runs on `ubuntu-24.04`, and CI uses `checkout@v7` and `setup-python@v7`: SPEC v0.3, Q3. | T1(a): Ubuntu 26.04 has no Python 3.9; v4 and v5 target the deprecated Node 20. | Agreed |
| P1-D7 | 2026-12-10 | The kit being built is loaded through a second marketplace, `phase-kit-dev`, whose plugin is a junction to the checkout, and is switched on per project with the CLI's `--scope local` (SPEC v0.4, Q2). | One user can't register two marketplaces with the same name, so the checkout's own `phase-kit` marketplace would replace the installed one for every project. The extension has no per-folder plugin setting, and its `/plugins` dialog changes the user scope only. | — |
| P1-D8 | 2026-12-10 | T8's deliberate bugs ran on Windows with a scratch copy of the kit's runner whose only change starts `C:/Program Files/Git/bin/bash.exe` by its full path. The test command was a scratch wrapper that runs `unittest` and prints `FAILED <test id>` per failure, a console line the runner reads. The bugs on `deliberate_bugs.py` ran in a scratch mirror of the repository whose target also starts Git Bash and whose tests carry no `W-1` mark. | The kit's runner can't start a test command on Windows (`FB-1`), and `unittest` writes neither a JUnit report nor a console line the runner knows. Behind the `W-1` mark, a bug can't make the two marked tests fail on Windows. Re-running the bugs on Linux in CI would need another probe branch. | Agreed |

## Known issues

- `deliberate_bugs.py` starts a bare `bash`, which on Daniel's PC and on GitHub's Windows runners is WSL's launcher (`FB-1`), so on Windows it can't run a test command. P2 fixes it; until then its tests carry `W-1`'s marks on Windows (P1-D5). T1 measured these facts for P2's fix (D-3):
  - On `windows-latest`, Windows Server 2025 (image `win25-vs2026`), `C:\Windows\System32\bash.exe` is WSL's launcher, with no Linux distribution installed. Windows looks in System32 before PATH, so a bare `bash` from Python starts it under Git Bash and under PowerShell alike; it exits 1.
  - `git --exec-path` is `C:/Program Files/Git/ucrt64/libexec/git-core` on the runners and `C:/Program Files/Git/mingw64/libexec/git-core` on Daniel's PC. On both, Git Bash is `C:/Program Files/Git/bin/bash.exe`, three folders above it.
- `deliberate_bugs.py` misreads Python's `unittest`: its summary line `FAILED (failures=1)` is taken for a test's name (`FB-26`, to triage). Deliberate bugs on this repository's tests need a test command that prints `FAILED <test id>` per failure, as T8 used (P1-D8).
- `ubuntu-latest` is Ubuntu 26.04, which has no Python 3.9, so CI's Linux 3.9 job runs on `ubuntu-24.04` (SPEC Q3). It must move when GitHub retires that image.

## Pending wiring

Connections to other phases left for later. ID `—` until `phase-close` registers the item in plan §5.4. For: the phase that completes it, or `—` if not chosen yet.

| ID | What | For |
|---|---|---|
| W-1 | T1 found that a bare `bash` isn't Git Bash on GitHub's Windows runners, so the `deliberate_bugs.py` tests that need the test command to run are marked as expected to fail on Windows (P1-D5). P2 removes the marks. | P2 |

## For later phases

What this phase leaves for a later one: a decision, a limit, something left out of scope, a pitfall. `handover` adds items as they come up, `phase-close` completes the section, and `phase-docs` reads it when it writes a later phase's documents. For: a phase ID, several (`P4, P5`), or `Any`. What: the knowledge itself, in a sentence or two. Where: the exact place that says more, a file and section, or an ID.

Filled when this repository moved to contract 2, in P3, from P1's documents, with Daniel's agreement.

| For | What | Where |
|---|---|---|
| P2 | On Windows, a bare `bash` is WSL's launcher; Git Bash is three folders above `git --exec-path`, then `bin/bash.exe`. | [Known issues](#known-issues), P1-D5 |
| P2 | P1's deliberate bugs ran with a `unittest` wrapper and a runner that starts Git Bash. | P1-D8; the `kit-bugs` skill |
| P2 | `wait_ci.sh` has no tests: P2 tests `wait_ci.py`. | [SPEC.md, Out of scope](SPEC.md#out-of-scope) |
| P3 | The kit being built loads in VS Code through the `phase-kit-dev` junction. A session in another worktree loads the working copy the junction points to. | [SPEC.md Q2](SPEC.md#91-answered-questions), P1-D7 |
| P5 | A project's `.gitattributes` (`DO-10`) is P5's; the kit's own is `* text=auto eol=lf`. | [SPEC.md, Out of scope](SPEC.md#out-of-scope); T6 in [Tasks](#tasks) |
| Any | CI's Python 3.9 job on Linux runs on `ubuntu-24.04`, the last Ubuntu with 3.9: move it when GitHub retires that image. | [SPEC.md Q3](SPEC.md#91-answered-questions) |

## How to verify

- The tests: `python3 -I -m unittest discover -s tests -v` from the repository's root (`python` on Windows): 31 run; on Windows, 2 fail as expected.
- The sample project: `python3 -I tests/sample_project.py <folder>`, with `<folder>` outside the repository, then `python3 -I plugins/phase-kit/scripts/check_docs.py --root <folder>`: no error, no warning.
- CI: the six jobs of the pull request's last run, with `gh pr checks 1`.
- The kit being built in VS Code: in a folder switched to it as CLAUDE.md's Commands say, a new session lists the nine skills when `/phase-kit` is typed.

## Session log

Newest first.

### 2026-12-10 (close)

- Pull request #1 merged on 2026-12-10, as `97670e7`; the phase closed with `phase-close`: done in plan §5.1, `SK-1` done in plan §7, SPEC §8 ticked. `W-1` stays open, for P2.
- Skills review, all agreed with Daniel: a new project skill, `kit-bugs` (`SK-2`), for deliberate bugs on this repository's tests, with T8's `unittest` wrapper beside it; a step in `try-kit` to see which copy of the kit a session loaded; a line in CLAUDE.md's Conventions on quoting a SKILL.md's description. Kit feedback: `FB-27`, registered for triage.

### 2026-12-10, implementation

- Done: the SPEC's review (v0.2: `FB-25` registered, accepted as `TE-11` for P2, specification v0.6, plan v0.3), then T1 to T8. T1 gave SPEC v0.3 (Q3) and v0.4 (Q2). Pull request #1 opened as a draft at T5, then made ready with its full description. `FB-26` registered.
- T1(a): a probe workflow on the branch `probe/p1-t1`, run 48626831290; the branch was deleted once its runs were read. T1(b): with Daniel, in VS Code, extension 2.1.341.
- Tried, `try-kit` (`SK-1`), following its steps in this session:
  - The sample project was built in the session's scratchpad, and `check_docs.py` from the checkout found no error and no warning on it.
  - `claude --plugin-dir <checkout>/plugins/phase-kit` was started in it, with a temporary marker in `phase-docs`'s description, reverted afterwards. The session got the checkout's description; without the option, it got the installed 0.1.0's.
  - The scratch folder was deleted. The VS Code way was tried in T1(b). `claude -p` in this repository gets `try-kit`'s description, so its frontmatter parses.
- Tests: on Windows from Git Bash and from PowerShell, 29 pass and 2 fail as expected. In CI, on Ubuntu, all 31 pass, and on Windows in both shells, 29 pass and 2 fail as expected.
- Deliberate bugs, as P1-D8 says, one at a time, each file restored byte for byte. On `check_docs.py`, 19 bugs, all caught; the tests of `test_check_docs.py` that caught each:
  - B1, no "missing heading" error: `test_a_renamed_heading`.
  - B2, no "used twice" error: `test_a_repeated_requirement_id`, `test_a_repeated_task_id`.
  - B3, the Source check never runs: `test_a_source_that_is_not_one_of_the_four`.
  - B4, the discarded check inverted: `test_a_discarded_id_still_listed_as_a_requirement`, both "sample project passes" tests, and the three warning tests, through their exit code.
  - B5, no coverage warning: `test_a_requirement_no_phase_covers`.
  - B6, only `Done` phases need their folder: `test_a_phase_in_progress_without_its_folder`.
  - B7, the "Depends on" column misnamed: `test_a_dependency_on_a_phase_that_is_not_listed`.
  - B8, the wiring "For" column not checked: `test_a_wiring_item_for_a_phase_that_is_not_listed`.
  - B9, the wiring status never checked: `test_a_wiring_status_that_is_not_valid`.
  - B10, only older contract versions refused: `test_a_kit_row_on_another_contract_version`.
  - B11, the unlisted-folder check inverted: `test_a_phase_folder_the_plan_does_not_list`, both "sample project passes" tests.
  - B12, handover wiring IDs never checked: `test_a_handover_wiring_id_not_in_the_plan`.
  - B13, the "Review" column misnamed: `test_a_handover_review_value_that_is_not_valid`.
  - B14, columns compared in any order: `test_a_table_with_its_columns_swapped`.
  - B15, gates never checked: `test_a_review_gate_that_does_not_exist`.
  - B16, the budget in MB: `test_claude_md_over_its_budget`.
  - B17, CRLF read as two line breaks: `test_sample_project_passes_with_windows_line_endings`.
  - B18, the templates folder misnamed: `test_templates_pass`.
  - B19, "To Review" for "To review": `test_list_assumed_lists_what_was_taken_without_review`.
- On `deliberate_bugs.py`, 10 bugs, all caught; the tests of `test_deliberate_bugs.py` that caught each:
  - D1, the class name dropped: `test_a_bug_a_check_catches`.
  - D2, "not caught" in lower case: `test_a_bug_no_check_catches`.
  - D3, old text accepted when found more than once: `test_a_bug_whose_old_text_is_not_there_once`.
  - D4, a missing file not noticed: `test_a_bug_for_a_file_that_does_not_exist`, `test_a_run_of_several_bugs_leaves_every_file_as_it_was`.
  - D5, a bug's text not matched to CRLF: `test_a_file_with_windows_line_endings_is_restored_byte_for_byte`. For this, T8 gave that test a two-line bug; with one line, the conversion was never used.
  - D6, the restore drops CR: the CRLF test, the several-bugs test, and both marked tests.
  - D7, `.original` files left behind: the same four.
  - D8, `list` without its tab: `test_list_gives_each_bug_and_its_file`.
  - D9, repeated IDs accepted: `test_a_repeated_bug_id_is_refused`.
  - D10, a `--- new` block first crashes instead of being refused: `test_a_new_block_without_its_old_block_is_refused`.
- `test_line_endings.py` failed on Daniel's CRLF working copy before T6 refreshed it, listing 29 files.
- What the session left on Daniel's PC:
  - `F:\Development\phase-kit-dev`, the `phase-kit-dev` marketplace, kept on purpose. Its `plugins\phase-kit` is a junction to this checkout's; remove the junction with `cmd /c rmdir` before deleting the folder.
  - In the user settings, `phase-kit@phase-kit` is enabled, as before; it was off for a few minutes in T1(b), and was put back. `phase-kit@phase-kit-dev` is installed but disabled.
  - `F:\Development\phase-kit-try`, an empty git repository switched to the kit being built: kept for later tries, or delete it.
  - This working copy was refreshed with LF line endings in T6.
  - Scratch files are in the session's scratchpad only.

### 2026-12-10

- Done: SPEC.md v0.1 and this handover written, with `phase-docs`.
- Notes: the phase waits for the SPEC's review (the `phase-spec` gate is on).
