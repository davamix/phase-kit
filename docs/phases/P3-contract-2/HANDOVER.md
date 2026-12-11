# P3 — Contract 2: Handover

| | |
|---|---|
| **Status** | Done. Merged in pull request [#2](https://github.com/davamix/phase-kit/pull/2) on 2026-12-11. |
| **Spec** | [SPEC.md](SPEC.md), version v0.3 |
| **Branch** | `phase/p3-contract-2` |
| **Last session** | 2026-12-11 |

This document tracks the phase as it's built. Update it at the end of every session, so the next one can continue from here.

## Prompt to start or continue

Phase done: no prompt needed.

## Current state

Merged into `main` in pull request [#2](https://github.com/davamix/phase-kit/pull/2) on 2026-12-11, as `fc774e3`. SPEC.md v0.3; all done criteria pass. Built in the main checkout, which is back on `main` and stays switched to `phase-kit-dev` (SPEC Q1).

- **This repository follows contract 2** (T4), on this branch: CLAUDE.md, the plan's Kit row and §6, and the "For later phases" section in the three handovers, P1's filled with Daniel's agreement. `check_docs.py` passes on it, and on the templates.
- **The contract and the checker** (T3): CONTRACT.md is contract 2, with "For later phases" and §12, "Contract versions"; the templates follow it. `check_docs.py` names an older project's version and §12, asks for a kit update on a newer one, checks the new section's For column, and warns about questions left open in `Done` phases (T2).
- **The skills** (T4, T5): six of them check the contract first, and offer the move on an older one. `handover` adds rows to "For later phases", `phase-close` completes it and moves answered questions to §9.1, and `phase-docs` takes earlier phases' lessons from it. Each was tried by a new session on a moved scratch project (T6).
- **SPEC v0.3** (Q4, from T6): the move gives every phase that isn't `Done` the empty section on `main`, and the sources of a `Done` phase's rows are where to start, not a complete list.
- **CLAUDE.md and the README** (T5): the kit being built drives the work here, and the main checkout loads it; an older project is offered the move. CLAUDE.md is at 10.0 KB of its 12 KB.
- **Loading the kit** (T1): the main checkout's folder is switched to `phase-kit-dev`, and sessions there, in VS Code and in the CLI, load this branch's working copy of the kit.
- **Tests:** 39, all passing, apart from the 2 marked for `W-1`, which fail as expected on Windows. 14 deliberate bugs on the new code, all caught; each of the 9 new or changed tests caught at least one (T7).
- **A session on the kit being built** in the main checkout found contract 2 in CLAUDE.md, the plan and the kit, let `phase-start` go on, and got `check_docs: 0 error(s), 0 warning(s), contract 2`.
- **Pull request:** [#2](https://github.com/davamix/phase-kit/pull/2), a draft from T1 (P3-D6). CI's six jobs passed on every push, on its last commit `ef496f0` (one run: marking it ready started none), and on the merge to `main`.

## Next steps

None for P3.

The phases that can start now, with every dependency `Done` in plan §5.1:

- **P2** (Scripts on Windows, and the bug runner): SPEC.md v0.2 is `Ready`, and its HANDOVER.md exists. It now starts after P3, from a `main` on contract 2, so its sessions need the kit being built (the row for P2 below).
- **P4** (Phases and releases): no SPEC.md or HANDOVER.md yet. `phase-docs` writes them, taking this section's rows for P4.

## Tasks

The task IDs come from SPEC.md §7.

| Task | Status | Notes |
|---|---|---|
| T1 | Done | VS Code and the CLI, in the main checkout switched to `phase-kit-dev`, load this branch's kit (session log). Draft pull request [#2](https://github.com/davamix/phase-kit/pull/2). |
| T2 | Done | `check_docs.py` warns for each question still open in a `Done` phase's SPEC (`CT-8`); 2 new tests. Their deliberate bugs come in T7. |
| T3 | Done | Contract 2: CONTRACT.md, the templates, `check_docs.py`'s version messages and For check, the sample project; 6 new or changed tests. Committed, not pushed: this repository's own check fails until T4 (P3-D5). |
| T4 | Done | The six skills' contract check; a new `claude -p` session on this branch's kit stopped at `phase-start` and offered the move. This repository moved to contract 2 with Daniel's go-ahead (P3-D7). T3 and T4 pushed together. |
| T5 | Done | `handover` adds to "For later phases"; `phase-close` moves answered questions, completes the section and routes lessons to a later phase; `phase-docs` takes lessons from the section. CLAUDE.md's Skills and Environment, and the README. Tried in T6. |
| T6 | Done | New `claude -p` sessions on this branch's kit, on a contract-1 scratch project: the move (which found SPEC Q4, now v0.3), then `phase-docs`, `handover` and `phase-close` on the moved project. The checker passed after each, and warned for an open question in a `Done` phase (session log). |
| T7 | Done | 14 deliberate bugs, on `check_docs.py`'s new code and CONTRACT.md's new blocks, all caught (session log); one new test, for the section's columns. Found `FB-28`. Pull request made ready. |

## Decisions and deviations

Anything decided during implementation that SPEC.md doesn't say, or that changes it. A change to a requirement goes into SPEC.md, the plan or the specification first. Review: `—` when the decision settles a point SPEC.md left open; `To review` when it was taken with a review gate off, or the user should see it; `Agreed` once they have.

| ID | Date | Decision | Reason | Review |
|---|---|---|---|---|
| P3-D7 | 2026-12-11 | The skill's offer and the move came from two sessions. A new `claude -p` session on this branch's kit ran `phase-start` with read-only tools, stopped at its contract check and offered the move. This session then made the move, following CONTRACT.md §12 as it is on this branch, once Daniel had agreed. | This session loaded its skills before T1 switched the folder. A read-only session shows the offer without being able to act on it, and the move needed Daniel's go-ahead and his agreement to the rows, which he gave here. | Agreed |

## Known issues

- None. The repository's own check failed between T3 and T4, by design (P3-D5); T3 and T4 were pushed together, so CI never saw it.

## Pending wiring

Connections to other phases left for later. ID `—` until `phase-close` registers the item in plan §5.4. For: the phase that completes it, or `—` if not chosen yet.

| ID | What | For |
|---|---|---|

## For later phases

What this phase leaves for a later one: a decision, a limit, something left out of scope, a pitfall. `handover` adds items as they come up, `phase-close` completes the section, and `phase-docs` reads it when it writes a later phase's documents. For: a phase ID, several (`P4, P5`), or `Any`. What: the knowledge itself, in a sentence or two. Where: the exact place that says more, a file and section, or an ID.

| For | What | Where |
|---|---|---|
| P2 | `main` follows contract 2 now: P2's handover there already has this section, empty, and the installed 0.1.0 stops on it. P2's sessions need the kit being built: in a worktree, switch its folder to `phase-kit-dev`, which serves the main checkout's kit, or start them with `--plugin-dir`. | CONTRACT.md §12; [SPEC.md Q1](SPEC.md#91-answered-questions); CLAUDE.md, Skills |
| P2 | `deliberate_bugs.py` keeps a blank line after a `--- new` block as part of the new text, so a bug that changes part of a line splits it, and the syntax error counts as a catch. Until it is fixed, write bugs files with no blank lines. | `FB-28` in docs/FEEDBACK.md, to triage; [Session log](#session-log), T7 |
| P4 | The skills P4 changes carry P3's lines. Keep them when P4 rewrites those steps: the contract check in six skills (in `handover`, step 1's first bullet); `handover`'s "For later phases" bullet in step 4; `phase-close`'s SPEC §9 and "For later phases" bullets in step 3, and its destination "a later phase" in step 6; `phase-docs`' lessons in step 4 and the new section in step 6. | [SPEC.md §4.3.4](SPEC.md#434-the-skills) |
| P4 | Evidence for `WF-17`: P3 opened its pull request as a draft at T1, then updated it with `gh pr edit --body-file` and marked it ready with `gh pr ready`. Marking it ready started no CI run: `ef496f0` has one run, from the push. | P3-D6; [Session log](#session-log), close |
| P5 | The CLAUDE.md template's Kit line says contract 2, and `check_docs.py`'s `check_claude` reads it through `check_version`. P5's check of the `Kit feedback` line goes beside it. | [SPEC.md §4.3.3](SPEC.md#433-check_docspy) |
| P6 | exam-practice-simulator moves with CONTRACT.md §12's steps, on a `contract-2` branch merged through a pull request. | CONTRACT.md §12; [SPEC.md Q2](SPEC.md#91-answered-questions) |
| P6 | The specification's §4.2 still describes 0.1.0's contract and checker. P3 added contract 2 and CONTRACT.md §12, and changed `check_docs.py`. | [SPEC.md, Out of scope](SPEC.md#out-of-scope) |
| Any | A session whose skills came from the installed 0.1.0, or that loaded them before its folder was switched, stops on this repository's contract 2. Start a new session in a switched folder, or follow the checkout's SKILL.md in the session. | P3-D7; [Session log](#session-log), T7 |
| Any | The `phase-kit-dev` junction disappeared once between sessions. If a session in the main checkout lists no `phase-kit` skills, check the junction first. | [Session log](#session-log), T1 |
| Any | A `claude -p` session trying the kit being built on a scratch project can't read the kit's files outside its folder: start it with `--plugin-dir` and `--add-dir`, both `<checkout>/plugins/phase-kit`. | [Session log](#session-log), T6 |

## How to verify

- The tests: `python -I -m unittest discover -s tests -v` from the repository's root (`python3` on Linux): 39 run; on Windows, the 2 marked for `W-1` fail as expected.
- The documents and the templates: `python -I plugins/phase-kit/scripts/check_docs.py`, and the same with `--templates`: no error, no warning, contract 2.
- CI: the six jobs of the pull request's last run, with `gh pr checks 2`.
- The kit being built in VS Code: a new session in the main checkout lists the `phase-kit` skills, and runs them on this repository without stopping on the contract.
- The move on another project: build Plant Water with `main`'s `tests/sample_project.py` from before the merge, as in T6, and let a skill of this kit meet it.

## Session log

Newest first.

### 2026-12-11 (close)

- Pull request #2 merged on 2026-12-11, as `fc774e3`; CI passed on the merge to `main`. The phase closed with this checkout's `phase-close`, followed in this session: done in plan §5.1, SPEC §8 ticked, no open question in SPEC §9, this handover finished, "For later phases" completed with rows for P4, P5, P6 and `Any`. No pending wiring.
- `gh run list` on `ef496f0`: one run, from the push. Marking the pull request ready started none (`WF-17`, P4).
- The main checkout is back on `main`, and stays switched to `phase-kit-dev`.
- Skills review, both agreed with Daniel:
  - `try-kit` (`SK-1`) gets a way to try a skill in a new `claude -p` session (`--plugin-dir` and `--add-dir`, the permissions it needs, any go-ahead in the prompt), a project on an older contract built from `main`'s builder, and the clean-up of memory notes such sessions save.
  - `kit-bugs` (`SK-2`) gets two pitfalls: no blank lines in a bugs file (`FB-28`), and a bug caught by every test is read in its log before it counts.
  - Nothing for CLAUDE.md or the phase rules. Kit feedback: `FB-28`, already registered during T7.

### 2026-12-11, T7 and the handover

- A new test first, `test_a_for_later_phases_table_with_its_columns_swapped`: without it, a bug that drops the section's columns line from CONTRACT.md would go uncaught.
- Deliberate bugs with `kit-bugs`, as it is until P2: the test command `'<python>' -I '<checkout>/.claude/skills/kit-bugs/unittest_report.py' tests test_check_docs.py`, and a copy of the runner, in the scratchpad, that starts `C:/Program Files/Git/bin/bash.exe`. Each bug's old text was found exactly once; every file was restored byte for byte, and `git status` showed only the new test. 14 bugs, all caught; the tests of `test_check_docs.py` that caught each:
  - C1, open questions warned for any phase but `Planned`: `test_an_open_question_in_a_phase_in_progress`.
  - C2, the warning reads §9.1 instead of §9: `test_an_open_question_in_a_done_phase`.
  - C3, an older contract without the way to move: `test_a_project_on_an_older_contract`.
  - C4, a newer contract without "update the kit": `test_a_kit_row_on_another_contract_version`.
  - C5, older and newer swapped: those two.
  - C6, the same version taken for a newer one: both "passes" tests, the templates test, and six others through their exit codes.
  - C7, `Any` refused: `test_for_later_phases_rows_for_several_phases_or_any`.
  - C8, a list of phases split on `;`: the same test.
  - C9, an unknown phase accepted: `test_a_for_later_phases_row_for_a_phase_that_is_not_listed`.
  - C10, a row with an empty For skipped: `test_a_for_later_phases_row_without_its_phase`.
  - C11, the section never read: those two.
  - K1, the heading not required by CONTRACT.md: `test_a_handover_without_for_later_phases`, `test_a_project_on_an_older_contract`.
  - K2, the section's columns not in CONTRACT.md: `test_a_for_later_phases_table_with_its_columns_swapped`.
  - K3, CONTRACT.md's version ahead of the templates: both "passes" tests, the templates test, and seven others.
- The first run's bugs file had blank lines between bugs. The runner kept each blank line as part of the bug's new text. For C7, which changes part of a line, that split the line: `check_docs.py` didn't parse, and all 29 tests "caught" it. Its log showed the `SyntaxError`. The other 13 were unaffected, since an extra blank line is harmless where they change whole lines. Run again from a file without blank lines, all 14 were caught as listed, and no log holds a traceback. Registered on `main` as `FB-28`, to triage (`c21ebf6`).
- A new `claude -p` session in the main checkout, which loads this branch's kit through the junction: `phase-start` for P3 as far as step 2 found contract 2 in CLAUDE.md, the plan and CONTRACT.md, and let the phase go on. The kit's `check_docs.py`, run from the junction's path: `0 error(s), 0 warning(s), contract 2`.
- The handover, following this branch's `handover` skill in this session, since the session loaded the installed 0.1.0, which this repository's contract stops. CLAUDE.md's checks, on Windows with Python 3.12.8: both `check_docs.py` runs, 0 errors and 0 warnings, contract 2; both plugin validations pass; no positional parameter in a skill; the tests, from Git Bash and from PowerShell, 39 run, all passing apart from the 2 marked for `W-1`. CLAUDE.md is 10.0 KB of its 12 KB. The draft pull request's description is replaced, and the pull request is marked ready (P3-D6).
- What the session left on Daniel's PC: the junction and the main checkout's switch to `phase-kit-dev`, on purpose (T1). Scratch files only in the session's scratchpad.

### 2026-12-11, T6 (second part)

- The scratch move finished as its user would: P1's rows agreed, with the one for PL-3 that the session had offered (SPEC Q4 now covers it), committed on `contract-2` and merged into `master`. This branch's `check_docs.py`: 0 errors, 0 warnings.
- **`phase-docs`**, in a new session on the moved project, wrote P3's documents and stopped before `phase-start`, as asked. Its SPEC §2.2 took W-2 from plan §5.4 and both of P1's rows for P3 (P1-D1, PL-3), quoted from P1's "For later phases". It said it searched no other section of earlier handovers. It took nothing from P2, which wasn't `Done`, and found no `Any` row. The checker passed.
- **`handover`**, in a new session asked to follow only step 4's new bullet for P2, with a finding about local dates. It added one row, For P3, Where P2's SPEC §2, `WT-1`, and noted that the finding was written down nowhere better. So the bullet now also allows "this session's entry in the session log" as the Where.
- **`phase-close`**, in a new session asked to follow only step 3 for P2, as if merged. Setup: P2's SPEC had an open Q1, answered by P2-D1. It moved Q1 to §9.1 with its decision, no new version (`WF-11`). It completed "For later phases" from P2's decisions, with two `Any` rows, and kept W-2 in pending wiring. It also set P2 `Done`. The checker passed. With P2 `Done` and P2's SPEC put back with Q1 open, the checker warned: "Q1 is still open, but P2 is Done: answer it, and move it to §9.1", exit 0 (`CT-8`).
- Each session ran with `--plugin-dir` and `--add-dir` this checkout's `plugins/phase-kit`, `--permission-mode acceptEdits`, and only the Bash commands it needed.
- Clean-up: the scratch project, the control folder and the detached worktree on `origin/main` are deleted. The memory note the first scratch session saved, in `~/.claude/projects/…-scratchpad-try-kit/memory`, is deleted too. The `-p` sessions' transcripts stay there, as for every session.
- CI's six jobs passed on `e5de595`, `cb70e9a` and `acec75c`.

### 2026-12-11, T6 (first part)

- A contract-1 scratch project: Plant Water built by `main`'s own `tests/sample_project.py`, from a detached worktree on `origin/main` (`7ea77f9`, contract 1), in the session's scratchpad, committed there. This branch's `check_docs.py` on it: 4 errors, the version in CLAUDE.md and the plan with the pointer to §12, and the section missing in both handovers.
- The move by a new session: `claude -p` in the scratch project, with `--plugin-dir` this checkout's `plugins/phase-kit`, `--permission-mode acceptEdits` and git and Python allowed, asked to run `phase-docs` for P3, with the go-ahead for a move given in the prompt.
  - The first run couldn't read the kit's CONTRACT.md, outside its folder: it stopped at the contract check, changed nothing, and asked for access. It also saved a memory note for the scratch folder (removed at clean-up). The second run, with `--add-dir` the same folder, made the move.
  - It followed §12: a `contract-2` branch, from `master` (the scratch's default branch: git's default on this PC, not `main`); CLAUDE.md and the plan's Kit row and §6 line; P1's section with one row, for P3, from P1-D1; P2's with the empty table. It stopped before committing, to show the rows, as §12 says. This branch's `check_docs.py` then passed: 0 errors, 0 warnings.
  - It found two things, agreed with Daniel under the `deviation` gate as SPEC Q4, now SPEC v0.3. First, §12 gave a phase in progress nothing on `main`, though its handover is there from `phase-docs` on. Second, the sources of a `Done` phase's rows read as a complete list, and it left out a real lesson: PL-3, built in P1, before reminders existed.
- SPEC v0.3 committed on `main` (`91eae2c`) and merged into this branch. CONTRACT.md §12 step 2 and `phase-close`'s completion of the section changed to match.

### 2026-12-11, T5

- `handover`, step 4: a "For later phases" bullet, after "Known issues and Pending wiring": what the session found that a later phase needs, one row each, and a connection left to make goes to pending wiring instead.
- `phase-close`, step 3: answered questions move to SPEC §9.1, without a new version (`WF-11`); the handover's "For later phases" is completed from the SPEC's "Out of scope" and §4.5 and the handover's decisions, known issues and session log (`WF-16`). Step 6: a lesson for a named later phase, or `Any`, becomes a row there (`LS-2`), worded apart from the project-skill destination just above it.
- `phase-docs`, step 4: lessons come from the "For later phases" of every `Done` phase, the rows for this phase or `Any`, instead of three sections of each dependency's handover (`WF-16`, `DO-2`). Step 6: the new handover's section starts empty, or with what the phase already knows.
- CLAUDE.md: the Skills paragraph says the kit being built drives the work, how it loads, and the worktree caveat; the Environment line says the main checkout is switched from P3 on. README: an older project is offered the move, with a link to §12.
- Checks: both `check_docs.py` runs, both validations and the search for positional parameters pass. Only skills and documents changed since the tests last ran, on `e5de595`.

### 2026-12-11, T4

- The contract check (SPEC §4.2, Q3) in `doc-review`, `phase-docs` and `phase-start`, which had one that only stopped, and new in `plan-draft` (under "Before"), `handover` (the first bullet of step 1, away from the lines P2 changes) and `phase-close` (after its Input).
- `CT-9` in a new session: `claude -p` in the main checkout, which loads this branch's kit, with only the Skill, Read, Glob and Grep tools, asked to run `phase-start` for P3 as far as its step 2. It stopped at the contract check: "CLAUDE.md's Process line says `phase-kit, contract 1` … CONTRACT.md at `**Contract version:** 2`. So this project is on an older contract, and the skill stops here." It quoted the skill's sentence, offered the move, and listed §12's four steps. It also noted that P3-D4 moves this repository on P3's branch instead. It read CONTRACT.md through the checkout's path: reading through the junction's path needed a permission it hadn't been given.
- The move, with Daniel's go-ahead and his agreement to the rows (P3-D7):
  - CLAUDE.md's Kit line, the plan's Kit row and §6's first line: contract 2. Plan §5.2's goal, "a project on contract 1 can move to contract 2", stays as it is.
  - P1's handover: the section with the six rows of SPEC §4.3.5, their Where as links.
  - P2's handover, as it is on `main` (P2 not started): the empty section.
  - This handover: the section with three rows, for P2, P6 and `Any`.
- `check_docs.py` on this repository: 0 errors, 0 warnings, contract 2.

### 2026-12-11, T3

- CONTRACT.md, contract 2:
  - the version line, and the top paragraph: an older project moves as §12 says, with the user's go-ahead; a newer one needs a newer kit;
  - §1's "Self-contained phases": lessons come from each `Done` phase's "For later phases";
  - §2: the handover's heading and columns block, `For later phases | For | What | Where`;
  - §7: what `handover` and `phase-close` do with the section and with answered questions;
  - §9: the destination "a later phase", and a paragraph on the section, which holds knowledge, not work;
  - §12, "Contract versions": the table of versions, what a skill does with an older project, and the four steps from 1 to 2 (Q2: a `contract-2` branch and a pull request).
- Templates: the HANDOVER's section, between "Pending wiring" and "How to verify"; contract 2 in the CLAUDE.md template's Kit line and in the plan template's Kit row and §6.
- `check_docs.py`: an older contract gives "follows contract 1, but this kit is contract 2: with the user's go-ahead, move the project as CONTRACT.md §12 says. Don't change the number by hand."; a newer one gives "…: update the kit." Every other check still runs (P3-D2). Each For in "For later phases" must be `Any` or phases of plan §5.1; empty rows and an empty table pass (P3-D3).
- `sample_project.py`: P1's section gets one row, for P2; P2's stays empty.
- Tests: run before the checker changed, the 4 for its new messages failed: older contract, newer contract, a For that isn't a phase, a For left empty. Passing from the start: a handover without the section (the contract's blocks find it), and rows for `P2, P3` and `Any`.
- The tests: 38 run on Windows, from Git Bash and from PowerShell. All pass, apart from the 2 marked for `W-1`. The templates pass `--templates`. This repository's own check gives the 5 errors the move fixes, as P3-D5 expects.

### 2026-12-11, T2

- `check_docs.py`: `check_phase_spec` takes the plan's phases, and warns for each row of "9. Open questions" in the SPEC of a phase whose status is `Done`: "Q2 is still open, but P1 is Done: answer it, and move it to §9.1" (`CT-8`).
- Tests, in `test_check_docs.py`: an open question in P1, `Done` in the sample plan, gives the warning, with exit 0; the same in P2, `In progress`, gives nothing. Run before the change, the first failed and the second passed.
- The tests: 33 run on Windows, from Git Bash and from PowerShell, Python 3.12.8. All pass, apart from the 2 marked for `W-1`, which fail as expected.

### 2026-12-11, T1

- Started with `phase-start`, in the main checkout (SPEC Q1): P3 `In progress` on `main` (`7ea77f9`), then the branch and this handover's status.
- T1, the measurement, with Daniel:
  - The `phase-kit-dev` marketplace was still registered, but its junction, `F:\Development\phase-kit-dev\plugins\phase-kit`, was gone: the `plugins` folder was empty. With Daniel's go-ahead it was recreated with `cmd /c mklink /J`, to this checkout's `plugins\phase-kit`.
  - The main checkout's folder was switched with `claude plugin enable phase-kit@phase-kit-dev --scope local` and `claude plugin disable phase-kit@phase-kit --scope local`, which wrote its gitignored `.claude/settings.local.json`. `claude plugin list` there shows the installed kit disabled, and `phase-kit-dev` enabled by the project's local settings.
  - A temporary marker, "Branchprobe.", at the start of `phase-docs`' description, uncommitted on this branch. Asked to quote that description (`try-kit`'s check, CLI 2.1.340): a `claude -p` session in the main checkout gave "Branchprobe. Write the SPEC.md and HANDOVER.md of a"; one in a folder that isn't switched gave the installed 0.1.0's text. Daniel's new VS Code session in the main checkout gave "Branchprobe. Write the SPEC.md and HANDOVER.md of a" too.
  - The marker was removed with `git restore`.
- Draft pull request [#2](https://github.com/davamix/phase-kit/pull/2) opened, with links in full (`WF-9`). CI's six jobs passed on `a99cc10`.
- What the session left on Daniel's PC, on purpose: the junction, recreated, and the main checkout switched to `phase-kit-dev` for the rest of the phase and after (plan §6.1). A scratch folder for the control session, in the session's scratchpad.

### 2026-12-11

- Done: SPEC.md v0.1 and this handover written, with `phase-docs`, after P2's SPEC was agreed. Then the SPEC's review: Q1 to Q3 answered as drafted, recorded in plan v0.6, SPEC v0.2 `Ready`.
- Notes: Daniel starts P2 and P3 when he chooses; neither is started yet.
