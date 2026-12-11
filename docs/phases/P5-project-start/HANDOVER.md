# P5 — Starting a project, and kit feedback: Handover

| | |
|---|---|
| **Status** | In progress: T1 |
| **Spec** | [SPEC.md](SPEC.md), version v0.1 |
| **Branch** | `phase/p5-project-start` |
| **Last session** | 2026-12-11 |

This document tracks the phase as it's built. Update it at the end of every session, so the next one can continue from here.

## Prompt to start or continue

Paste this prompt into a new Claude Code session to start or continue the phase. When the phase is done, replace it with "Phase done: no prompt needed."

```text
Start or continue phase P5 (Starting a project, and kit feedback) of phase-kit.

1. Use the phase-kit:phase-start skill for P5. Read only docs/phases/P5-project-start/HANDOVER.md and SPEC.md; they contain everything needed.
2. Carry on from "Next steps" in the handover. Work through the tasks in SPEC.md §7 in order, on branch phase/p5-project-start. Commit after each task, once the checks pass.
3. Follow SPEC.md. The review gates are those in CLAUDE.md's Process section, unless this prompt changes them for this session. If something in SPEC.md is wrong or unclear: if the deviation gate is on, stop and ask me before changing course; if it is off, make the smallest change that keeps every requirement, and mark it To review. Record every decision or deviation in the handover.
4. Notes for this phase:
   - P5 is built in the main checkout, on its branch. The folder is switched to phase-kit-dev, so sessions there load this branch's kit (plan §6.1). If a session lists no phase-kit skills, check the junction first. Commit each skill's change whole: a session may load a half-changed one.
   - The pull request is a draft from T1 (P5-D11). At the end, the handover skill updates it and marks it ready.
   - T3 adds tests: show they can fail with the kit-bugs skill before T3's commit, and never run the tests while a bug run changes check_docs.py.
   - T7 and T8 use try-kit. A claude -p session needs --plugin-dir and --add-dir, both <checkout>/plugins/phase-kit, can't run compound commands, and can't wait for an answer: its prompt gives every answer and go-ahead, and says where to stop. No session writes ~/.claude/CLAUDE.md, and T8's one issue goes to the try repository, never to the kit's (SPEC Q5).
   - After T7, ask me for my check of project-init in VS Code (SPEC §6.2), and wait for its result.
5. Before the session ends, or once all tasks are done, use the phase-kit:handover skill. When the done criteria pass, it opens the pull request. If the pr gate is on, wait for me to merge it; if it is off, the skill merges it once CI passes, and closes the phase.
```

## Current state

Started on 2026-12-11, on `phase/p5-project-start`, with the pull request open as a draft (P5-D11). SPEC.md v0.1 is `Ready`: agreed without changes, Q1 to Q5 as drafted, with Daniel's go-ahead for T8's issue on the try repository (Q5). P1 to P4 are `Done`, and the main checkout, on `main`, is switched to `phase-kit-dev`.

## Next steps

1. Once SPEC.md is `Ready`, start the phase with `phase-start` in the main checkout, and run T1: CONTRACT.md's §1, §3, §5, §6 and §9, then push the branch and open the draft pull request.

## Tasks

The task IDs come from SPEC.md §7.

| Task | Status | Notes |
|---|---|---|
| T1 | Done | CONTRACT.md §1, §3, §5, §6 and §9. Draft pull request [#5](https://github.com/davamix/phase-kit/pull/5) opened by `phase-start`. |
| T2 | Done | The CLAUDE.md template's `Kit feedback` and Git lines; the brief's Repository example and Kit feedback section; the specification template names the plan as plain text; the new `templates/PHASE_KIT_FEEDBACK.md`; `sample_project.py` writes the file. |
| T3 | To do | |
| T4 | To do | |
| T5 | To do | |
| T6 | To do | |
| T7 | To do | |
| T8 | To do | |
| T9 | To do | |

## Decisions and deviations

Anything decided during implementation that SPEC.md doesn't say, or that changes it. A change to a requirement goes into SPEC.md, the plan or the specification first. Review: `—` when the decision settles a point SPEC.md left open; `To review` when it was taken with a review gate off, or the user should see it; `Agreed` once they have.

| ID | Date | Decision | Reason | Review |
|---|---|---|---|---|

## Known issues

None yet.

## Pending wiring

Connections to other phases left for later. ID `—` until `phase-close` registers the item in plan §5.4. For: the phase that completes it, or `—` if not chosen yet.

| ID | What | For |
|---|---|---|

## For later phases

What this phase leaves for a later one: a decision, a limit, something left out of scope, a pitfall. `handover` adds items as they come up, `phase-close` completes the section, and `phase-docs` reads it when it writes a later phase's documents. For: a phase ID, several (`P4, P5`), or `Any`. What: the knowledge itself, in a sentence or two. Where: the exact place that says more, a file and section, or an ID.

| For | What | Where |
|---|---|---|
| P6 | exam-practice-simulator's CLAUDE.md has no `Kit feedback` line, and its kit feedback file has its own form. Moving it to contract 2 doesn't add the line: the first skill that would add an item asks (`LS-6`), and `check_docs.py` doesn't check the file. | P5-D1, P5-D2; [SPEC.md §4.3.1](SPEC.md#431-the-contract) |
| P6 | The README's version examples, such as `#v0.1.0`, the specification's §4.2 and the plan's §2.1, which don't list the kit feedback template, are left for the release. | [SPEC.md, Out of scope](SPEC.md#out-of-scope) |

## How to verify

Before T1: `python -I plugins/phase-kit/scripts/check_docs.py` passes on `main`, with P5 `Spec draft` in plan §5.1.

## Session log

Newest first.

### 2026-12-11

- Done: SPEC.md v0.1 and this handover, written by `phase-docs`.
- Notes: the review agreed the SPEC without changes, Q1 to Q5 as drafted, so it stays v0.1 and is `Ready`. Q5's go-ahead: T8 files its one issue on the private try repository.
