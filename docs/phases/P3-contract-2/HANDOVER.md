# P3 — Contract 2: Handover

| | |
|---|---|
| **Status** | Not started |
| **Spec** | [SPEC.md](SPEC.md), version v0.1 |
| **Branch** | `phase/p3-contract-2` |
| **Last session** | 2026-12-11 |

This document tracks the phase as it's built. Update it at the end of every session, so the next one can continue from here.

## Prompt to start or continue

Paste this prompt into a new Claude Code session to start or continue the phase. When the phase is done, replace it with "Phase done: no prompt needed."

```text
Start or continue phase P3 (Contract 2) of phase-kit.

1. Use the phase-kit:phase-start skill for P3. Read only docs/phases/P3-contract-2/HANDOVER.md and SPEC.md; they contain everything needed.
2. Carry on from "Next steps" in the handover. Work through the tasks in SPEC.md §7 in order, on branch phase/p3-contract-2. Commit after each task, once the checks pass; T3 and T4 are pushed together (P3-D5).
3. Follow SPEC.md. If something in it is wrong or unclear, follow the review gates in CLAUDE.md: with the deviation gate on, stop and ask me before changing course. Record every decision or deviation in the handover.
4. Notes for this phase:
   - P3 runs beside P2 (plan PQ-3). Where P3 is built, and how its sessions load its own kit in VS Code, is SPEC Q1: see its answer in SPEC §9.1.
   - Until T3, the installed phase-kit 0.1.0 drives the work. From T3 on, this branch is on contract 2, the installed kit stops on it, and sessions load this branch's kit.
   - Moving this repository to contract 2 (T4) needs my go-ahead, and my agreement to P1's "For later phases" rows.
   - Deliberate bugs on check_docs.py: the kit-bugs skill, as it is on this branch (until P2 is merged, with its unittest wrapper and, on Windows, a runner that starts Git Bash).
   - The pull request is a draft from T1. The handover skill would create a second one (FB-27): at its pull request step, update the draft with `gh pr edit --body-file` and `gh pr ready` instead (P3-D6).
5. Before the session ends, or once all tasks are done, use the phase-kit:handover skill. When the done criteria pass, it opens the pull request; with the pr gate on, wait for me to merge it.
```

## Current state

Not started. SPEC.md v0.1 waits for its review (the `phase-spec` gate is on). This repository follows contract 1, and the installed phase-kit 0.1.0 drives the work.

## Next steps

1. Once SPEC.md is `Ready`, start the phase with `phase-start`, as Q1's answer says, and run T1 with Daniel: a VS Code session in P3's working copy loads P3's branch's kit.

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

## Decisions and deviations

Anything decided during implementation that SPEC.md doesn't say, or that changes it. A change to a requirement goes into SPEC.md, the plan or the specification first. Review: `—` when the decision settles a point SPEC.md left open; `To review` when it was taken with a review gate off, or the user should see it; `Agreed` once they have.

| ID | Date | Decision | Reason | Review |
|---|---|---|---|---|

## Known issues

- Between T3 and T4, the repository's own check fails by design: CONTRACT.md says 2, and the documents still say 1 (P3-D5).

## Pending wiring

Connections to other phases left for later. ID `—` until `phase-close` registers the item in plan §5.4. For: the phase that completes it, or `—` if not chosen yet.

| ID | What | For |
|---|---|---|

## How to verify

- The tests: `python -I -m unittest discover -s tests -v` from the repository's root (`python3` on Linux).
- The documents and the templates: `python -I plugins/phase-kit/scripts/check_docs.py`, and the same with `--templates`.

## Session log

Newest first.

### 2026-12-11

- Done: SPEC.md v0.1 and this handover written, with `phase-docs`, after P2's SPEC was agreed.
- Notes: the phase waits for the SPEC's review (the `phase-spec` gate is on).
