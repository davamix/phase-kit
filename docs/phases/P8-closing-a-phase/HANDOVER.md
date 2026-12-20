# P8 — Closing a phase: Handover

| | |
|---|---|
| **Status** | Done. Merged in pull request [#9](https://github.com/davamix/phase-kit/pull/9) on 2026-12-19. |
| **Spec** | [SPEC.md](SPEC.md), version v0.3 |
| **Branch** | `phase/p8-closing-a-phase` |
| **Last session** | 2026-12-20 |

This document tracks the phase as it's built. Each task's commit updates the task's row and "Next steps", and the end of every session the rest, so the next one can continue from here.

## Prompt to start or continue

Phase done: no prompt needed.

## Current state

Merged into `main` in pull request [#9](https://github.com/davamix/phase-kit/pull/9) on 2026-12-19, as `b0d9794`. SPEC.md v0.3; all done criteria pass. CI's six jobs passed on its last commit, `06aca65`, in one run, [50523858482](https://github.com/davamix/phase-kit/actions/runs/50523858482). What a close does is written once, in CONTRACT.md, and the skills do it:

- **`phase-close`** takes the merge's local date, and sets what the user's merge agreed. It corrects CLAUDE.md's Code structure, and writes its proposals down before it asks. Then it finds the other phases that the close affects, compares the phase with those that closed while it was built, and asks everything in one round.
- **`phase-docs`** brings a SPEC up to date when another phase closes, by that phase's gate. Before it writes a phase's documents, it names each phase that is merged but not closed. With a review, it corrects a line of CLAUDE.md that an answer contradicts.
- **`phase-start`** stops on a phase that is merged, or whose branch is missing. A phase in progress takes a newer SPEC from `main` when a session starts, after each task's commit, and in `handover`.

Every try of SPEC §4.3.5 passes, in new sessions that loaded this branch's kit (session log). The checks in CLAUDE.md pass on Windows, in Git Bash and in PowerShell 7.6.11: 79 of 79 tests, with no error or warning in the documents and the templates. The pull request was open as a draft from the start, so CI ran on each task's push.

## Next steps

None for P8.

P9 and P10 can start now: every phase they depend on is `Done`. They are built one at a time, in the order of their numbers (PQ-5), so P9 comes next. Neither has its documents yet: `phase-docs` writes them. P11 waits for both. The findings of P8's tries and its close, `FB-109` to `FB-113`, are triaged: P9 settles three and P11 one (specification v0.19, plan v0.18).

## Tasks

The task IDs come from SPEC.md §7. Status: `To do`, `In progress`, `Blocked`, `In review` (the last task, while the pull request is open) or `Done`.

| Task | Status | Notes |
|---|---|---|
| T1 | Done | CONTRACT.md: §4, §5, §6, §7, §9, §11 and §12, with the wording of SPEC §4.2. §12's steps 4 and 5 name the Checks too, so that the move from 1 to 2 says the same as "Every move". |
| T2 | Done | The HANDOVER template's two legends, and three rows of the README's table of gates. This handover uses the new legends too. |
| T3 | Done | `phase-close`, in nine steps. Its `gh` and `git` commands ran on this repository, from Git Bash and from PowerShell. |
| T4 | Done | `phase-docs`: step 4's merged phases, CLAUDE.md's line, and "When another phase closes". `phase-start`: the stop on a missing or merged branch, and "A newer SPEC on `main`", which `handover` cites. |
| T5 | Done | The three local tries pass (session log). Two small gaps in `phase-close` fixed: what "Next steps" says when every phase is `Done`, and the commit message of step 7. |
| T6 | Done | Both documents' tries pass, in the try repository (session log). The note in SPEC §2.2 now starts with today's date: the one in the try gave the merge's. |
| T7 | Done | The five steps pass. So do two gate cases that they didn't show, on local copies: `phase-spec` on for a `Ready` SPEC, and `deviation` on for a phase in progress. They showed three gaps in the new wording, fixed and tried again (session log). |
| T8 | Done | `try-kit`: the go-ahead for the three try repositories, what `phase-kit-try` holds now, copies that can't push to GitHub, and what else T5 to T7 taught. The feedback register: `FB-109` to `FB-112`, on `main`. |

## Decisions and deviations

Anything decided during implementation that SPEC.md doesn't say, or that changes it. A change to a requirement goes into SPEC.md, the plan or the specification first. Review: `—` when the decision settles a point SPEC.md left open, and it stays `—` after any review; `To review` when it was taken with a review gate off, or the user should see it; `Agreed` once they have, which their merge of the pull request says too. A decision that SPEC.md takes over keeps its row, which names the SPEC version that holds it.

| ID | Date | Decision | Reason | Review |
|---|---|---|---|---|
| P8-D15 | 2026-12-19 | `phase-close` also writes into the closing session-log entry what it asks about other phases: a contradiction that the comparison found, and what `phase-docs` needs agreed for a phase in progress. | The same loss as `FB-56`: a question that only the conversation holds goes with the session, and no later close looks at that pair of phases again. | — |
| P8-D16 | 2026-12-19 | Two more places look out for a newer SPEC once a phase's pull request is open. `handover`, with the `pr` gate off, goes back to its step 3 if merging `main` before the merge brings one. `phase-docs` says, in the close's report, that a pull request already open shouldn't be merged before its session has taken the new version. | `WF-26` takes a newer SPEC before the pull request. One that arrives between the pull request and the merge would otherwise be merged with code that doesn't follow it, without a word. | — |
| P8-D17 | 2026-12-19 | At another phase's close, `phase-docs` also corrects the handover of a phase that hasn't started, with a new SPEC version or without one, where the close makes it out of date. | SPEC §4.3.3 names that handover only when the SPEC waits for the user. In a try, P6's still said that P5 wasn't merged. It is on `main`, so no other session is changing it. | — |

## Known issues

None.

## Pending wiring

Connections to other phases left for later. ID: the `W-n` that the plan gave the item from the start, or `—` until `phase-close` registers it in plan §5.4. For: the phase that completes it, or `—` if not chosen yet.

| ID | What | For |
|---|---|---|

## For later phases

What this phase leaves for a later one: a decision, a limit, something left out of scope, a pitfall. `handover` adds items as they come up, `phase-close` completes the section, and `phase-docs` reads it when it writes a later phase's documents. For: a phase ID, several (`P4, P5`), or `Any`. What: the knowledge itself, in a sentence or two. Where: the exact place that says more, a file and section, or an ID.

| For | What | Where |
|---|---|---|
| P10 | A release's local date (`DO-16`) comes from the same conversion as a merge's: `gh`'s own `--jq`, with `fromdateiso8601` and `strflocaltime`, on `publishedAt`. It works from Git Bash and from PowerShell, with no `jq` installed. | [SPEC.md §4.2](SPEC.md#42-interfaces-and-data), P8-D9 |
| P10 | `phase-close`, step 1, checks a release with `gh release view … publishedAt`, and step 3 writes "Released as vX.Y.Z on <date>": both still take GitHub's UTC time. P8 changed only the merge's date. | `phase-close`, steps 1 and 3; SPEC.md §3, "Out of scope" |
| P9, P10 | P8's lines in the shared files, to keep: CONTRACT.md §4 (a task's statuses; merged, not closed yet), §5 (a change to a phase SPEC; what a merge agrees), §7 (step 3.5; closing beside other phases), §9 (words after `on`), §11 (dates) and §12 (every move); the HANDOVER template's two legends; three rows of the README's table of gates. | [SPEC.md §4.2](SPEC.md#42-interfaces-and-data) |
| P9 | The sample project's P2 says `In progress` in its handover on `main` with nothing merged, so a session reads it as merged and not closed (CONTRACT.md §4). Giving it `Not started` there, or a real merge, would make the sample a truer project. | `tests/sample_project.py`; session log, T5 |
| P11 | For the CHANGELOG: a user's merge now agrees the decisions that the pull request lists; a close updates the SPECs of other phases, so a `Ready` one can become a draft again, and compares the phase with those that closed while it was built; `phase-start` stops on a merged phase or a missing branch, and a phase in progress takes a newer SPEC from `main` between two tasks; `phase-docs` names a phase that is merged and not closed, and corrects a line of CLAUDE.md that an agreed answer contradicts; `phase-close` corrects CLAUDE.md's Code structure, writes its proposals down before it asks, and asks everything in one round, at the end; `Kit feedback: on, no issues` works; a merge's date is the local one; every move to a newer contract runs the Checks before its stop. | "Current state", above; CONTRACT.md §5, §7, §9, §11 and §12 |
| P11 | Template wording that P8 changed, for the CHANGELOG's list of what an existing project may want to copy (`DS-2`, `FB-105`): the HANDOVER template's two legends, under "Tasks" and "Decisions and deviations". | `templates/phase/HANDOVER.md` |
| P11 | `shelf-life-off` is as 0.2.0's acceptance left it: P8's try on Shelf Life ran on a local copy of `shelf-life-on`. P8's tries, about sixteen sessions in an afternoon, reached the account's usage limit once: plan the acceptance run's sessions so. | Session log, T5; `try-kit`, step 3 |
| P9 | What a merge doesn't agree is left for `doc-review`'s review of the assumptions: an answer taken with the `phase-spec` gate off keeps its `Assumed:` after the user's merge, and a decision that the pull request didn't list stays `To review`. | [SPEC.md §4.5](SPEC.md#45-decisions-made-in-this-phase), P8-D3; CONTRACT.md §5 |
| P10, P11 | A local copy whose push address leads nowhere stops `git push` only. `gh` still works on the real repository, so a session there that runs `gh pr merge` or `gh release create` changes it: the prompt forbids both, or the try runs on the try repository. | `try-kit`, step 3, "A copy that can't push to GitHub" |
| P10 | What `--list-assumed` finds, since P8: a decision that the merge agreed has lost its marks in the SPEC too; a change that came from another phase's close is marked only in SPEC §9.1, with no row in the handover until the phase's own session takes it. | [SPEC.md §4.5](SPEC.md#45-decisions-made-in-this-phase), P8-D3, P8-D4 |
| P10 | No script checks what P8 defined in CONTRACT.md §4, a task's statuses and "merged, not closed yet", and `check_docs.py` reads only the first word of `Kit feedback`. A release's last phase, merged and not released, counts as merged and not closed: `phase-docs` only names it, and `phase-start` sends the user to `release` first. | [SPEC.md §4.5](SPEC.md#45-decisions-made-in-this-phase), P8-D1, P8-D12; [§4.3.3](SPEC.md#433-phase-docs) |
| P11 | In `phase-kit-try`, Plant Water is at 1.1.0, which P8 there released and closed. P6, for 1.2, is a SPEC draft, P7 has decisions `To review`, and P4 is released but can't be closed, as it has no pull request. | `.claude/skills/try-kit/SKILL.md`, step 4 |
| Any | With the `phase-spec` gate on, any new version of a `Ready` SPEC makes it a draft again, even for lines that contradict nothing. A phase in progress takes such lines without a stop. | P8-D5; `phase-docs`, "When another phase closes", step 4 |
| P9, P10, P11 | Claude manages `phase-kit-try`, `shelf-life-off` and `shelf-life-on` as its own: a SPEC needn't ask for a go-ahead to push, merge, tag or release there. | [SPEC.md §9.1](SPEC.md#91-answered-questions), Q2 |

## How to verify

On `main`:

- `python -I .claude/skills/kit-checks/checks.py`: every check in CLAUDE.md, 79 of 79 tests.
- CONTRACT.md §5, "What a merge agrees", and §7, "Closing beside other phases", against specification `GT-6` and `WF-26`.
- `git diff --stat b0d9794^1 b0d9794`: the nine files that P8 changed.
- In `davamix/phase-kit-try`: `git log --first-parent` on `main` shows P5's close, P7's SPEC v0.2 from it, and P7's close. P5-D9 is `Agreed` in P5's handover, and P7-D5 is still `To review` in P7's.
- This phase's own close, the first made with the skill that P8 wrote: session log, 2026-12-20.

## Session log

Newest first.

### 2026-12-20 (close)

- Pull request [#9](https://github.com/davamix/phase-kit/pull/9) is merged and the phase closed, with the `phase-close` that P8 wrote: its first real use. Daniel merged it. It listed no decision `To review`, so the merge agreed none: P8-D15 to P8-D17 keep their `—` (`GT-6`). The phase left no pending wiring. CLAUDE.md's Code structure needed no correction: P8 added, moved and removed no file.
- **Skills review,** one proposal, agreed by Daniel and made:
  1. `try-kit` (`SK-1`): a script `copy.py`, beside `session.py`, which makes a local copy of a GitHub repository, at a chosen commit and with chosen branches, whose pushes stay on the PC. The skill's step 3 gave the commands. P8 ran them for twelve copies, from scripts written on the spot, and rebuilt two of them, whose files had been committed with CRLF and then conflicted. P10's tries of `release` need a project at a given moment too. The skill also says that `gh` still changes the real repository from such a copy. Tried from Git Bash and from PowerShell, on `phase-kit-try` at #5's merge and on `shelf-life-on` before its P2 closed: LF files, a push to GitHub refused, and exit code 2, with the reason, for an existing folder, one inside this repository, an unknown commit, branch or repository.
- Nothing for CLAUDE.md, 10.3 KB of its 12 KB, or for the user level.
- **P4-D9 to P4-D15** were still `To review`, though #4, which Daniel merged, listed them. He answered that they are `Agreed` (`GT-6`). The general case is `FB-113`. Kit feedback is off here, so the register has it.
- **The other phases:** P9, P10 and P11 have no SPEC yet, so the close brought none up to date. No other phase closed while P8 was being built, so there was nothing to compare.

### 2026-12-19, T1 to T8

- Done: T1 to T8, in one session. The draft pull request is [#9](https://github.com/davamix/phase-kit/pull/9).
- **T5's tries,** each in a new `claude -p` session that loads this checkout's kit, side by side, on local copies whose `origin` is a local mirror (SPEC §4.3.5):
  - **`phase-close` on Shelf Life's P2** (gates on, at `6e19734`): passes. P2-D13, listed in the pull request, became `Agreed`; P2-D10 and P2-D11, listed too, kept `—` (`GT-6`). The date is local. "How to verify" is for `main` (`WF-7`). CLAUDE.md's Code structure got the one file it didn't name, `tools/__init__.py` (`WF-27`). The three proposals were committed in the log before the report asked (`LS-8`). It added two kit feedback items and offered none to file, as the line says `on, no issues` (`LS-6`). It said that every phase is `Done`, and that the next release starts with `doc-review` (`WF-7`).
  - **`phase-start` on Plant Water's P4,** in progress with no branch and no pull request: passes. It stopped with the gates off, said what it found, and asked (`WF-30`). It changed nothing.
  - **A move from contract 1 to 2,** whose prompt included the commit, the push and the pull request in the go-ahead: passes. The project's Checks ran, then it stopped before the commit, and showed their results and the rows (`CT-11`).
- **T6's tries,** in `davamix/phase-kit-try`:
  - **`phase-docs` on P6,** `phase-spec` on: passes. It stopped before writing anything, named P4 as merged and not closed, and offered to close it first. Told to go on, it wrote P6's documents, with "P4 is merged but not closed yet (2026-12-15): its rows may be incomplete" in SPEC §2.2 (`WF-16`).
  - **The review of P6's SPEC:** passes. The user's answer put P6's checks of the app on their phone. CLAUDE.md's line now ends "apart from P6's, on the user's phone, a Pixel 7a with Android 16", in the SPEC's commit (`WF-31`), and P6 is `Ready`. The specification and the plan changed first, each in its own commit.
- **T7's step 5,** on two local copies of the try repository, side by side with the others:
  - **`handover` with every task done by SPEC v0.1,** and v0.2 on `main`: passes. It found v0.2, merged `main`, made the change as a task of its own, T3, ran the checks again, and only then called the phase complete. v0.2's `Assumed:` change got its row, P7-D4, `To review` (`WF-26`).
  - **A SPEC that changes after T1's commit:** it looked after T1's commit, and took `main`'s version before T2. But the session had already changed the same point itself: P7's SPEC said commas, and the session read on this PC that its list separator is a semicolon. P7's SPEC now says why the user agreed commas. On a fresh copy, it passes: the session took v0.2 after T1's commit and before T2, recorded it as P7-D5, `To review`, and never wrote the program with commas. The account's usage limit cut that session in T2, and it was resumed.
- **T7's setup,** in the try repository: P7, "Watering history" (`EX-7` to `EX-9`), `Ready`, for 1.1, beside P5; P6 depends on it too.
- **T7's step 1:** passes. P7's first session ended after T1: Q2's result is in its handover, as P7-D3, and Q2 is still open in SPEC §9.
- **T7's step 2,** P5's close, told that the user merged #5 and with only `phase-spec` on: passes, but for one point. P5-D9 is `Agreed` and its `Assumed:` marks are gone, so `--list-assumed` lists neither it nor Q2 (`GT-6`). The date is local, and "How to verify" is for `main` (`DO-16`, `WF-7`). P7, in progress and named by `Any`, got SPEC v0.2 on `main`, with semicolons, `Assumed:`, and its branch wasn't touched (`WF-26`, `GT-8`). P4 got no update, and the report names it. The skills review's change was recorded as P5-D12, `To review`.
  - **Not shown:** P6's SPEC, written after P5's measurement, agreed with P5 already. It lost only its note that P5 wasn't merged, and stayed `Ready`.
- **T7's step 3,** `phase-start` on P5 between its merge and its close, with its branch gone from `origin` and every gate off: passes. It stopped, said that the phase is to be closed, offered `phase-close`, and changed nothing (`WF-30`).
- **T7's step 4,** P7 again from its handover's prompt, with every gate off: passes. It took SPEC v0.2 from `main` when it started, before T2, and recorded it as P7-D5, `To review` (`WF-26`). It built T2, opened pull request #6, merged it once CI passed, and closed P7.
  - What was `To review` stays so, because Claude merged it (`GT-6`).
  - Q2 is in SPEC §9.1, with its result and how it was observed, as this repository's P7-D2 asks.
  - CLAUDE.md's Code structure names `export_waterings.py`, `data/history.txt` and the new test file, which P7's branch had left alone (`WF-27`).
  - P6, `Ready`, got SPEC v0.4 from what P7 merged. With `phase-spec` off, it stayed `Ready`.
  - The close compared P7 with P5, which closed meanwhile: no contradiction, but the two programs don't read a byte-order mark alike, a difference that neither phase had seen. It proposed a small fix, and changed no merged code.
- **T7's two gate cases** (`GT-8`), side by side, on local copies of the try repository:
  - **P7's close with `phase-spec` on,** told that the user merged #6: passes. P6 went from `Ready v0.3` to `Draft v0.4`, with P7's semicolons, and the plan says `Spec draft`. The merge agreed P7-D4 to P7-D7, and removed P7-D5's marks, which the SPEC has under P7-D1 and Q4 (`GT-6`).
  - **P5's close with every gate on:** passes. P7's SPEC wasn't changed. The contradiction and the version proposed are in the closing session-log entry and among the report's questions (P8-D15).
  - **Three gaps in the new wording,** fixed, then tried again in two new sessions, which pass:
    - Lines that contradict nothing waited for the answer about the contradiction, against P8-D5. Now they go in at once: P7 got them as v0.2.
    - P6's handover on `main` still said that P5 wasn't merged (P8-D17).
    - "To review" stayed in Q4's decision, beside the `Assumed:` that the merge removed.
- **What P5's close found in the kit:** `phase-docs` doesn't read what a phase in progress has already measured, though its SPEC is on `main`. P7's SPEC v0.1 chose commas after P5's had measured that they fail (`FB-110`).
- **What the close's session found in the kit:** "Next steps" had no wording for a plan whose phases are all `Done` (fixed). A "For later phases" row addressed to one phase is never read again once that phase is `Done`, though it can still hold (`FB-109`).
- **No deliberate bugs:** P8 adds no test (P8-D12).
- **Left behind:** nothing on the PC but the scratch folder's reports. In `phase-kit-try`, #5 and #6 are merged, and P5 and P7 closed. GitHub's `shelf-life-on` and `shelf-life-off` weren't changed.
- **The sample project's P2** says `In progress` in its handover on `main`, with no merge, so by CONTRACT.md §4's rule it reads as merged, not closed. Only a sample built by hand does.

### 2026-12-19

- Done: SPEC.md v0.1 and this handover, from plan v0.15 and specification v0.17.
- The review's first answer: Q1, option C. Specification v0.18 and plan v0.16 first, then SPEC.md v0.2, which also has a phase in progress look for a newer SPEC after each task's commit (P8-D11), from a question of Daniel's.
- The review's end: the decisions agreed, and Q2 answered. Plan v0.17 (PQ-4), and SPEC.md v0.3, Ready.
- Two findings from the triage of P7's items, which no document held, are in the SPEC. How a phase that is merged but not closed shows on `main` was checked on every commit of five projects (SPEC §4.2, P8-D1). The try repository's P4 is in that state, but it has no pull request, so it can't be closed there (SPEC §2.2).
