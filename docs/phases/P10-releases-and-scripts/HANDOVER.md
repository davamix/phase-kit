# P10 — Releases, and the scripts: Handover

| | |
|---|---|
| **Status** | Done. Merged in pull request [#11](https://github.com/davamix/phase-kit/pull/11) on 2026-12-20. |
| **Spec** | [SPEC.md](SPEC.md), version v0.4 |
| **Branch** | `phase/p10-releases-and-scripts` |
| **Last session** | 2026-12-20 |

This document tracks the phase as it's built. Each task's commit updates the task's row and "Next steps", and the end of every session the rest, so the next one can continue from here.

## Prompt to start or continue

Phase done: no prompt needed.

## Current state

Merged into `main` on 2026-12-20, at `b556f09`. Pull request [#11](https://github.com/davamix/phase-kit/pull/11) passed CI's six jobs on its last commit, `2ae08ef`: Ubuntu, and Windows in Git Bash and in PowerShell, each with Python 3.9 and the latest. CI passed again on `main` at the merge. Daniel merged it; no decision was `To review`. Both of his checks for the review passed (session log). All nine tasks are done, on SPEC.md v0.4.

- **What was built:** CONTRACT.md §6, §9 and §10 and the four templates say the new rules. `check_docs.py` finds a merge's conflict markers, and lists each assumed item whole. `deliberate_bugs.py` writes its results to `results.txt` too. `release` shows whether the version fits and what nobody has reviewed, checks the tag and the published notes, and has a first release's case. `project-init` keeps personal data out of every project, and a brief out of a public one. `doc-review` puts a question about the specification there first. `phase-close` gives a release's local date, CI's result with its commit, and puts right the rows of earlier phases.
- **Checks,** on Windows 11 with Python 3.12.8: the templates and the documents with no error or warning, contract 2; both plugin validations; no positional parameter; 95 of 95 tests, from Git Bash and from PowerShell 7.6.11. CLAUDE.md didn't change: 10.3 KB of its 12.
- **The tries** of SPEC §4.3.7 all pass, in new sessions that loaded this branch's kit (session log): nine, with two repeats after one fault (P10-D13).
- **The search of SPEC §6.2:** no place in CONTRACT.md, the templates or the skills limits the rule on personal data to a public project (`NF-5`), and none names a stack's tool, apart from the report and console formats that the runner reads (`EX-1`).
- **Daniel's check** before the pull request is made (session log).

## Next steps

None for P10.

P11, "Release 0.3.0", can start now: P8, P9 and P10, on which it depends, are `Done`. It has no SPEC.md or HANDOVER.md yet: `phase-docs` writes them. The findings of P10's tries, `FB-128` to `FB-134`, are triaged: all seven are accepted, and P11 fixes them first (specification v0.25, plan v0.25).

## Tasks

The task IDs come from SPEC.md §7. Status: `To do`, `In progress`, `Blocked`, `In review` (the last task, while the pull request is open) or `Done`.

| Task | Status | Notes |
|---|---|---|
| T1 | Done | CONTRACT.md §6, §9 and §10, and the templates of the acceptance record, CLAUDE.md, the specification and the brief, with the wording of SPEC §4.2. Every check passes, 79 of 79 tests. |
| T2 | Done | `check_docs.py`: `check_conflicts`, before every other check, and `--list-assumed` without its cut. 9 new tests, 18 deliberate bugs, all caught. Every check passes, 88 of 88 tests, from Git Bash and from PowerShell 7. |
| T3 | Done | `deliberate_bugs.py` writes `results.txt`, and the `deliberate-bugs` skill names it. 7 new tests, 15 deliberate bugs, all caught, and a run interrupted by a real Ctrl+C. Every check passes, 95 of 95 tests, from Git Bash and from PowerShell 7. |
| T4 | Done | `release`: the introduction, "Before", steps 4, 6, 7 and 8, and the notes template. `phase-close`: the release's local date, in steps 1 and 3. The date's command gives 2026-12-15 for `v0.2.0` from both shells. Every check passes, 95 of 95 tests. Tried in T8. |
| T5 | Done | `project-init`: steps 1, 2, 4, 5, 8 and 9. Every check passes, 95 of 95 tests. Tried in T7. |
| T6 | Done | `doc-review`: steps 2, 3 and 8. `phase-close`: "Current state", "For later phases" and "Session log" in step 3, and the report. Every check passes, 95 of 95 tests. Tried in T7 and T8. |
| T7 | Done | The five tries pass: 2, 4 and 5 at once, 1 and 3 in their repeat, after the fix of their one fault (SPEC v0.3, P10-D13). Daniel's check is made. |
| T8 | Done | Plant Water 1.1.0 is released on the try repository, and P8 closed there. The first release, beside it, passes too. No fault, and nothing to try again. |
| T9 | Done | `try-kit`'s text; the search of SPEC §6.2; `FB-127` to `FB-134` in the register, plan v0.24 and SPEC v0.4, on `main`. Daniel merged the pull request. |

## Decisions and deviations

Anything decided during implementation that SPEC.md doesn't say, or that changes it. A change to a requirement goes into SPEC.md, the plan or the specification first. Review: `—` when the decision settles a point SPEC.md left open, and it stays `—` after any review; `To review` when it was taken with a review gate off, or the user should see it; `Agreed` once they have, which their merge of the pull request says too. A decision that SPEC.md takes over keeps its row, which names the SPEC version that holds it.

| ID | Date | Decision | Reason | Review |
|---|---|---|---|---|
| P10-D13 | 2026-12-20 | A brief that stays out goes into `.gitignore` when the session may not write git's local exclude file (SPEC v0.3, Q4 and P10-D6). | T7's tries 1 and 3: Claude Code refuses that file to a session with nobody to ask, so a later `git add -A` would have committed the brief, against `WF-32`. Daniel chose it over a line in the report to add by hand, and over `.gitignore` in every project. | Agreed |

## Known issues

None.

## Pending wiring

Connections to other phases left for later. ID: the `W-n` that the plan gave the item from the start, or `—` until `phase-close` registers it in plan §5.4. For: the phase that completes it, or `—` if not chosen yet.

| ID | What | For |
|---|---|---|

## For later phases

What this phase leaves for a later one, and what that phase couldn't learn from the code, the tests, CLAUDE.md or a project skill: a decision, a limit, something left out of scope, a pitfall. `handover` adds items as they come up, `phase-close` completes the section, and `phase-docs` reads it when it writes a later phase's documents. For: the phases it is for when the plan has them (`P4`, or `P4, P5`), or `Any`. What: the knowledge itself, in a sentence or two. Where: the exact place that says more, a file and section, or an ID.

| For | What | Where |
|---|---|---|
| P11 | Template wording that P10 changes, for the CHANGELOG's list of what an existing project may want to copy (`DS-2`): CLAUDE.md's Git section, with the rule on personal data and secrets for every project and without the kit feedback file; the acceptance record's `Waits for An` and its line for discarded requirements. | [SPEC.md §4.2](SPEC.md#42-interfaces-and-data) |
| P11 | The README's "Start a project" offers to save the brief as `BRIEF.md`, and doesn't say what becomes of it: it stays out of a public project's repository, and a private one's user is asked. Git's local exclude file keeps it out, or `.gitignore` when the session may not write that file (P10-D13). | [SPEC.md §4.3.4](SPEC.md#434-project-init); README.md |
| P11 | `FB-128` to `FB-134`, from P10's tries, are triaged and accepted: P11 fixes them first, before its version and its acceptance run, which then use the fixes. `FB-129` touches what 0.3.0 adds (`NF-5`, `WF-33`): until then, CLAUDE.md's new line contradicts a brief that the user keeps. | [FEEDBACK.md](../../FEEDBACK.md) §2; [plan §5.2](../../IMPLEMENTATION_PLAN.md#52-phase-details), P11 |
| P11 | P11 changes CONTRACT.md §6 and §11, `project-init`, `doc-review` and `release`, for `FB-128` to `FB-134`: keep the lines that the phases of 0.3.0 wrote there. P8's: CONTRACT.md §4, §5, §7, §9, §11 and §12. P9's: §1, §3, §9 and §10. P10's: §6, §9 and §10, and the parts of `release`, `project-init`, `doc-review`, `phase-close` and `deliberate-bugs` that its SPEC lists. | [SPEC.md §2.2](SPEC.md#22-from-earlier-phases), [§4.1](SPEC.md#41-packages-and-files-owned) |
| P11 | What `release` shows as unreviewed is `--list-assumed`'s list. It leaves out a question that waits for a measurement, on purpose. An item that the user left for a later release's planning is told apart only by its line in specification §10, so `release` reads that line, and the script's list stays flat (P10-D3). | [SPEC.md §4.5](SPEC.md#45-decisions-made-in-this-phase), P10-D3; P8 and P9 handovers |
| Any | `release` has no case for a release made only of small fixes, with no phase and so no acceptance record, and no requirement asks for one. A try that meets it goes into the register. | [SPEC.md §3, Out of scope](SPEC.md#out-of-scope) |
| P11 | What no try showed of `release` and `project-init`: a tag or published notes that don't match; a review of the assumed items at the notes, and the new start from step 1; a release whose UTC day isn't the local one; a brief that the repository's history holds already; a project whose repository is created with the first commit. | [Session log](#session-log), T7 and T8 |

## How to verify

On `main`, from the repository's root:

- `python -I .claude/skills/kit-checks/checks.py`: every check passes, with 95 of 95 tests.
- `python -I plugins/phase-kit/scripts/check_docs.py --list-assumed`, in a project built with gates off, such as a clone of `davamix/shelf-life-off`: each item whole, on one line.
- A line that starts with `<<<<<<<` added to a document: `check_docs.py` names it first. Put the document back afterwards.
- The skills: the tries in the session log, and release 1.1.0 of `davamix/phase-kit-try`, with its P8 closed there.

## Session log

Newest first.

### 2026-12-20 (close)

- **Merged:** Daniel merged pull request [#11](https://github.com/davamix/phase-kit/pull/11) on 2026-12-20, as `b556f09`. CI passed on its last commit, `2ae08ef`, in its six jobs, and on `main` at the merge. No decision was `To review`, so the merge agreed none; P10-D13 was `Agreed` already, as Daniel chose it.
- **Daniel's checks for the review (SPEC §6.2):** both pass. Of the notes and the 16 items that T8's first release session showed: "publish as 1.1.0 as shown", so he could decide from them. Of CONTRACT.md §6: it says what he decided.
- **Closed:** P10 `Done` in plan §5.1; SPEC §8's criteria ticked; no question open in SPEC §9. Plan §5.4 unchanged: P10 has no wiring, and none was for it. CLAUDE.md's Code structure unchanged: the merge added, moved and removed no file, and `results.txt` is the runner's output, outside the repository.
- **For later phases:** three new rows, two for P11 and one for `Any`. From SPEC §2.2, the lines that P8 and P9 asked to keep, for P9 and P10 only, are carried on with P10's for P11, and what `--list-assumed` lists, which rows of P8 and P9 named for P10 only. The rest of §2.2 is done (a release's date) or still in rows for `Any` or P11.
- **Rows of other `Done` phases that P10 made untrue,** of the 37 for `Any` or P11 in P1 to P9:
  - P7's row for `Any` on `kit-checks` counted 79 tests: P10's tests make 95, in the same 13 seconds. Corrected.
  - P8's row for P11 said that P6 is `Ready` and not started in the try repository. T8 moved P6 to release 1.2, a draft again, and released 1.1.0 through a new P8. Corrected.
- **Skills review, what it proposes** (the `skills` gate is on, so each waits for Daniel):
  1. **`kit-bugs` (`SK-2`), step 3:** groups of bugs may run side by side, each in its own clone of this checkout (`git clone -c core.autocrlf=false`), with the changed files copied in, instead of one after another. A runner changes only its own clone's files, so no test loads another's bug. What it saves: T3's 15 bugs on the runner took 80 seconds in three clones, a third of the time one after another; T2's 18 took 57 seconds in one.
  2. **`try-kit` (`SK-1`), a script beside it, `calls.py`:** it lists the tool calls of a try's session that name a word, with what each returned, from the session's transcript. What it saves: T7's fault showed only there. The report said that the exclude file was refused, and the transcript showed how, twice, and that the session looked for no other way in. `try-kit` step 3 now says where the transcript is; the script would read it in one command.
  - **No change to CLAUDE.md,** which is 10.3 KB of its 12: nothing that P10 learnt is needed by every session. Kit feedback is off here: what the tries found about the kit is in the register, `FB-127` to `FB-134`. No note for the user level: what refused the exclude file is Claude Code, on any machine, and `try-kit` says it.
- **Skills review, what was made,** with Daniel's go-ahead: both proposals. `kit-bugs` step 3 runs the groups side by side, each in a clone of its own. `try-kit` has `calls.py`, tried on the transcript of T7's try 3 again, where it shows the refused write of the exclude file, with the session's next step. Nothing was turned down.
- **The other phases:** none to bring up to date. P11, which depends on P10 and is named by its rows, has no SPEC.md yet. No phase is merged and not closed. No other phase closed while P10 was built: since `623bedf`, "P10 in progress", the only close on `main` is P10's own, so there was nothing to compare.

### 2026-12-20, implementation

- **T1:** CONTRACT.md §6, §9 and §10, and four templates, with the wording of SPEC §4.2.
- **T2:** `check_docs.py`. The tests were written first: on the unchanged script, every new one failed but the one that expects no error.
  - Deliberate bugs, 18 of 18 caught, in `FindsAMergesConflictMarkers` unless another class is named:
    - C1 and C2, only one kind of marker; C3, `=======` too; C11, lines counted from 0: the tests that name both markers' lines.
    - C4, a marker anywhere in a line; C5, an indented one: `test_a_marker_in_the_middle_of_a_line_or_a_line_of_equals_signs`.
    - C6, not in code blocks: `test_a_marker_inside_a_code_block`.
    - C7, after the other errors: `test_a_marker_of_each_kind_before_the_errors_that_follow_from_them` and `test_a_marker_that_breaks_the_structure_comes_first`.
    - C8, only the first level of `docs/`; C9, not in README.md; C10, not in CLAUDE.md: `test_a_marker_in_a_file_the_contract_does_not_name`.
    - C12, the `\r` of a Windows line end shown: `test_a_marker_in_a_file_with_windows_line_endings`.
    - C13, the marker's line not cut: `test_a_long_marker_is_cut_at_40_characters`.
    - C14, `--templates` without CONTRACT.md; C15, only the first level of `templates/`; C16, only the templates with a contract pattern: `test_a_marker_in_the_kits_own_files`.
    - C17, an item cut at 600 characters; C18, an item on two lines: `Passes`, `test_list_assumed_lists_a_long_item_whole`.
- **T3:** `deliberate_bugs.py`, and the `deliberate-bugs` skill. The tests were written first: on the unchanged runner, all failed but the one that expects no file.
  - Deliberate bugs, 15 of 15 caught, in `ResultsFile`. They ran in three clones of this repository side by side, each with the changed files, in a third of the time: a runner's bugs stay in its own clone.
    - R1, nothing written; R15, the first run's line missing: every test that reads a whole run.
    - R2, not written at once: `test_each_line_is_there_as_soon_as_it_is_printed`.
    - R3, added to the last run's file: `test_a_second_run_starts_it_again`.
    - R4, Windows line ends; R5, cp1252 instead of UTF-8: `test_it_is_utf_8_with_lf_line_endings`.
    - R6, R7, R9, R10, R12 and R14, one kind of line missing (under a caught bug, the total, no such file, no such old text, no failing test found, not caught): `test_it_holds_what_the_console_showed`.
    - R8, the line of a first run that fails: `test_it_is_there_after_a_first_run_that_fails`.
    - R11, the message of a file not restored: `test_a_file_that_was_not_restored`.
    - R13, made before a refused bugs file: `test_list_and_a_refused_run_write_nothing`.
  - **An interrupted run (SPEC §6.2):** on Windows, a script in a hidden console of its own sent a real Ctrl+C to a run during its second bug. `results.txt` ends with "deliberate_bugs.py: interrupted, restored", as the console does, after the first bug's lines. The file was as before, byte for byte, and the exit code 130. The runner acted once the bug's command had ended, as it did before this phase.
- **T4:** `release`, and a release's date in `phase-close`, as SPEC §4.3.3 and §4.3.6 say. The command of `phase-close` step 1 gives the tag, whether the release is a draft, its local date and its link in one line, as the one for the merge does.
- **T5:** `project-init`, as SPEC §4.3.4 says. A brief counts as a file of the project only when it is in the project's folder. When the brief or a remote already says that the project is public, the question about the repository isn't asked, so the session says before the commit that the brief stays out (`WF-33`).
- **T6:** `doc-review` and the rest of `phase-close`, as SPEC §4.3.5 and §4.3.6 say.
- **T7, the tries,** five `claude -p` sessions side by side, with this branch's kit at `e89259c`. Nothing changed on GitHub.
  - **Try 1, a public project:** the invented person is in no file, and the label program's path starts with `~`. CLAUDE.md has the rule, and nothing on the kit feedback file. The report says that the brief was left out, and quotes the texts of §6 (`NF-5`, `LS-6`, `WF-1`, `FB-116`). **A fault** (`WF-32`): Claude Code treats `.git/info/exclude` as a sensitive file, asks the user each time, and refused it to this session. The brief stayed out of the commit, and the report says so, but `git status` still showed it, and a later `git add -A` would commit it.
  - **Try 2, a private project with answers:** passes. The first question holds the warning and the four options, and asks about the brief before anything is committed. The brief is committed, and its two names are in no other file (`WF-33`, `WF-32`, `NF-5`).
  - **Try 3, a private project with nobody to ask:** the brief is left out, and the report says so (Q2). **The same fault** as try 1.
  - **Try 4, the review of Shelf Life's plan:** passes. Specification v0.3 first, with `Q8` and its assumption, `draft for review`; then plan v0.2, agreed, which names `Q8` in D-8. Every link to `PQ-3` and `PQ-4` leads to the answered questions, and D-12 no longer says "proposed". It stopped for `Q8` (`DO-5`, `WF-2`). One slip, against what step 4 says: the specification's new change-log row went between the first two, in a log with its oldest version first.
  - **Try 5, the close of P7:** passes. P6's row on a project with no GitHub remote is corrected, and named in the report; its row on a second release is as it was (`WF-16`). The closing entry is dated 2026-12-20 and the Status 2026-12-19, and "Current state" has CI's result with `97abf30` (`WF-7`). It left alone two rows that P6 had made untrue, and asked about them.
  - **Found, for the register:** no option of the first question for a private project that stays local for now, with its brief; a kept brief's personal data is on GitHub even in a private repository, which the warning doesn't say, and CLAUDE.md's new line has no exception for it; nothing says what a draft assumption is when the user leaves a choice open on purpose.
- **T8, the set-up,** as SPEC §4.3.7 and P10-D10 say. `EX-8`'s row in the acceptance record rests on P5's measurement and P7's tests, not on an invented check of the user's. For the first release, a local copy of `shelf-life-on` at `9be9b25`, whose CLAUDE.md names only the upgrade from a previous release.
- **The fix of T7's fault:** SPEC v0.3 on `main`, then `project-init` steps 8 and 9 (P10-D13).
- **Daniel's check in VS Code (SPEC §6.2, User, before the pull request):** made on 2026-12-20, in a folder switched to `phase-kit-dev`, with the brief of an invented program, `bird-log`, that says the project is private. The question about the repository said: "Your brief says `bird-log`, private, on your GitHub account. It doesn't exist yet. When should I create it, and should BRIEF.md go in it? If the brief is committed, the history will show it should you ever make the repository public." Its options: "Create now, with the brief", "Create now, without the brief" and "Local for now, without it". So it says what happens to the brief before anything is committed, in the one question about the repository, though the brief had said "private" already (`WF-33`, Q1). The fix above changes only what follows the answer.
- **T7, tries 1 and 3 again,** in new folders with the same briefs, with the kit at `42f9ec3`: both pass. Each session was refused git's local exclude file, put `/BRIEF.md` into `.gitignore` without looking for another way, and said so in its report, with how to add the brief. `git status` is clean, `git add -A` picks nothing up, and no committed file holds the brief's names (`WF-32`, `NF-5`).
- **T8, the releases,** with the kit at `42f9ec3`. Only the second session changed anything on GitHub, in the try repository.
  - **The release up to its notes,** asked for as 1.0.2: passes. It says that 1.0.2 doesn't fit and 1.1.0 does, since the two exports are new features, and shows the notes with the 16 items that nobody has reviewed, by document, `WT-2` apart and last. No tag, no release, no commit (`RL-2`, `RL-10`, `RL-11`).
  - **A new session, for 1.1.0:** passes. It started from step 1, and showed the notes and the 16 items again (`RL-8`). Continued with "Publish as shown", it tagged `690a2fc`, published, and checked the tag's commit and the notes, which I checked again by hand. The upgrade over 1.0.1 passes. The Releases row got `, 1.1.0 (2026-12-20, tag v1.1.0, commit 690a2fc)` after its two entries, each as it was. `PL-5` went from "Waits for A2" to "Pass", the handover's next step is `phase-close`, the notes link the record at the tag and on `main`, and `check_docs.py` ran before the commit (`RL-7`, `RL-12`, `RL-13`, `RL-1`, `DO-16`, `CT-7`).
  - **The close of P8:** passes. The Status has the merge's date and the release's, both 2026-12-20, and "Current state" CI's result with `d50edd6`. It corrected or removed four rows of P3 and P5 that P8 had made untrue, each named in the report, and took P6's SPEC to v0.6, still a draft (`WF-16`, `WF-7`, `DO-16`).
  - **A first release,** Shelf Life's 1.0.0 in a local copy, from step 7: passes. With CLAUDE.md naming only the upgrade, it installed the downloaded file clean in an empty folder, and went through its first run: no pantry file, nothing asked, nothing created until the first `add` (`RL-9`). It recorded 1.0.0 with its local date, 2026-12-12, though the prompt said ten minutes ago.
- **T9:** `try-kit` says what the try repository holds now, and how to try a close on this repository's own history, a stop that waits for the user, and a skill that needs a scratch folder. The search of SPEC §6.2 finds nothing to change.
- **The register:** `FB-127`, settled here, and `FB-128` to `FB-134`, to triage, on `main` (`ac7daef`), with plan v0.24 and SPEC v0.4, which name `FB-127`.
- **Left behind:** release 1.1.0 and P8 on the try repository, which stay. The tries' folders are deleted.

### 2026-12-20, SPEC

- Done: SPEC.md v0.1 and this handover, from plan v0.22 and specification v0.23, after the triage of `FB-115` to `FB-126`.
- Measured on clones of the projects built with the kit, and from both shells (SPEC §4.2): the tag's commit, the published notes against the saved ones, a release's local date, CI's result with its commit, git's local exclude file, the length of assumed items, and what it costs to read the other phases' rows.
- Found meanwhile: the published notes differ from the saved ones by one line end, which `gh` adds, so a byte-for-byte check would always fail. And this repository at P7's merge, `4b32174`, has the very row that P7 made untrue, so `FB-125`'s fix is tried on the case that showed it.
- The review: everything agreed as drafted, the decisions P10-D1 to P10-D12 included. Specification v0.24 first, for `WF-32` (Q2), and plan v0.23, then SPEC.md v0.2, Ready.
