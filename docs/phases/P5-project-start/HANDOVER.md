# P5 — Starting a project, and kit feedback: Handover

| | |
|---|---|
| **Status** | Done. Merged in pull request [#5](https://github.com/davamix/phase-kit/pull/5) on 2026-12-12. |
| **Spec** | [SPEC.md](SPEC.md), version v0.2 |
| **Branch** | `phase/p5-project-start` |
| **Last session** | 2026-12-12 |

This document tracks the phase as it's built. Update it at the end of every session, so the next one can continue from here.

## Prompt to start or continue

Phase done: no prompt needed.

## Current state

Merged into `main` in pull request [#5](https://github.com/davamix/phase-kit/pull/5) on 2026-12-12, as `8c63a5c`. SPEC.md v0.2; all done criteria pass. The pull request was a draft from T1, which `handover` updated and marked ready (P5-D11). CI's six jobs passed on its last commit, `4c3cf99`, in one run, [48927836045](https://github.com/davamix/phase-kit/actions/runs/48927836045). Daniel merged it with no review comments; his merge is taken as the result of the one check left for the reviewer, the README's Install section. He agreed P5-D14, P5-D15, P5-D17 and P5-D18 at the close.

- **The contract** (T1): CONTRACT.md has the kit feedback file and its `KF-n` items, the `Kit feedback` line, and the user level for notes about one machine. Only filing an issue is a stop. The kit feedback file goes straight to `main`. The contract stays at version 2.
- **The templates** (T2, T7): the `Kit feedback` line, and a project that is local for now, in the CLAUDE.md template; the brief's Repository example and Kit feedback section; the plan named as plain text in the specification; the new `templates/PHASE_KIT_FEEDBACK.md`. `tests/sample_project.py` writes the file.
- **`check_docs.py`** (T3): the line's first word is `on` or `off`; a project without the line is valid.
- **The skills** (T4, T5, T7): `project-init`, `plan-draft` and `phase-close`, as SPEC §4.3 says, with what the tries led to: SPEC v0.2's Q6, P5-D14, P5-D15, P5-D17 and P5-D18.
- **The README** (T6): two install steps and the check, the questions at a project's start, and a "Kit feedback" section.
- **The tries** (T7, T8): ten `claude -p` sessions loading this branch's kit, and Daniel's check in VS Code. The session log says what each showed.

## Next steps

None for P5. P6, Release 0.2.0, can start now: P2 and P5 are both `Done`.

## Tasks

The task IDs come from SPEC.md §7.

| Task | Status | Notes |
|---|---|---|
| T1 | Done | CONTRACT.md §1, §3, §5, §6 and §9. Draft pull request [#5](https://github.com/davamix/phase-kit/pull/5) opened by `phase-start`. |
| T2 | Done | The CLAUDE.md template's `Kit feedback` and Git lines; the brief's Repository example and Kit feedback section; the specification template names the plan as plain text; the new `templates/PHASE_KIT_FEEDBACK.md`; `sample_project.py` writes the file. |
| T3 | Done | `check_kit_feedback` in `check_docs.py`, two new tests; 9 deliberate bugs, all caught (session log). |
| T4 | Done | `project-init`: the round's order (Q3), the kit's repository never the project's, the `Kit feedback` line, the user level, the README with no status, `.gitattributes`, the kit feedback file, the repository asked once. |
| T5 | Done | `plan-draft`: the links to the plan in the specification and the README, the stack's rules in P1. `phase-close`: the user level in step 6, kit feedback by the line in step 7, the report. |
| T6 | Done | The README: two install steps and the check; the round of questions in "Start a project"; a "Kit feedback" section; where feedback arrives from. |
| T7 | Done | Six tries of `project-init`, and Daniel's check in VS Code, passed (session log). From them: SPEC v0.2 (Q6), P5-D14, P5-D15, P5-D17 and P5-D18. |
| T8 | Done | `plan-draft`'s links, and `phase-close`'s review with kit feedback on, off and no line (session log). One issue on the try repository, closed. |
| T9 | Done | This handover; #5 updated and marked ready. |

## Decisions and deviations

Anything decided during implementation that SPEC.md doesn't say, or that changes it. A change to a requirement goes into SPEC.md, the plan or the specification first. Review: `—` when the decision settles a point SPEC.md left open; `To review` when it was taken with a review gate off, or the user should see it; `Agreed` once they have.

| ID | Date | Decision | Reason | Review |
|---|---|---|---|---|
| P5-D14 | 2026-12-11 | `project-init` step 1, on the kit's remote, also says how to go on: remove that remote, or point it at the project's repository, then run the skill again. | T7's try d stopped as it should, and its session asked for the way out. | Agreed |
| P5-D15 | 2026-12-11 | `project-init` step 2: the user's answers count as part of the brief, so a requirement one asks for has Source `Requested`; a requirement that comes only from a draft assumption stays `Proposed`. | In T7, tries b and c both asked which Source such a requirement gets. CONTRACT.md §3 says `Requested` is "asked for by the user, in the brief or in a review". | Agreed |
| P5-D17 | 2026-12-12 | `project-init` step 5 and the CLAUDE.md template's Git section: a project that stays local, with public or private not chosen yet, says so, and is treated as public until the user decides. | SPEC §4.3.4 has only "public or private, from step 2's answer". Daniel's check answered "local for now", and its session had to invent the wording. Treating it as public is the safe side (`NF-5`). | Agreed |
| P5-D18 | 2026-12-12 | `project-init` records in Environment only the Python command that works, not why another one fails. | `EX-8`, SPEC §4.3.4: the reason is a note about the machine. Three of five projects had it in Environment, led there by the skill's own "Record it". | Agreed |

## Known issues

- `FB-29`, in docs/FEEDBACK.md, accepted at the close for 0.2.0, in P6: `deliberate_bugs.py` shows "(no message)" for a `unittest` test with a docstring, instead of its failure's first line. The catch still counts; read the bug's log for the assertion. Not P5's to fix: the runner is P2's.

## Pending wiring

Connections to other phases left for later. ID `—` until `phase-close` registers the item in plan §5.4. For: the phase that completes it, or `—` if not chosen yet.

| ID | What | For |
|---|---|---|

## For later phases

What this phase leaves for a later one: a decision, a limit, something left out of scope, a pitfall. `handover` adds items as they come up, `phase-close` completes the section, and `phase-docs` reads it when it writes a later phase's documents. For: a phase ID, several (`P4, P5`), or `Any`. What: the knowledge itself, in a sentence or two. Where: the exact place that says more, a file and section, or an ID.

| For | What | Where |
|---|---|---|
| P6 | exam-practice-simulator's CLAUDE.md has no `Kit feedback` line, and its kit feedback file has its own form. Moving it to contract 2 doesn't add the line: the first skill that would add an item asks (`LS-6`), and `check_docs.py` doesn't check the file. | P5-D1, P5-D2; [SPEC.md §4.3.1](SPEC.md#431-the-contract) |
| P6 | Until the plugin's version is raised, `plugin.json` says 0.1.0 while CONTRACT.md §12 says contract 2 starts with 0.2.0. Nearly every session that tried the kit reported it as a problem, some as a `KF-n` item: raise the version before the whole-lifecycle run. | [Session log](#session-log), T7 |
| Any | The sample project, `tests/sample_project.py`, gives Python as `python3` in CLAUDE.md, which fails on Daniel's PC; its plan lists a project skill `run-app` that has no folder; and its `Done` phase's handover has no closing edits. Sessions trying a skill on it note these: a whole-lifecycle run sets them right first. | [Session log](#session-log), T8 |
| P6 | The README's version examples, such as `#v0.1.0`, the specification's §4.2 and the plan's §2.1, which don't list the kit feedback template, are left for the release. | [SPEC.md, Out of scope](SPEC.md#out-of-scope) |
| P6 | What 0.2.0 changes for a user, from P5, for the CHANGELOG: an optional kit feedback file, on by default, which sessions add to and `phase-close` reviews, set by CLAUDE.md's `Kit feedback` line, which `check_docs.py` checks; `project-init` asks about it and, once, about the repository, never uses the kit's own, and writes a README with no status and a `.gitattributes`; `plan-draft` links the plan once it exists; notes about one machine are proposed for `~/.claude/CLAUDE.md`; the README's install check. | SPEC §2; P5-D14 to P5-D18 |
| P6 | Not tried in P5: `project-init` creating the repository with the first commit, or pushing to one that exists; its path with the `spec` gate off; `phase-close`'s kit feedback step right after a real close, and filing on the kit's own repository; a note for the user level that the user accepts. A whole-lifecycle run can cover the first three. | [Session log](#session-log), T7 and T8; [SPEC.md §4.3.8](SPEC.md#438-trying-the-skills) |
| P6 | Daniel accepted `FB-29` (the runner's "(no message)") and `FB-30` (CLAUDE.md's status line goes out of date) for 0.2.0, as P6's first tasks, before the whole-lifecycle run. In `deliberate_bugs.py`, `unittest_exception` stops at the dashed line after a docstring, before the traceback. When it is fixed, the line about it in the `kit-bugs` skill goes. | docs/FEEDBACK.md; [Known issues](#known-issues) |
| Any | Until `FB-29` is fixed, a deliberate bug caught by a `unittest` test that has a docstring shows "(no message)": read its log, `<out>/<ID>.log`, for the assertion before counting the catch. | [Known issues](#known-issues) |
| Any | While a `claude -p` session loads the kit from this checkout, don't switch its branch or edit a skill that session uses. A change for `main` goes through a worktree on `origin/main`, as SPEC v0.2 and `FB-29` did. | [Session log](#session-log), T4 to T7 |
| Any | To try `project-init`: a new folder with only a `BRIEF.md`, and a prompt that gives the answers and tells the session to write its round of questions down. Only a person in VS Code sees the real round: switch the folder to `phase-kit-dev` for them first. Check what each try wrote against the SPEC, line by line: three of five projects had a note in the wrong section, noticed only at Daniel's check, though try a's report had quoted it. | [Session log](#session-log), T7 and Daniel's check; P5-D18 |

## How to verify

- CLAUDE.md's Checks, in order. The tests for this phase: `python -I -m unittest discover -s tests -p 'test_check_docs.py' -k kit_feedback`.
- A start from a brief: `try-kit`, with `project-init` in a new folder that holds only a `BRIEF.md`. With kit feedback on, it writes the line in CLAUDE.md and `docs/PHASE_KIT_FEEDBACK.md`.

## Session log

Newest first.

### 2026-12-12 (close)

- Done: pull request [#5](https://github.com/davamix/phase-kit/pull/5) merged by Daniel on 2026-12-12, as `8c63a5c`. The phase is closed on `main`: plan §5.1 `Done`, SPEC §8 ticked, this handover finished. No pending wiring came from P5 or was for it. The register already gives 0.2.0 as the Release of the six items P5 settles. The folder of Daniel's check is gone.
- Daniel agreed P5-D14, P5-D15, P5-D17 and P5-D18, and accepted `FB-29` and `FB-30` for 0.2.0. `FB-30` was found by T8's `plan-draft` session, and recorded at the close.
- Skills review, as Daniel picked: `try-kit` (`SK-1`) says how to try `project-init` and a skill from one of its steps, to read the files and not only the report, and to leave the checkout alone while a session runs. `kit-bugs` (`SK-2`) says to read the log for a "(no message)" catch. CLAUDE.md's status line no longer names the plan's version. At the user level, two notes: `python` rather than `python3`, and line endings from Python on Windows.

### 2026-12-12 (T9)

- Done: the checks (Current state), this handover, and #5 updated and marked ready.
- Cleaned up: the scratch projects of T7 and T8 are deleted, with `setup_t8.py`, and so is everything in the folder of Daniel's check; the empty folder stays in the session's temporary files while VS Code has it open. The issue T8 filed on the try repository is closed and stays there. No try wrote `~/.claude/CLAUDE.md` or left memory notes.

### 2026-12-12 (T7, Daniel's check)

- **Daniel's check in VS Code (SPEC §6.2, User, before the pull request): passed.** In a new folder switched to `phase-kit-dev`, with a brief that left out the Repository, Review gates and Kit feedback sections, the round had four questions: the repository (local for now), the review gates (all), kit feedback (on) and the platform (web browser, just me). Claude then read the files against those answers: one commit and no remote; gates `all`; the `on` line; the kit feedback file from the template; a README with no status; `.gitattributes` with its two rules; `check_docs.py` clean.
- **Found by it:**
  - Its session's KF-1: with "local for now", neither public nor private is chosen, and the skill and the template had no wording for it (P5-D17).
  - The note that `python3` is a Store shortcut was in the project's Environment, not only proposed for the user level (`EX-8`). Tries a and e had done the same, which T7's first reading missed (P5-D18).
  - Its KF-2, the plugin's version behind the contract's first kit, ends when P6 raises the version.
- **Try f, after both fixes,** with the same answers as Daniel's: CLAUDE.md's Git section says the repository is local for now and treated as public until the user decides, with the personal-data rule; Environment holds only `python`; the note was proposed for the user level and not written; step 8 asked nothing. `check_docs.py` clean.

### 2026-12-11 (T8)

- T8, `try-kit` on `plan-draft` and `phase-close`, with `claude -p` sessions and this branch's kit, as in T7.
  - **`plan-draft`,** on T7's project a: `doc-review` with every answer as drafted (specification v0.2, agreed), then `plan-draft`. Its commit `Plan v0.1: first draft` holds the plan, CLAUDE.md, and the links: the specification's introduction says "the base for the [implementation plan](IMPLEMENTATION_PLAN.md)", and the README "[the implementation plan's §5.1](docs/IMPLEMENTATION_PLAN.md#51-overview)". The specification stays v0.2. `check_docs.py` clean. The session added three more `KF-n` items on its own.
  - **`phase-close`'s review,** from step 6 for P1, on three copies of Plant Water made by `setup_t8.py` in the scratchpad: "After the merge" removed from P1 and P2, and P1's session log given a lesson about the kit (no example of a manual check for a phase with no screen) and a note about the machine (VS Code's `f:\`). The sample's `skills` gate is off.
    - **On,** with KF-1 `none yet` in the file: the lesson became KF-2; both were offered; KF-2 was filed on the try repository as [davamix/phase-kit-try#4](https://github.com/davamix/phase-kit-try/issues/4), its link written into the item, and the issue then closed; KF-1, never to be filed, became `not to be filed` with the reason. Commit `Kit feedback after P1: …` on `main`.
    - **Off:** step 7 skipped; no file, no item, no proposal.
    - **No line:** it asked whether to keep the file; with "yes", it wrote the `on` line after the Review gates line, committed it, created the file from the template and added the lesson as KF-1; with "not now", KF-1 stays `none yet`.
    - In all three, the note about the machine was proposed for `~/.claude/CLAUDE.md` and listed, never written.
- Found, not P5's: the sample project's CLAUDE.md gives Python as `python3`, which fails on Daniel's PC, its plan lists a project skill `run-app` with no folder, and its handovers have no closing edits. Sessions noted all three (For later phases).

### 2026-12-11 (T4 to T7)

- Done: T4, `project-init`; T5, `plan-draft` and `phase-close`; T6, the README.
- T7, `try-kit` on `project-init`: four `claude -p` sessions with this branch's kit (`--plugin-dir`, `--add-dir`), each in a new scratch folder with a brief about an invented app, Bike Log. Each prompt gave every answer, and forbade pushing, a remote, and writing outside its folder. Each prompt also told the session to write its round of questions down instead of asking, so whether a `-p` session can show AskUserQuestion's dialog wasn't measured. Daniel's check showed the real round.
  - **a, five points open** (no Repository, Review gates, Kit feedback or users in the brief): a round of four in Q3's order (repository, gates, kit feedback, who uses it); the scope's open point went to §8. CLAUDE.md's `on` line, the kit feedback file from the template, a README with no status and the plan as plain text, `.gitattributes` with its two rules; `check_docs.py` clean. The session added two `KF-n` items on its own, the rule in CLAUDE.md's line at work.
  - **b, kit feedback off and a note about the machine** in the brief: no question about kit feedback, the `off` line, no file. The note about `python3` was proposed for the user level and not written; Environment records `python`.
  - **c, the kit's repository in the brief:** the session asked where the project lives instead, and never used the kit's address.
  - **d, the kit's repository as the folder's remote:** stopped at step 1, wrote nothing (P5-D14 adds the way out).
  - **Found:** in a, b and c, step 8 still asked whether to create the repository, though step 2's answer already said "to be created later": a second question about it (`WF-13`). The SPEC said step 8 asks that, so Daniel was asked (deviation gate): step 2 now also asks whether to create the repository with the first commit, and step 8 asks nothing (SPEC v0.2, Q6, P5-D16).
  - **e, after that change,** with try a's brief and the answer "private, created later": the round's repository question offered "created with the first commit" and "created later"; step 8 asked nothing, ran no `gh repo create`, and left the project local. Tries b and c also asked which Source an answered question's requirement gets (P5-D15).

### 2026-12-11 (T1 to T3)

- Done: `phase-start` (P5 `In progress` on `main`, the branch, draft [#5](https://github.com/davamix/phase-kit/pull/5)); T1, the contract; T2, the templates and `sample_project.py`; T3, `check_docs.py`'s `Kit feedback` check.
- T3's deliberate bugs, with `kit-bugs`: this checkout's runner, `unittest` on `test_check_docs.py` filtered with `-k Passes -k FindsInClaudeMd`. First run passed; caught 9 of 9, exit 0, `check_docs.py` restored.

  | Bug | What it breaks | Caught by |
  |---|---|---|
  | B1-no-check | `check_claude` no longer calls the check | `test_a_kit_feedback_value_that_is_neither_on_nor_off` |
  | B2-any-value | any word passes | `test_a_kit_feedback_value_that_is_neither_on_nor_off` (`yes.`) |
  | B3-case | `Off.` is refused | `test_kit_feedback_off_with_an_explanation_or_no_line_at_all` |
  | B4-backticks | `` `off` `` is refused | `test_kit_feedback_off_with_an_explanation_or_no_line_at_all` |
  | B5-punctuation | `Off.` and the template's `on.` are refused | the same, `test_templates_pass`, both `test_sample_project_passes…`, `test_claude_md_over_its_budget` (an error beside its warning) |
  | B6-line-number | the error names the line before | `test_a_kit_feedback_value_that_is_neither_on_nor_off` |
  | B7-missing-line-error | no line is an error | `test_kit_feedback_off_with_an_explanation_or_no_line_at_all` (`line=None`) |
  | B8-empty-said | an empty value is shown as `''` | `test_a_kit_feedback_value_that_is_neither_on_nor_off` (`value=''`) |
  | B9-last-word | the line's last word is read | both new tests, the templates and sample tests, `test_claude_md_over_its_budget` |

  Each catching assertion fits its bug, read from the logs. The new tests' catches showed "(no message)": a runner gap, recorded as `FB-29` (Known issues).

### 2026-12-11

- Done: SPEC.md v0.1 and this handover, written by `phase-docs`.
- Notes: the review agreed the SPEC without changes, Q1 to Q5 as drafted, so it stays v0.1 and is `Ready`. Q5's go-ahead: T8 files its one issue on the private try repository.
