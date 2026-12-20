# P10 — Releases, and the scripts: Handover

| | |
|---|---|
| **Status** | Not started |
| **Spec** | [SPEC.md](SPEC.md), version v0.1 |
| **Branch** | `phase/p10-releases-and-scripts` |
| **Last session** | 2026-12-20 |

This document tracks the phase as it's built. Each task's commit updates the task's row and "Next steps", and the end of every session the rest, so the next one can continue from here.

## Prompt to start or continue

Paste this prompt into a new Claude Code session to start or continue the phase. When the phase is done, replace it with "Phase done: no prompt needed."

```text
Start or continue phase P10 (Releases, and the scripts) of phase-kit.

1. Use the phase-kit:phase-start skill for P10. Read only docs/phases/P10-releases-and-scripts/HANDOVER.md and SPEC.md; they contain everything needed.
2. Carry on from "Next steps" in the handover. Work through the tasks in SPEC.md §7 in order, on branch phase/p10-releases-and-scripts. Commit after each task, once the checks pass, with the handover's row for the task and its "Next steps" updated.
3. Follow SPEC.md. The review gates are those in CLAUDE.md's Process section, unless this prompt changes them for this session. If something in SPEC.md is wrong or unclear: if the deviation gate is on, stop and ask me before changing course; if it is off, make the smallest change that keeps every requirement, and mark it To review. Record every decision or deviation in the handover.
4. SPEC.md is a draft: it waits for my review, with Q1 to Q3 open. Work in the main checkout, F:\Development\phase-kit, whose folder loads the kit being built. The pull request opens early, as a draft (P10-D12). P10 changes skills that this session uses: after T4 and T6, start a new session, or run /reload-plugins, so that the changed ones load. T7 and T8 try the skills with the try-kit project skill, in about nine sessions: start T8's once the account's 5-hour limit has room. Only T8's release, in davamix/phase-kit-try, changes anything on GitHub. One check of mine comes before the pull request is ready (SPEC §6.2).
5. Before the session ends, or once all tasks are done, use the phase-kit:handover skill. When the done criteria pass, it opens the pull request. If the pr gate is on, wait for me to merge it; if it is off, the skill merges it once CI passes, and closes the phase.
```

## Current state

Nothing is built yet. SPEC.md v0.1 is a draft, waiting for Daniel's review: Q1 to Q3 are open. What the design relies on was measured while it was written (SPEC §4.2).

## Next steps

1. Daniel's review of SPEC.md: Q1 (where the warning about the brief goes), Q2 (a private project with nobody to answer), Q3 (his check in VS Code) and the decisions P10-D1 to P10-D12.
2. Q2's answer changes `WF-33`, so it goes into the specification first, with `doc-review`. Then SPEC.md quotes the new version.
3. Then T1: CONTRACT.md §6, §9 and §10, and the four templates, with the wording of SPEC §4.2.

## Tasks

The task IDs come from SPEC.md §7. Status: `To do`, `In progress`, `Blocked`, `In review` (the last task, while the pull request is open) or `Done`.

| Task | Status | Notes |
|---|---|---|
| T1 | To do | |
| T2 | To do | |
| T3 | To do | |
| T4 | To do | |
| T5 | To do | |
| T6 | To do | |
| T7 | To do | |
| T8 | To do | |
| T9 | To do | |

## Decisions and deviations

Anything decided during implementation that SPEC.md doesn't say, or that changes it. A change to a requirement goes into SPEC.md, the plan or the specification first. Review: `—` when the decision settles a point SPEC.md left open, and it stays `—` after any review; `To review` when it was taken with a review gate off, or the user should see it; `Agreed` once they have, which their merge of the pull request says too. A decision that SPEC.md takes over keeps its row, which names the SPEC version that holds it.

| ID | Date | Decision | Reason | Review |
|---|---|---|---|---|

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
| P11 | The README's "Start a project" offers to save the brief as `BRIEF.md`, and doesn't say what becomes of it: it stays out of a public project's repository, and a private one's user is asked. | [SPEC.md §4.3.4](SPEC.md#434-project-init); README.md |

## How to verify

Nothing to verify yet: only these documents exist. `python -I plugins/phase-kit/scripts/check_docs.py` checks them.

## Session log

Newest first.

### 2026-12-20

- Done: SPEC.md v0.1 and this handover, from plan v0.22 and specification v0.23, after the triage of `FB-115` to `FB-126`.
- Measured on clones of the projects built with the kit, and from both shells (SPEC §4.2): the tag's commit, the published notes against the saved ones, a release's local date, CI's result with its commit, git's local exclude file, the length of assumed items, and what it costs to read the other phases' rows.
- Found meanwhile: the published notes differ from the saved ones by one line end, which `gh` adds, so a byte-for-byte check would always fail. And this repository at P7's merge, `4b32174`, has the very row that P7 made untrue, so `FB-125`'s fix is tried on the case that showed it.
