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

1. T5: set up P5, "Export", in the try repository, then the documents' tries (SPEC §4.3.4). Each runs in a new session that loads this branch's kit.
2. Then T6, the work's tries.

## Tasks

The task IDs come from SPEC.md §7.

| Task | Status | Notes |
|---|---|---|
| T1 | Done | CONTRACT.md §1, §3, §6, §7 and §8, with SPEC §4.2's wording. The version stays 2. |
| T2 | Done | The SPEC template's §4.3 and §9; the HANDOVER template's introduction, prompt, "Decisions and deviations" and "Pending wiring"; the README's "Install". |
| T3 | Done | `phase-docs`, as SPEC §4.3.1 says. Still to try in T5. |
| T4 | Done | `phase-start` and `handover`, as SPEC §4.3.2 and §4.3.3 say. Still to try in T6. |
| T5 | To do | |
| T6 | To do | |
| T7 | To do | |

## Decisions and deviations

Anything decided during implementation that SPEC.md doesn't say, or that changes it. A change to a requirement goes into SPEC.md, the plan or the specification first. Review: `—` when the decision settles a point SPEC.md left open; `To review` when it was taken with a review gate off, or the user should see it; `Agreed` once they have.

| ID | Date | Decision | Reason | Review |
|---|---|---|---|---|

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

### 2026-12-19

- Done: SPEC.md v0.1 and this handover, from plan v0.12 and specification v0.14. Then Daniel's review: SPEC.md v0.2, with plan v0.13 and specification v0.15.
