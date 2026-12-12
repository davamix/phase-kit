# P6 — Release 0.2.0: Handover

| | |
|---|---|
| **Status** | In progress |
| **Spec** | [SPEC.md](SPEC.md), version v0.2 |
| **Branch** | `phase/p6-release` |
| **Last session** | 2026-12-12 |

This document tracks the phase as it's built. Update it at the end of every session, so the next one can continue from here.

## Prompt to start or continue

Paste this prompt into a new Claude Code session to start or continue the phase. When the phase is done, replace it with "Phase done: no prompt needed."

```text
Start or continue phase P6 (Release 0.2.0) of phase-kit.

1. Use the phase-kit:phase-start skill for P6. Read only docs/phases/P6-release/HANDOVER.md and SPEC.md; they contain everything needed.
2. Carry on from "Next steps" in the handover. Work through the tasks in SPEC.md §7 in order, on branch phase/p6-release. Commit after each task, once the checks pass.
3. Follow SPEC.md. The review gates are those in CLAUDE.md's Process section, unless this prompt changes them for this session. If something in SPEC.md is wrong or unclear: if the deviation gate is on, stop and ask me before changing course; if it is off, make the smallest change that keeps every requirement, and mark it To review. Record every decision or deviation in the handover.
4. Notes for this phase:
   - P6 is built in the main checkout, on its branch. The folder is switched to phase-kit-dev, so sessions there load this branch's kit. If a session lists no phase-kit skills, check the junction first.
   - The pull request is a draft from T1 (P6-D1). At the end, the handover skill updates it and marks it ready.
   - T1 adds tests: show they can fail with the kit-bugs skill before T1's commit, and never run the tests while a bug run changes deliberate_bugs.py.
   - T4 to T8 use claude -p sessions, as the try-kit skill and SPEC §4.3.4 say. Each prompt gives every answer and go-ahead, names the one repository the session may change, and says where to stop. While one runs, don't edit the kit or switch this checkout's branch. Watch the account's 5-hour usage limit: run them one at a time, apart from the two parallel phases.
   - After T4, ask me for my part of the gates-on run in VS Code (SPEC §6.2, A3), and wait for its result. In T8, show me the "For later phases" rows before the commit.
   - Nothing is tagged or published on this repository without my go-ahead, and nothing is deleted on GitHub.
5. Before the session ends, or once all tasks are done, use the phase-kit:handover skill. When the done criteria pass, it opens the pull request. If the pr gate is on, wait for me to merge it; if it is off, the skill merges it once CI passes. After the merge: the phase-kit:release skill, which waits for my go-ahead, then phase-kit:phase-close.
```

## Current state

In progress: T1 to T3 are done. SPEC.md v0.2 is `Ready`: Daniel answered Q1 to Q6 as drafted, with his go-ahead to create the two private repositories of the runs (Q1). P1 to P5 are `Done`, and the main checkout, on this branch, is switched to `phase-kit-dev`.

## Next steps

1. T4: the gates-on run, sessions on-1 to on-4 (SPEC §4.3.4, §4.3.5), then ask Daniel for A3.

## Tasks

The task IDs come from SPEC.md §7.

| Task | Status | Notes |
|---|---|---|
| T1 | Done | `unittest_exception` finds the traceback after a test's description; two new tests; 6 deliberate bugs, all caught (session log). Draft pull request [#6](https://github.com/davamix/phase-kit/pull/6) opened by `phase-start`. |
| T2 | Done | The status line names releases only: the template, `project-init` step 5, `plan-draft` step 13, `release` step 8, and the sample project. The runs (T4 to T7) try the three skills. |
| T3 | Done | Version 0.2.0; the CHANGELOG entry, marked "not released yet" until T10; the README's tag example and "Update it". |
| T4 | To do | |
| T5 | To do | Needs Daniel's A3 first |
| T6 | To do | |
| T7 | To do | |
| T8 | To do | Daniel sees the rows before the commit |
| T9 | To do | |
| T10 | To do | |
| T11 | To do | |

## Decisions and deviations

Anything decided during implementation that SPEC.md doesn't say, or that changes it. A change to a requirement goes into SPEC.md, the plan or the specification first. Review: `—` when the decision settles a point SPEC.md left open; `To review` when it was taken with a review gate off, or the user should see it; `Agreed` once they have.

| ID | Date | Decision | Reason | Review |
|---|---|---|---|---|

## Known issues

None yet.

## Pending wiring

Connections to other phases left for later. ID `—` until `phase-close` registers the item in plan §5.4. For: the phase that completes it, or `—` if not chosen yet. P6 completes `W-2`, and leaves none.

| ID | What | For |
|---|---|---|

## For later phases

What this phase leaves for a later one: a decision, a limit, something left out of scope, a pitfall. `handover` adds items as they come up, `phase-close` completes the section, and `phase-docs` reads it when it writes a later phase's documents. For: a phase ID, several (`P4, P5`), or `Any`. What: the knowledge itself, in a sentence or two. Where: the exact place that says more, a file and section, or an ID.

| For | What | Where |
|---|---|---|

## How to verify

Before T1: `python -I plugins/phase-kit/scripts/check_docs.py` passes on `main`, with P6 `Spec draft` in plan §5.1.

## Session log

Newest first.

### 2026-12-12 (implementation)

- Done: `phase-start` (P6 `In progress` on `main`, the branch, draft [#6](https://github.com/davamix/phase-kit/pull/6)); T1, `FB-29`; T2, `FB-30`; T3, the version, the CHANGELOG and the README.
- T1's tests, in `ReadingFailures`: `test_unittest_tests_with_a_description` failed before the fix, with "(no message)" for each test. `test_a_unittest_failure_without_its_traceback_takes_no_other_ones` passed already: it keeps the fix from reading on into the next failure.
- T1's deliberate bugs, with `kit-bugs`: this checkout's runner, `unittest` on `test_deliberate_bugs.py` filtered with `-k unittest`. Caught 6 of 6, exit 0, the script restored.

  | Bug | What it breaks | Caught by |
  |---|---|---|
  | B1-old-code | the code before the fix | `test_unittest_tests_with_a_description` |
  | B2-one-line-only | a description of two lines | `test_unittest_tests_with_a_description` (`LongDescriptionTest`) |
  | B3-takes-the-next-failures | a failure with no traceback takes the next one's | `test_a_unittest_failure_without_its_traceback_takes_no_other_ones` |
  | B4-no-end-check | a log that ends after the description | the same (`IndexError`) |
  | B5-separator-kept | the block starts at the dashed line | both new tests, `test_unittest_for_real` |
  | B6-always-none | the wrong separator gives up | both new tests, `test_unittest_for_real` |

- The 76 tests pass on Daniel's PC from Git Bash and from PowerShell, with Python 3.12.

### 2026-12-12 (review)

- Done: Daniel agreed the SPEC, with Q1 to Q6 answered as drafted. Specification v0.11 records Q3 in `DO-11`, and plan v0.10 records Q4 and Q5. SPEC.md v0.2 is `Ready`.

### 2026-12-12

- Done: SPEC.md v0.1 and this handover, written by `phase-docs`.
- Measured for it: `FB-29` reproduced with a probe on Python 3.12, for a failure, an error and subtests; this checkout's `check_docs.py` run, read only, on exam-practice-simulator: 7 errors, one of them its hand-written `Kit feedback` line, which P5's handover says it doesn't have.
- Found: P2 and P3 never ran in parallel, so `WF-8` is still untried, though plan §5.3 says otherwise (Q4).
