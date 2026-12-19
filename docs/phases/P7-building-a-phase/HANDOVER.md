# P7 — Writing and building a phase: Handover

| | |
|---|---|
| **Status** | In progress |
| **Spec** | [SPEC.md](SPEC.md), version v0.2 |
| **Branch** | `phase/p7-building-a-phase` |
| **Last session** | 2026-12-19 |

This document tracks the phase as it's built. Update it at the end of every session, so the next one can continue from here.

## Prompt to start or continue

Paste this prompt into a new Claude Code session to start or continue the phase. When the phase is done, replace it with "Phase done: no prompt needed."

```text
Start or continue phase P7 (Writing and building a phase) of phase-kit.

1. Use the phase-kit:phase-start skill for P7. Read only docs/phases/P7-building-a-phase/HANDOVER.md and SPEC.md; they contain everything needed.
2. Carry on from "Next steps" in the handover. Work through the tasks in SPEC.md §7 in order, on branch phase/p7-building-a-phase. Commit after each task, once the checks pass.
3. Follow SPEC.md. The review gates are those in CLAUDE.md's Process section, unless this prompt changes them for this session. If something in SPEC.md is wrong or unclear: if the deviation gate is on, stop and ask me before changing course; if it is off, make the smallest change that keeps every requirement, and mark it To review. Record every decision or deviation in the handover.
4. Work in the main checkout, F:\Development\phase-kit, whose folder loads the kit being built. The pull request opens early, as a draft (P7-D8). P7 changes the skills this session uses: after T3 and T4, start a new session, or run /reload-plugins, so that the changed ones load. From T4 on, each task's commit also updates this handover's row for the task and "Next steps". T5 and T6 try the skills with the try-kit project skill; what may be done in davamix/phase-kit-try is in SPEC.md Q1.
5. Before the session ends, or once all tasks are done, use the phase-kit:handover skill. When the done criteria pass, it opens the pull request. If the pr gate is on, wait for me to merge it; if it is off, the skill merges it once CI passes, and closes the phase.
```

## Current state

Nothing is built yet. SPEC.md v0.2 is agreed: Q1 and Q2 answered as drafted, and the README's "Install" added to T2 (`DS-4`). What the design relies on was measured while it was written: what `gh repo view` answers with no GitHub remote or no sign-in (SPEC §4.2), and that `check_docs.py` accepts a `Ready` SPEC with a question still open (P7-D1).

## Next steps

1. T7: the register's findings on `main`, then the handover with the changed `handover` skill: this pull request updated and marked ready.

## Tasks

The task IDs come from SPEC.md §7.

| Task | Status | Notes |
|---|---|---|
| T1 | Done | CONTRACT.md §1, §3, §6, §7 and §8, with SPEC §4.2's wording. The version stays 2. |
| T2 | Done | The SPEC template's §4.3 and §9; the HANDOVER template's introduction, prompt, "Decisions and deviations" and "Pending wiring"; the README's "Install". |
| T3 | Done | `phase-docs`, as SPEC §4.3.1 says. Still to try in T5. |
| T4 | Done | `phase-start` and `handover`, as SPEC §4.3.2 and §4.3.3 say. Still to try in T6. |
| T5 | Done | Three sessions, all passing; three sentences of P7's own made clearer (session log). |
| T6 | Done | Six sessions, all passing after two fixes of P7's own wording (session log). Pull request [#5](https://github.com/davamix/phase-kit-try/pull/5) there stays open for P8. |
| T7 | To do | |

## Decisions and deviations

Anything decided during implementation that SPEC.md doesn't say, or that changes it. A change to a requirement goes into SPEC.md, the plan or the specification first. Review: `—` when the decision settles a point SPEC.md left open; `To review` when it was taken with a review gate off, or the user should see it; `Agreed` once they have.

| ID | Date | Decision | Reason | Review |
|---|---|---|---|---|
| P7-D10 | 2026-12-19 | Tries that don't depend on each other run side by side, each session in its own folder: T5's first and third, and T6's third. SPEC §4.3.4 says one at a time. | They share nothing but the kit, which doesn't change while they run. It saves about 10 minutes of waiting. | To review |

## Known issues

None.

## Pending wiring

Connections to other phases left for later. ID `—` until `phase-close` registers the item in plan §5.4. For: the phase that completes it, or `—` if not chosen yet.

| ID | What | For |
|---|---|---|

## For later phases

What this phase leaves for a later one: a decision, a limit, something left out of scope, a pitfall. `handover` adds items as they come up, `phase-close` completes the section, and `phase-docs` reads it when it writes a later phase's documents. For: a phase ID, several (`P4, P5`), or `Any`. What: the knowledge itself, in a sentence or two. Where: the exact place that says more, a file and section, or an ID.

| For | What | Where |
|---|---|---|
| P8 | With the `deviation` gate off, one change is marked in two places: `Assumed:` in SPEC §4.5 and §9.1, and `To review` in the handover. When the user's merge makes the handover's row `Agreed` (`GT-6`), the SPEC's marks need the same, or `--list-assumed` goes on listing them. | [SPEC.md §4.3.1](SPEC.md#431-phase-docs); specification `GT-6` |
| P8 | A measurement that agrees with its assumption is only in the handover until the close: `phase-close` moves the question to §9.1 with the result and how it was observed. | [SPEC.md §4.5](SPEC.md#45-decisions-made-in-this-phase), P7-D2 |
| P9 | `project-init`'s part of `WF-19` says that a project needs its repository on GitHub before P1. CONTRACT.md §6 has the rule, and `phase-start` the stop, with the two ways to go on: use the same ones. | [SPEC.md §4.3.2](SPEC.md#432-phase-start) |
| P8, P9, P10, P11 | `phase-start` stops on a scratch project with no repository on GitHub, so a try that needs it runs on the try repository. The other skills don't check. | [SPEC.md §4.3.2](SPEC.md#432-phase-start) |

## How to verify

Nothing to verify yet.

## Session log

Newest first.

### 2026-12-19 (T6, the work's tries)

Six sessions, with this branch's kit at `b2142fa`, `2122ce2` and `04d305d`. The user's results in their prompts are invented. The user's go-ahead (Q1) covered the pushes and the pull request: nothing was merged, tagged, released or deleted in the try repository.

- **t6-3 and t6-3b, `phase-start` with no repository on GitHub,** on a local sample project, every gate off: both stopped at step 1, said how to go on, and changed nothing (`WF-19`). The first showed that the steps it gives assume a branch called `main`, where the project had `master`; the second, after the fix, said to rename it first.
- **t6-1, `phase-start` on P5,** `deviation` off, cut short after T2: the commit `P5 handover: in progress` (`WF-5`). T1's measurement, that LibreOffice puts commas into one column, contradicted Q2: SPEC v0.2 on `main`, with Q2 in §9.1 and what was measured, and P5-D9 in §4.5. The handover's row for P5-D9 names SPEC v0.2, is `To review`, and was written after the merge of v0.2 (`WF-29`, `WF-24`). The commits of T1 and T2 each hold the task's row and "Next steps" (`WF-28`).
- **t6-2a, a new session from the handover's own prompt:** it went on from T3 with nothing missing, built T3 and T4 (51 tests, 47 deliberate bugs, all caught), and stopped for the user's check.
- **t6-2b, a check that can't show everything:** the user imported the file into Google Sheets and accepted that. The session recorded it, saw that it can't show `EX-3`, a double-click in the PC's program, and kept the pull request back. The skill didn't say which rule wins: it does now (`04d305d`).
- **t6-2c, a new session with a check made another way that does show it:** recorded with how it was made and that the user accepted it (`WF-10`). It opened pull request [#5 there](https://github.com/davamix/phase-kit-try/pull/5): one CI run on its last commit, passed; nine links, all to files that exist, those the pull request changes on its branch, the plan and SPEC.md on `main` (`WF-9`); P5-D9 listed for review with its SPEC version (`WF-29`).
- **Not tried:** a measurement that agrees with its assumption (P7-D2), a deviation that the user chooses with the gate on (Review `Agreed`), and a check of Claude's made another way (Q2).

### 2026-12-19 (T5, the documents' tries)

Three `claude -p` sessions with this branch's kit (`b2142fa`), on Plant Water's new P5, "Export", set up by hand on the try repository's `main` (`836d8bb`). Claude checked each point in the files, not only in the reports.

- **t5-1, `phase-docs` with every gate on:** P5's SPEC v0.1 and handover (`63340cf` there).
  - The quoted links lead to the specification's §4.3 and §4.4 from P5's folder: 6 relative links, none broken (`DO-2`).
  - SPEC §4.3.5 holds five things measured while it was written, each with its command, system and date (`DO-14`, `WF-25`).
  - Q2, which file form the user's spreadsheet program reads, says "T1 measures it": the session left it to a task unprompted, so no question was added by hand (`WF-24`).
  - `W-3`, which the plan registered from the start, is in the handover with its ID (`LS-7`).
- **t5-2, the review, every answer as drafted:** one commit (`21d3f3c` there) with the SPEC, its handover and the plan's status. `Ready v0.1`, no change-log row; five questions in §9.1, Q2 still in §9 (`WF-12`, `WF-24`); the handover no longer says that the SPEC waits (`WF-4`).
- **t5-3, `phase-docs` with the `phase-spec` gate off,** on a local copy with no remote: `Ready v0.1`, eight answers and four decisions starting `Assumed:`, its Q4 for T1 still open and unmarked, and no change-log row about the assumptions (`WF-12`, `WF-24`, P7-D3).
- **Wording fixed after them,** all P7's own: a probe may read a setting but not change it, and a measurement that needs the user is a task; what the review updates in the handover also covers its Status row, links to questions that moved, and the session log.

### 2026-12-19

- Done: SPEC.md v0.1 and this handover, from plan v0.12 and specification v0.14. Then Daniel's review: SPEC.md v0.2, with plan v0.13 and specification v0.15.
