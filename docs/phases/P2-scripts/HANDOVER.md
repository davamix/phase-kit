# P2 — Scripts on Windows, and the bug runner: Handover

| | |
|---|---|
| **Status** | Not started |
| **Spec** | [SPEC.md](SPEC.md), version v0.3 |
| **Branch** | `phase/p2-scripts` |
| **Last session** | 2026-12-11 |

This document tracks the phase as it's built. Update it at the end of every session, so the next one can continue from here.

## Prompt to start or continue

Paste this prompt into a new Claude Code session to start or continue the phase. When the phase is done, replace it with "Phase done: no prompt needed."

```text
Start or continue phase P2 (Scripts on Windows, and the bug runner) of phase-kit.

1. Use the phase-kit:phase-start skill for P2. Read only docs/phases/P2-scripts/HANDOVER.md and SPEC.md; they contain everything needed. If "Next steps" starts with the triage of FB-28, do it with me first, before the phase starts.
2. Carry on from "Next steps" in the handover. Work through the tasks in SPEC.md §7 in order, on branch phase/p2-scripts. Commit after each task, once the checks pass.
3. Follow SPEC.md. If something in it is wrong or unclear, follow the review gates in CLAUDE.md: with the deviation gate on, stop and ask me before changing course. Record every decision or deviation in the handover.
4. Notes for this phase:
   - P2 is built in the main checkout, F:\Development\phase-kit, on its branch, as P3 was: P4 waits for P2 (plan v0.7 §6.1). That folder is switched to the phase-kit-dev marketplace, so sessions there load this branch's kit, P2's changed skills included. Documents for main go through a temporary worktree on origin/main.
   - The installed phase-kit 0.1.0 stops on this repository's contract 2. If a session in the main checkout lists no phase-kit skills, check the phase-kit-dev junction first (SPEC §2.2).
   - To try a changed skill on a scratch project, use try-kit's new-session way (SPEC §2.2).
   - Deliberate bugs: the kit-bugs skill, with its old steps until T2 and T5 are committed, then the branch's own runner (SPEC §4.3.9).
   - The pull request is a draft from T1. The installed handover skill would create a second one (FB-27): at its pull request step, update the draft with `gh pr edit --body-file` and `gh pr ready` instead (P2-D6).
5. Before the session ends, or once all tasks are done, use the phase-kit:handover skill. When the done criteria pass, it opens the pull request; with the pr gate on, wait for me to merge it.
```

## Current state

Not started. SPEC.md v0.3 is `Ready`. P3 is merged, so `main` follows contract 2, and this handover has its "For later phases" section. Nothing is built yet: `deliberate_bugs.py` still starts a bare `bash`, and on Windows its two tests marked for `W-1` fail as expected.

## Next steps

1. **Triage `FB-28` with Daniel, before the phase starts.** It is in docs/FEEDBACK.md, and is about `deliberate_bugs.py`, which P2 owns (SPEC §2.2). Show it with a suggested decision and the requirement it would become. Apply his answer with `doc-review`: the specification, then the plan's coverage, then the register, all on `main`. If it is accepted for P2, bring this SPEC in line with `phase-docs`: a new version, with the fix and its test in a task's scope.
2. Start the phase with `phase-start` in the main checkout, which creates the branch there (plan v0.7 §6.1). Then T1: the measurements of Git Bash started from Python, on Daniel's PC from both shells. Then push the branch and open the draft pull request.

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

- On Windows, `deliberate_bugs.py` starts WSL's launcher instead of Git Bash (`FB-1`), so its two tests marked for `W-1` fail as expected. T2 fixes it.
- `deliberate_bugs.py` reads `unittest`'s summary line as a test's name (`FB-26`). Until T5, deliberate bugs on this repository's tests need `kit-bugs`'s wrapper.

## Pending wiring

Connections to other phases left for later. ID `—` until `phase-close` registers the item in plan §5.4. For: the phase that completes it, or `—` if not chosen yet.

| ID | What | For |
|---|---|---|
| — | The specification's §4.2 and §6 describe 0.1.0's scripts and name `wait_ci.sh`, which P2 replaces with `wait_ci.py`. P6 brings them to 0.2.0 with the release, as it does the README and the CHANGELOG. | P6 |

## For later phases

What this phase leaves for a later one: a decision, a limit, something left out of scope, a pitfall. `handover` adds items as they come up, `phase-close` completes the section, and `phase-docs` reads it when it writes a later phase's documents. For: a phase ID, several (`P4, P5`), or `Any`. What: the knowledge itself, in a sentence or two. Where: the exact place that says more, a file and section, or an ID.

| For | What | Where |
|---|---|---|

## How to verify

- The tests: `python -I -m unittest discover -s tests -v` from the repository's root, in Git Bash and in PowerShell (`python3` on Linux). Until T2, the 2 marked for `W-1` fail as expected on Windows.
- The documents: `python -I plugins/phase-kit/scripts/check_docs.py`.

## Session log

Newest first.

### 2026-12-11, after P3's close

- Daniel's decision: P2 starts now, built in the main checkout, and P4 waits for it (plan v0.7). SPEC v0.3 says so, and takes P3's "For later phases" rows for P2 and `Any`. `FB-28` is triaged first, in P2's first session.

### 2026-12-11

- Done: SPEC.md v0.1 and this handover written, with `phase-docs`, after the triage of `FB-26` and `FB-27` (specification v0.7, plan v0.4). Then the SPEC's review: Q1 to Q4 answered as drafted, D-3 clarified in plan v0.5 (Q1), SPEC v0.2 `Ready`.
- Notes: Daniel asked to review P3's SPEC too before either phase starts.
