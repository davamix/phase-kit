# P9 — Starting a project, and its documents: Handover

| | |
|---|---|
| **Status** | In progress |
| **Spec** | [SPEC.md](SPEC.md), version v0.2 |
| **Branch** | `phase/p9-starting-a-project` |
| **Last session** | 2026-12-20 |

This document tracks the phase as it's built. Each task's commit updates the task's row and "Next steps", and the end of every session the rest, so the next one can continue from here.

## Prompt to start or continue

Paste this prompt into a new Claude Code session to start or continue the phase. When the phase is done, replace it with "Phase done: no prompt needed."

```text
Start or continue phase P9 (Starting a project, and its documents) of phase-kit.

1. Use the phase-kit:phase-start skill for P9. Read only docs/phases/P9-starting-a-project/HANDOVER.md and SPEC.md; they contain everything needed.
2. Carry on from "Next steps" in the handover. Work through the tasks in SPEC.md §7 in order, on branch phase/p9-starting-a-project. Commit after each task, once the checks pass, with the handover's row for the task and its "Next steps" updated.
3. Follow SPEC.md. The review gates are those in CLAUDE.md's Process section, unless this prompt changes them for this session. If something in SPEC.md is wrong or unclear: if the deviation gate is on, stop and ask me before changing course; if it is off, make the smallest change that keeps every requirement, and mark it To review. Record every decision or deviation in the handover.
4. Work in the main checkout, F:\Development\phase-kit, whose folder loads the kit being built. The pull request opens early, as a draft (P9-D15). P9 changes phase-close, which closes it: after T5, start a new session, or run /reload-plugins, so that the changed skills load. T6 to T8 try the skills with the try-kit project skill, and change nothing on GitHub (P9-D16).
5. Before the session ends, or once all tasks are done, use the phase-kit:handover skill. When the done criteria pass, it opens the pull request. If the pr gate is on, wait for me to merge it; if it is off, the skill merges it once CI passes, and closes the phase.
```

## Current state

Nothing is built yet. SPEC.md v0.2 is Ready. One question is open, Q1, which T1 measures. The rest of what the design relies on was measured while it was written (SPEC §4.2).

## Next steps

1. T6 to T8: the five tries that run again (session log), on new copies. Check the files they wrote against SPEC §4.3.5.
2. T9: the feedback register, on `main`, for what the tries found outside P9's lines. `try-kit`'s text is written. Then the handover.

## Tasks

The task IDs come from SPEC.md §7. Status: `To do`, `In progress`, `Blocked`, `In review` (the last task, while the pull request is open) or `Done`.

| Task | Status | Notes |
|---|---|---|
| T1 | Done | Q1 measured (P9-D17). CONTRACT.md §1, §3, §9 and §10, with the wording of SPEC §4.2. §1's table also says that `doc-review` changes a handover. |
| T2 | Done | The five templates. This handover uses the new text of "For later phases" too. |
| T3 | Done | `project-init` steps 2 to 5, 8 and 9. What step 9 says about the repository and the defaults, it says whatever the `spec` gate. |
| T4 | Done | `doc-review` steps 2 to 5 and 8, "Rounds with a gate off" and "Reviewing the assumptions". The rule on a release not planned yet stands in step 2, where the answer is applied, rather than in step 4. The review of a phase's assumptions also gets a commit message. |
| T5 | Done | `plan-draft` step 6. `phase-close` steps 3 and 6, and its report names the rows carried on or removed. |
| T6 | In progress | Try 1 passes. Tries 2 and 3 showed a gap each, fixed; both run again. |
| T7 | In progress | The three tries pass. Small gaps in `doc-review`'s wording fixed; tries 1 and 3 run again. |
| T8 | In progress | Try 2 passes. Try 1 showed a fault in `phase-close`, fixed; it runs again. |
| T9 | To do | |

## Decisions and deviations

Anything decided during implementation that SPEC.md doesn't say, or that changes it. A change to a requirement goes into SPEC.md, the plan or the specification first. Review: `—` when the decision settles a point SPEC.md left open, and it stays `—` after any review; `To review` when it was taken with a review gate off, or the user should see it; `Agreed` once they have, which their merge of the pull request says too. A decision that SPEC.md takes over keeps its row, which names the SPEC version that holds it.

| ID | Date | Decision | Reason | Review |
|---|---|---|---|---|
| P9-D17 | 2026-12-20 | Q1 measured: a session with nobody to answer has no AskUserQuestion tool, as the assumption says. Without it, the session writes its question as text and ends its turn. So `project-init` says to go on with the defaults instead of ending with questions in text. | Two `claude -p` sessions, Claude Code 2.1.340 on Windows 11, each in an empty folder, were told to ask one question with that tool and to report what came back. One had the tool allowed by name. Both looked for it, found none, and ended by asking in plain text. | — |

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
| P11 | `shelf-life-off` holds its change and its assumption for 1.1 as they were written before `RL-14` and `GT-7`: `EX-4` is rewritten already, with "From 1.1", under "In 1.1" in its specification §2, and §10 has no line for it, nor for `ST-2` and `Q2`, which stay `Assumed`. So the acceptance run can't show a change that waits in §10, unless it sets one up. | [SPEC.md, Out of scope](SPEC.md#out-of-scope); `davamix/shelf-life-off`, specification v0.3 |

## How to verify

- The checks in CLAUDE.md, on `main`: this phase has only its documents so far.

## Session log

Newest first.

### 2026-12-20, T1 to T8

- Done: T1 to T5. The draft pull request is [#10](https://github.com/davamix/phase-kit/pull/10).
- **The tries of T6 to T8,** all eight side by side, each in a new `claude -p` session that loads this checkout's kit, in new folders or on local copies:
  - **T6, try 1, `project-init` with nobody to ask:** passes. Every gate on, kit feedback on, a local repository treated as public; who uses the program became `Q1`. "Quick" became `NF-3`, under 0.5 seconds, `Proposed`. §6's first column is "Command or file". The report lists the defaults, and says that a repository on GitHub is needed before P1 (`WF-18`, `WF-19`, `DO-12`, `DO-13`).
  - **T6, try 2, `project-init` with answers:** passes. What its recommendation named is `Agreed`, the ranges it added are `Proposed`, and the brief's points `Requested` (`DO-12`). **A gap:** nothing asked the report to list what became `Agreed` because the choice was left to Claude. Fixed in steps 2 and 9.
  - **T6, try 3, `plan-draft` with one phase fixed:** it kept the phase, and the plan names no app's shared files (`DO-13`, `EX-1`). **A gap:** no question about the phase. The session judged that one at the size limit, both the foundation and the release, breaks no rule, and wrote about a split only in §5.1. Step 6 now says that such a phase gets its question (`WF-23`).
  - **T7, try 1, the first review of a specification:** passes. Cheddar cheese moved to 5 days away and Hummus to 6, so the example still shows the limit from both sides (`WF-21`). `Q6` gave two requirements, `CL-6` and `NF-13`, both `Agreed`, and the report names them (`WF-20`).
  - **T7, try 2, the first review of a plan:** passes. The specification got its version first: `NF-14` from `PQ-1`'s answer, and the unknown key in `ST-5` from `PQ-4`, which the real review never added (`WF-20`, P9-D3). Then the plan: D-4, D-8, D-9, D-12, D-14, §2, §3, §4, P1 and the coverage (`WF-22`).
  - **T7, try 3, a review after the release:** passes. `EX-4` is unchanged and waits in §10, with no part for 1.1 in §2; `ST-2` and `Q2` stay `Assumed`, with their line (`RL-14`, `GT-7`). No phase SPEC changed version. The three handover rows that said an assumption waits for a review are corrected (`WF-22`), and the change logs keep the oldest version first (`DO-6`).
  - **T8, try 1, the close of a plan's last phase:** 5 rows, against 13 in the real close. **A fault:** P1's row about PowerShell 5.1's `>` wasn't carried on, because the README says it. `WF-16` doesn't count the README. `phase-close` step 3 now says so.
  - **T8, try 2, the close of a phase with another after it:** passes. 6 rows, against 10 in the real close; what only P4 needs names `P4`; nothing carried on that the tests or CLAUDE.md say (`WF-16`).
- **Wording of `doc-review` fixed after them:** an answer other than the draft assumption, a `Requested` requirement that rests on a confirmed one, the documentation as part of what a project delivers, the marks of a phase SPEC, and which commit holds the handover rows.
- **The usage limit:** the five sessions that tried the fixes hit the account's 5-hour limit before they wrote anything. They started again once it had reset.

### 2026-12-20

- Done: SPEC.md v0.1 and this handover, from plan v0.18 and specification v0.19.
- Measured on clones of the projects built with the kit (SPEC §4.2): whom the "For later phases" rows are for and what they repeat, the order of change logs, and the templates' new lines. Both Shelf Life projects still hold the moments when most of P9's items were found, so the tries start from there.
- Found meanwhile: two examples in the kit name a stack's tools, `adb` and Gradle (`FB-114`, SPEC Q2). And a behaviour confirmed through a plan question never reached Shelf Life's specification, so `WF-20` holds for those questions too (P9-D3).
- The review: everything agreed as drafted. Specification v0.20 and plan v0.19 first, for `FB-114` (Q2), then SPEC.md v0.2, Ready.
