# P1 — Test harness: Handover

| | |
|---|---|
| **Status** | In progress |
| **Spec** | [SPEC.md](SPEC.md), version v0.2 |
| **Branch** | `phase/p1-test-harness` |
| **Last session** | 2026-12-10 |

This document tracks the phase as it's built. Update it at the end of every session, so the next one can continue from here.

## Prompt to start or continue

Paste this prompt into a new Claude Code session to start or continue the phase. When the phase is done, replace it with "Phase done: no prompt needed."

```text
Start or continue phase P1 (Test harness) of phase-kit.

1. Use the phase-kit:phase-start skill for P1. Read only docs/phases/P1-test-harness/HANDOVER.md and SPEC.md; they contain everything needed.
2. Carry on from "Next steps" in the handover. Work through the tasks in SPEC.md §7 in order, on branch phase/p1-test-harness. Commit after each task, once the checks pass.
3. Follow SPEC.md. If something in it is wrong or unclear, follow the review gates in CLAUDE.md: if the deviation gate is on, stop and ask me before changing course. Record every decision or deviation in the handover.
4. T1(a) needs a throwaway workflow on a probe branch: delete the branch once its runs are read. T1(b) needs me on my Windows PC, in VS Code: give me the steps to try, one at a time. Until P3, the installed phase-kit 0.1.0 drives the work.
5. Before the session ends, or once all tasks are done, use the phase-kit:handover skill. When the done criteria pass, it opens the pull request; if the pr gate is on, wait for me to merge it.
```

## Current state

Nothing built yet. SPEC.md v0.2 is agreed and Ready; the phase started on 2026-12-10.

## Next steps

1. T1: measure, as SPEC.md §7 says.

## Tasks

The task IDs come from SPEC.md §7.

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

## Decisions and deviations

Anything decided during implementation that SPEC.md doesn't say, or that changes it. A change to a requirement goes into SPEC.md, the plan or the specification first. Review: `—` when the decision settles a point SPEC.md left open; `To review` when it was taken with a review gate off, or the user should see it; `Agreed` once they have.

| ID | Date | Decision | Reason | Review |
|---|---|---|---|---|

## Known issues

- `deliberate_bugs.py` starts a bare `bash`; on Daniel's PC that is WSL's launcher (`FB-1`). P2 fixes it. Its tests may need `W-1`'s marks on Windows until then.

## Pending wiring

Connections to other phases left for later. ID `—` until `phase-close` registers the item in plan §5.4. For: the phase that completes it, or `—` if not chosen yet.

| ID | What | For |
|---|---|---|
| W-1 | If T1 finds that a bare `bash` isn't Git Bash on GitHub's Windows runners, the `deliberate_bugs.py` tests that start a shell are marked as expected to fail on Windows; P2 removes the marks. | P2 |

## How to verify

Nothing to verify yet. Once T2 is done: `python3 -I -m unittest discover -s tests -v` from the repository's root (`python` on Windows).

## Session log

Newest first.

### 2026-12-10

- Done: SPEC.md v0.1 and this handover written, with `phase-docs`.
- Notes: the phase waits for the SPEC's review (the `phase-spec` gate is on).
