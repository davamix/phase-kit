# P6 — Release 0.2.0: Handover

| | |
|---|---|
| **Status** | In progress: T1 to T6 done, T7 half done. Paused on 2026-12-13 until the account's weekly usage limit resets |
| **Spec** | [SPEC.md](SPEC.md), version v0.2 |
| **Branch** | `phase/p6-release` |
| **Last session** | 2026-12-13 |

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
   - Before starting a claude -p session, ask me whether the account's weekly usage limit has reset. My part of the gates-on run, A3, is done.
   - In T8, show me the "For later phases" rows before the commit.
   - Nothing is tagged or published on this repository without my go-ahead, and nothing is deleted on GitHub.
5. Before the session ends, or once all tasks are done, use the phase-kit:handover skill. When the done criteria pass, it opens the pull request. If the pr gate is on, wait for me to merge it; if it is off, the skill merges it once CI passes. After the merge: the phase-kit:release skill, which waits for my go-ahead, then phase-kit:phase-close.
```

## Current state

T1 to T6 are done, and T7 is half done. The work stopped at the account's weekly usage limit, not at a problem.

- **The kit:** `FB-29` and `FB-30` are fixed, and the version is 0.2.0, with its CHANGELOG entry still "not released yet". Draft pull request [#6](https://github.com/davamix/phase-kit/pull/6) is open. Nothing under `plugins/` or `tests/` has changed since T3 (`fd7e968`).
- **The gates-on run is complete:** A2 and Daniel's A3 pass. Shelf Life 1.0.0 is published in `davamix/shelf-life-on`.
- **The gates-off run** is done up to its release: P1 with no stop, P2 and P3 in parallel, and P4 merged (`f752714`). Its 1.0.0 is **neither tagged nor published** in `davamix/shelf-life-off`, and its assumptions aren't reviewed: the usage limit stopped off-5 and off-6 before their first step.
- **Findings:** 37, under Known issues, with a recommendation for each group. Daniel decides them in T9.
- Both run folders are clean and pushed. The main checkout, on this branch, is switched to `phase-kit-dev`.

## Next steps

1. **T7, off-5:** in `../shelf-life-off`, a session that runs `release` 1.0.0 with the go-ahead to tag `f752714` and publish there (Q1), then `phase-close` for P4. Start a new session rather than `claude -c`, which would resume the failed off-6; it writes the notes again, so read them first. Claude had read off-4's notes and agreed to them: no build, no file attached, 145 tests.
2. **T7, off-6:** in a new session there, "What did you assume?", changing nothing. Then a review in a second turn, with `-c`: confirm most items, change one requirement and leave one for later (`GT-4`, A5).
3. **T8:** exam-practice-simulator's move, up to its pull request (SPEC §4.3.7). Daniel sees the "For later phases" rows before the commit.
4. **T9:** show Daniel the findings, with the recommendation under Known issues.

## Tasks

The task IDs come from SPEC.md §7.

| Task | Status | Notes |
|---|---|---|
| T1 | Done | `unittest_exception` finds the traceback after a test's description; two new tests; 6 deliberate bugs, all caught (session log). Draft pull request [#6](https://github.com/davamix/phase-kit/pull/6) opened by `phase-start`. |
| T2 | Done | The status line names releases only: the template, `project-init` step 5, `plan-draft` step 13, `release` step 8, and the sample project. The runs (T4 to T7) try the three skills. |
| T3 | Done | Version 0.2.0; the CHANGELOG entry, marked "not released yet" until T10; the README's tag example and "Update it". |
| T4 | Done | The gates-on run, on-1 to on-4 (session log). Shelf Life's P1 is built; its pull request [#1](https://github.com/davamix/shelf-life-on/pull/1) was merged by Daniel in A3. |
| T5 | Done | Daniel's A3 passed; on-5 and on-6 done (session log). Shelf Life [1.0.0](https://github.com/davamix/shelf-life-on/releases/tag/v1.0.0) is published in its private repository, and its P2 is closed: A2 passes. |
| T6 | Done | The gates-off run, off-1 to off-3 (session log): P1 from the brief with no stop, then P2 and P3 built at the same time, both merged and closed (`WF-8`). |
| T7 | In progress | off-4 done: P4 merged, and `release` stopped for the go-ahead. off-5 and off-6 still to run. |
| T8 | To do | Daniel sees the rows before the commit |
| T9 | To do | |
| T10 | To do | |
| T11 | To do | |

## Decisions and deviations

Anything decided during implementation that SPEC.md doesn't say, or that changes it. A change to a requirement goes into SPEC.md, the plan or the specification first. Review: `—` when the decision settles a point SPEC.md left open; `To review` when it was taken with a review gate off, or the user should see it; `Agreed` once they have.

| ID | Date | Decision | Reason | Review |
|---|---|---|---|---|

## Known issues

**Claude's recommendation on the findings below, for T9.** By Q6's rule, these are worth fixing in 0.2.0:

- **F8 and F29, together:** something taken without review isn't found by `--list-assumed`, which breaks `GT-4`. For example, a plan decision taken with the gate off starts with `Assumed:`, as an answer does, and `check_docs.py` lists it; `phase-docs` says the same for a deviation's question.
- **F20:** `phase-docs` puts into a release's last SPEC every requirement of the release, with the tests and checks that show it. All three last phases written so far missed it or added it by hand (`DO-2`, `RL-1`).
- **F34 and F35:** one sentence each in the skills that push to `main`: what to do when the push is refused, and when another worktree has `main` (`WF-8`).
- **F3, F19, F25 and F31,** if they stay small: a template row that misleads, an artifact's name against a requirement, where the results after the merge go, and garbled names on Windows.

The rest are wording, or ideas for a later release: to the feedback register as `FB-31` and on.

Findings of the runs, for T9 and Daniel's decision (Q6). `on-n KF-n` is an item of that run's own kit feedback file.

| Finding | From | What |
|---|---|---|
| F1 | on-1 KF-1 | `project-init` doesn't say what to do when its round of questions can't be asked, or which Source an answer left to Claude's recommendation gives. |
| F2 | on-1 KF-2 | No rule for the Source of a number Claude adds to a quality the brief asks for in words ("quick"). |
| F3 | on-1 KF-3 | The CLAUDE.md template's Commands row asks for a test command that writes JUnit XML or TRX. The runner reads `unittest` and other console formats without a report, so the row misleads a project on one of them. |
| F4 | on-1 KF-4 | The specification template's §6 table has a "Screen" column, with no word that a project without screens may rename it. |
| F5 | on-2 KF-5 | `doc-review` has no rule for a confirmed draft assumption that holds a behaviour no requirement has. The session added a requirement, `NF-13`, as `Agreed`, and said so in its report. |
| F6 | on-2 KF-6 | `doc-review` doesn't say whether the worked example's data may change when an answer moves a limit the example shows. |
| F7 | on-2 KF-7 | `plan-draft` doesn't say what to do when the specification fixes the phases. The plan template's rules for parallel work name "the dependency container, navigation, the manifest", which are an app's. |
| F8 | on-3 KF-8, off-1 | A plan decision, `D-n`, has no place for `Agreed` or `Assumed`. **Confirmed by off-1:** with the `plan` gate off, its plan's D-1 to D-13 were taken without review, nothing marks them, and `--list-assumed` lists only PQ-1 and PQ-2 from the plan. CONTRACT.md §5 says what is taken without review is findable, and `GT-4` that `doc-review` lists everything assumed. |
| F9 | on-3 KF-9 | `doc-review` step 3 names only some of the plan's sections, and doesn't say to search the plan for each answered ID, as it does for the specification. |
| F10 | on-3 KF-10 | `phase-docs` puts an assumption that a measurement will settle into §9 with the review questions, so the review marks it answered before it is measured. |
| F11 | on-3 KF-11 | `phase-docs` has no rule for a wiring item the plan registered from the start, with this phase as its source: the handover template expects `—` as its ID. |
| F12 | on-3 KF-12 | A requirement quoted word for word can hold links into the specification, which break in the phase folder. |
| F13 | on-4 KF-13 | F10, seen to its end: the review agreed Q1 as "Yes", the measurement showed "No", and the SPEC's answered row still says "Yes". The handover has the result. |
| F14 | on-4 KF-14 | After the review, the handover on `main` still says that the SPEC waits for its review: no skill updates it there. |
| F15 | on-4 KF-15 | The skills' compound commands (`&&`) and worktrees beside the repository don't fit a session limited to one command at a time and to its folder. It comes from how the runs are made, not from a user's session. |
| F16 | on-4 KF-16 | `deliberate_bugs.py` prints its results only to the console, so a long run's can be cut off; the logs per bug stay. |
| F17 | A3 KF-17 | No rule for a user's check made another way than the SPEC says, and accepted: `handover` knows only made, or not made yet. |
| F18 | A3 KF-18 | `phase-close` doesn't update the handover's "How to verify", which can still name the phase branch or the emptied "Next steps". |
| F19 | A3 KF-19 | `release` step 3 puts the version in the artifact's name, even when a requirement fixes that name. |
| F20 | A3 KF-20 | A release's last phase reads only its own documents, but its acceptance record needs every requirement of the release and the earlier phases' tests. `phase-docs` doesn't say to put that list in the SPEC. Both SPECs written for a last phase so far, Shelf Life's P2 and this P6, added it by hand. |
| F21 | A3 KF-21 | "Measure first" names one time to measure, the phase's first tasks. What takes minutes can be measured while the SPEC is written. |
| F22 | on-5 KF-22 | With the `skills` gate on, `phase-close` keeps its proposals only in the conversation, so a later session asked to make them has to rebuild them. |
| F23 | on-5 KF-23 | A SPEC's measured result doesn't say how it was observed. Shelf Life's P2 held a wrong one that way, found in its T3. |
| F24 | on-5 KF-24 | The acceptance record's template has no result for a check still to come, such as the user's or one after the merge, and no place for a discarded requirement's ID. |
| F25 | on-6 KF-25 | `release` doesn't say where the results of the checks after the merge go: the acceptance record isn't named in step 8. |
| F26 | on-6 KF-26 | `phase-close` doesn't say what happens to a decision still `To review` once the pull request is merged. |
| F27 | on-6 KF-27 | `release` step 6 doesn't check which commit the tag is on, or that the published notes are the agreed ones. `gh release view` gives `targetCommitish: main` whatever the tag's commit. |
| F28 | on-6 KF-28 | `phase-close` step 8 has no case for the plan's last phase, when no phase can start next. |
| F29 | off-1 | With the `deviation` gate off, `phase-docs` doesn't say that the question it records in §9.1 starts with `Assumed:`. off-1 wrote "Assumed (", and `--list-assumed` missed it. Like F8, something assumed isn't found. |
| F30 | off-1 | With the gates off, `phase-close` goes on with "the first phase that can start", and `phase-docs` straight to `phase-start`: nothing writes the documents of every phase that can start, for parallel sessions. Like F15, the worktrees the skills suggest are outside the project's folder. |
| F31 | off-1 | On Windows, `deliberate_bugs.py` reads the test command's output as UTF-8, but Python's redirected output isn't: `Pâté` in a failure's first line shows as `P�t�`. |
| F32 | off-1 | `handover` updates HANDOVER.md only at a session's end, so a session cut short leaves it out of date. |
| F33 | off-1 | `phase-close` uses the merge's date, in UTC, beside today's local one: around midnight they differ. |
| F34 | off-2 | Parallel phases push their status to `main`, and one push is refused when both change plan §5.1. `phase-start` and `phase-close` say nothing about it. off-2 fetched, rebased and kept both statuses, as it should. |
| F35 | off-3 | `phase-start`, `phase-docs` and `phase-close` say `git switch main`, which fails when another worktree has `main` checked out, even if this working copy is free. A worktree detached at `origin/main`, with `git push origin HEAD:main`, works. |
| F36 | off-2, off-3 | No skill says who updates CLAUDE.md's Code structure for a phase built in parallel. Both SPECs gave it to the close, both prompts said "never CLAUDE.md", and `phase-close` doesn't name it: the lines stayed out of date. |
| F37 | off-4 | `release` says "only with the user's go-ahead", and doesn't say that steps 1 to 4, the build, the checks and the notes, may run before it. |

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

### 2026-12-13 (the gates-off run)

- **off-1, from the brief,** in `../shelf-life-off`, with every gate off and the folder's remote an empty private repository that Claude made.
  - **Before the usage limit** (2026-12-12, 11:20 to the limit): `project-init` asked nothing and pushed the first commit to the existing repository; specification v0.2 and plan v0.2 "agreed with assumptions", the gate-off marks in both; P1's SPEC committed once, as `Ready v0.1`, its answers `Assumed:`; P1 started, with a draft pull request. No stop. The `Kit feedback` line says `off`, and there is no feedback file. `--list-assumed` gave 37 items, but not the plan's decisions (F8).
  - **The limit** stopped it in the middle of P1's tasks. Resumed with `-c` on 2026-12-13.
  - **After it:** P1's tasks, 78 tests, 93 deliberate bugs, all caught; a deviation settled without a stop, in the plan first (v0.3), then SPEC v0.2, marked `To review`; `handover` merged #1 once CI passed; `phase-close`, then straight on to P2's and P3's documents, each committed once, as `Ready v0.1`. It stopped only where its prompt said. `check_docs.py` clean, 42 items assumed. Findings F29 to F33.
- **off-2 and off-3, P2 and P3 at the same time,** 00:59 to 01:17: P2 in the project's folder, P3 in a worktree made with `git worktree add --detach ../shelf-life-off-p3 origin/main`. Both sessions started in the same second.
  - **Both `In progress` on `main` at once** (`ce548c0`, `0507a23`). P2's push was refused, since P3's had landed first: it rebased, and kept both statuses in plan §5.1.
  - **Ownership held:** pull requests #2 and #3 each changed only their command, its tests, their own section of the README and their own handover.
  - **P2 merged first** (#2, `ce15afb`). P3 merged `main` into its branch twice, ran the checks again, waited for CI each time, and merged (#3, `17ca5e0`). No conflict.
  - **After both closes,** plan §5.1 has P1 to P3 `Done`, and §5.4 `W-1` `Done (P2)` and `W-2` `Done (P3)`: no status was lost. 29 and 33 deliberate bugs, all caught.
  - P3 changed its SPEC without a stop, through `main` (v0.2, `To review`).
  - Claude ran the merged program and its tests afterwards: they pass. `check_docs.py` clean. The worktree is removed. Findings F34 to F36.
- **off-4, P4, the release's last phase,** from "Start P4": `phase-start` handed over to `phase-docs`, which wrote a last phase's SPEC with both groups of criteria and the acceptance record's template named; 145 tests, 17 deliberate bugs, all caught; 40 requirements accepted; `handover` marked #4 ready and merged it once CI passed (`f752714`). **`release` then stopped** after the notes, with no tag and no release: publishing waits for the user whatever the gates. It met F20 again: the tests behind each requirement had to be looked up in other phases' documents. Finding F37.
- **off-5 and off-6 didn't start:** the 5-hour limit refused both sessions at their first message. Checked afterwards: no tag, no release, nothing changed. With the weekly limit at 96%, Daniel stopped the work here until it resets.
- Checks at the end of this session: `check_docs.py` and its `--templates` pass. The tests weren't run again: only this handover changed since T3 (`fd7e968`), where CI's six jobs passed. All 76 last passed on the PC at T2 in Git Bash, and at T1 in PowerShell; no script has changed since T1.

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

- T4, the gates-on run, in `../shelf-life-on`. Each session loads this branch's kit, and its prompt gives the answers and where to stop.
  - **on-1, `project-init`:** one round of four questions (the repository, the gates, kit feedback, and how a food leaves the list); the repository asked about once, and `davamix/shelf-life-on` created, private, with the first commit, `ab7d602`. It wrote "No release yet: 1.0.0 is being built", a README with no status, `.gitattributes` and the kit feedback file, and stopped at `spec` with 7 questions. `check_docs.py` clean there. It proposed a note on `core.autocrlf` for the user level, not written. Findings F1 to F4 (Known issues).
  - **on-2, `doc-review`, then `plan-draft`,** as two turns of one conversation, so the stop between them was real. The review (Q1 answered with 5 days instead of 7, `NF-9` discarded, the rest as drafted) gave specification v0.2, agreed, with the new number in every place it touches and `NF-9` in §9.2. It stopped at `plan`, with no plan written. Asked for, the plan v0.1 came with two phases, four questions and both links to it, and the session stopped at `plan` again. The status line didn't change. `check_docs.py` clean. Findings F5 to F7.
  - **on-3, `doc-review` on the plan, then `phase-docs` for P1,** in two turns. The plan is v0.2, agreed. The session stopped at `phase-spec` with no phase folder. Asked for, P1's SPEC v0.1 quotes its 39 requirements, says who makes each manual check and when, and has four questions, two of them for a measurement. Plan §5.1 says `Spec draft`, and the session stopped at `phase-spec` again. `check_docs.py` clean. Findings F8 to F12.
  - **on-4, "agreed, start P1",** up to P1's pull request. One commit on `main`, `e8e4d8a`, holds `Ready` and `In progress`; the SPEC kept v0.1, with no change-log row. `phase-start` opened the draft #1, as that SPEC asked. Nine tasks, 110 tests, and 110 deliberate bugs, all caught: the runner read `unittest`'s lines with no report. CI ran on each push.
    - **`handover` stopped for the user's check** before the pull request, and left it a draft. Claude made that check in Daniel's place, with the session's commands, reading captured output and not a terminal window; the session recorded it that way.
    - **The usage limit** ended the next turn in the middle of `handover`, with its edits not committed. Resumed with `-c` after the reset, it finished: the handover pushed, then #1 updated and marked ready; one CI run on its last commit, `94eaa37`, from the push; full links, checked; it stopped at `pr`.
    - Findings F13 to F16. It also proposed a note for the user level: the Edit and Write tools turn a typed `\u` escape into its character.
- **A3, Daniel's part of the gates-on run (User, before the pull request): passed,** in VS Code, in `F:\Development\shelf-life-on`, on 2026-12-12.
  1. The pull request's links opened the right documents, and he merged it, `05c72d9`.
  2. "PR is merged, close P1": the phase closed on `main` (`8beb173`), seven rows in "For later phases", no new wiring. It proposed three small changes and offered the kit feedback items as issues, and waited. No document of P2 was written.
  3. "Write P2's documents": SPEC v0.1 with two questions, then it stopped.
  4. "Agreed, start P2. Stop after phase-start. Don't file the feedback items.": one commit on `main`, `28d2911`, holds `Ready` and `In progress`. **The SPEC went to v0.2,** where SPEC §6.2 here expected it to keep its version: Q1's answer corrected plan decision D-14 (plan v0.3), which that SPEC quotes, so `WF-12` raises it. on-4 showed the other half, a SPEC agreed with nothing to change.
  - Claude checked the commits and files afterwards; `check_docs.py` clean; no issue was filed. Findings F17 to F21.
- **T5, on-5, Shelf Life's P2,** started with the prompt of its own handover.
  - **The `deviation` gate stopped it** in T3: output redirected through the README's PowerShell function was garbled, where that SPEC said it was UTF-8. It gave three measured options and changed nothing. Claude answered, as the user, with the one it recommended. By then T1, T2 and T4 were done, 21 deliberate bugs were caught and CI was green. Findings F22 and F23.
  - **After the answer:** SPEC v0.3 on `main` first, merged into the branch, then the README and the acceptance record, its 41 rows taken from that SPEC's own list. The build is the same twice, 19,254 bytes, SHA-256 `1d1ee6e2…fa7fc`. The session stopped at T5 for A4, the names in a Windows Terminal window, which is Daniel's. Finding F24.
  - **Daniel made A4** on 2026-12-12: "the output on both terminals were the expected text with the correct characters". `handover` then updated the draft #2 and marked it ready, with one CI run on its last commit, `5acbb32`, and stopped at `pr`. Claude read the README for that SPEC's A6 and merged, in Daniel's place.
  - **on-6, `release` 1.0.0, then `phase-close`,** in two turns. With no go-ahead given, it built the file on `main`, ran its checks, showed the notes and stopped, with no tag and no release. With the go-ahead: the tag `v1.0.0` on the merge commit `9be9b25`, the release with `shelf-life.pyz`, the downloaded file's SHA-256 the same as the notes', the install check, and the record on `main`, `6e19734`. Then `phase-close`: P2 `Done`, both groups of criteria ticked, `W-1` `Done (P2)`. Claude downloaded the file again: same hash, and it prints `shelf-life 1.0.0`. Findings F25 to F28.
  - **The status line now:** "**Status:** 1.0.0 (2026-12-12) is released. The next release, if one is being built, and each phase's status are in plan §5.1." (`DO-11`).
- **The gates-on run as a whole (A2): passes.** Each of the six gates stopped a session at least once: `spec` in on-1, `plan` in on-2, `phase-spec` in on-3 and A3, `deviation` in on-5, `pr` in on-4 and on-5, `skills` in A3. No session went on where one should stop, and no issue was filed. `release` was tried with an artifact for the first time (P6-D4).
- The 76 tests pass on Daniel's PC from Git Bash and from PowerShell, with Python 3.12.

### 2026-12-12 (review)

- Done: Daniel agreed the SPEC, with Q1 to Q6 answered as drafted. Specification v0.11 records Q3 in `DO-11`, and plan v0.10 records Q4 and Q5. SPEC.md v0.2 is `Ready`.

### 2026-12-12

- Done: SPEC.md v0.1 and this handover, written by `phase-docs`.
- Measured for it: `FB-29` reproduced with a probe on Python 3.12, for a failure, an error and subtests; this checkout's `check_docs.py` run, read only, on exam-practice-simulator: 7 errors, one of them its hand-written `Kit feedback` line, which P5's handover says it doesn't have.
- Found: P2 and P3 never ran in parallel, so `WF-8` is still untried, though plan §5.3 says otherwise (Q4).
