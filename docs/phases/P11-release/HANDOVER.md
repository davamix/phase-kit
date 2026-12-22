# P11 — Release 0.3.0: Handover

| | |
|---|---|
| **Status** | Not started |
| **Spec** | [SPEC.md](SPEC.md), version v0.1 |
| **Branch** | `phase/p11-release` |
| **Last session** | 2026-12-22 |

This document tracks the phase as it's built. Each task's commit updates the task's row and "Next steps", and the end of every session the rest, so the next one can continue from here.

## Prompt to start or continue

Paste this prompt into a new Claude Code session to start or continue the phase. When the phase is done, replace it with "Phase done: no prompt needed."

```text
Start or continue phase P11 (Release 0.3.0) of phase-kit.

1. Use the phase-kit:phase-start skill for P11. Read only docs/phases/P11-release/HANDOVER.md and SPEC.md; they contain everything needed.
2. Carry on from "Next steps" in the handover. Work through the tasks in SPEC.md §7 in order, on branch phase/p11-release. Commit after each task, once the checks pass, with the handover's row for the task and its "Next steps" updated.
3. Follow SPEC.md. The review gates are those in CLAUDE.md's Process section, unless this prompt changes them for this session. If something in SPEC.md is wrong or unclear: if the deviation gate is on, stop and ask me before changing course; if it is off, make the smallest change that keeps every requirement, and mark it To review. Record every decision or deviation in the handover.
4. Work in the main checkout, F:\Development\phase-kit, whose folder loads the kit being built. The pull request opens early, as a draft (P11-D1). The tries and the acceptance run take about twelve new sessions over three usage windows (SPEC §4.3.7): tell me before starting them. A3 is mine, in VS Code, before the pull request.
5. Before the session ends, or once all tasks are done, use the phase-kit:handover skill. When the done criteria pass, it opens the pull request. If the pr gate is on, wait for me to merge it; if it is off, the skill merges it once CI passes. After the merge: the phase-kit:release skill, which waits for my go-ahead, then phase-kit:phase-close.
```

## Current state

Nothing is built yet. SPEC.md v0.1 is Ready, with Q1 answered as drafted. P8, P9 and P10, on which P11 depends, are `Done`. Plan §5.4 has no `Open` item. What the design relies on was measured while it was written (SPEC §4.3.1, §2.2).

## Next steps

1. T1: the change log's check in `check_docs.py`, its tests in `FindsInTheChangeLog`, and the deliberate bugs (SPEC §4.3.1, §6.1).

## Tasks

The task IDs come from SPEC.md §7. Status: `To do`, `In progress`, `Blocked`, `In review` (the last task, while the pull request is open) or `Done`.

| Task | Status | Notes |
|---|---|---|
| T1 | To do | |
| T2 | To do | |
| T3 | To do | With Q1's decision (SPEC §9.1): a secret in the brief is named with the personal data, never quoted. |
| T4 | To do | |
| T5 | To do | |
| T6 | To do | |
| T7 | To do | |
| T8 | To do | |
| T9 | To do | |
| T10 | To do | |
| T11 | To do | |
| T12 | To do | |

## Decisions and deviations

Anything decided during implementation that SPEC.md doesn't say, or that changes it. A change to a requirement goes into SPEC.md, the plan or the specification first. Review: `—` when the decision settles a point SPEC.md left open, and it stays `—` after any review; `To review` when it was taken with a review gate off, or the user should see it; `Agreed` once they have, which their merge of the pull request says too. A decision that SPEC.md takes over keeps its row, which names the SPEC version that holds it.

| ID | Date | Decision | Reason | Review |
|---|---|---|---|---|

## Known issues

None yet.

## Pending wiring

Connections to other phases left for later. ID: the `W-n` that the plan gave the item from the start, or `—` until `phase-close` registers it in plan §5.4. For: the phase that completes it, or `—` if not chosen yet.

| ID | What | For |
|---|---|---|

## For later phases

What this phase leaves for a later one, and what that phase couldn't learn from the code, the tests, CLAUDE.md or a project skill: a decision, a limit, something left out of scope, a pitfall. `handover` adds items as they come up, `phase-close` completes the section, and `phase-docs` reads it when it writes a later phase's documents. For: the phases it is for when the plan has them (`P4`, or `P4, P5`), or `Any`. What: the knowledge itself, in a sentence or two. Where: the exact place that says more, a file and section, or an ID.

| For | What | Where |
|---|---|---|
| Any | Still untried after P11's run: a tag or published notes that don't match; a release whose UTC day isn't the local one; a brief that git's history holds already; a repository created with the first commit, with 0.3.0's handling of the brief. | [SPEC.md §3, Out of scope](SPEC.md#out-of-scope) |

## How to verify

- `python -I .claude/skills/kit-checks/checks.py`: every check of CLAUDE.md at once.
- `python -I -m unittest discover -s tests -p 'test_check_docs.py' -k FindsInTheChangeLog`: the change log's check, once T1 is done.

## Session log

Newest first.

### 2026-12-22, SPEC

- Done: SPEC.md v0.1 and this handover, from plan v0.26 and specification v0.25, after the triage of `FB-128` to `FB-134`.
- Measured, on Windows 11 with Python 3.12.8 (SPEC §4.3.1 and §2.2): the change logs of the four projects built with the kit and of the three try repositories, 59 logs and 256 rows, each running one way, each header matching its newest row; this checkout's `check_docs.py` on the three try repositories, with no error or warning; `shelf-life-off`'s state and its three assumed items; and the moments where the tries start.
- Found meanwhile: CONTRACT.md §6 has held `NF-5`'s exception for a kept brief since P10's T1, which the triage of `FB-129` and plan v0.25 had missed. Plan v0.26 and the register say so; only CLAUDE.md's line in a project that keeps its brief still lacks it.
- The review: Q1 agreed as drafted, and nothing else changed: SPEC.md v0.1, Ready. Daniel asked to start P11 in the same answer.
