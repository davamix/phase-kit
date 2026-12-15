# P6 — Release 0.2.0: Handover

| | |
|---|---|
| **Status** | In progress: all tasks done; pull request [#6](https://github.com/davamix/phase-kit/pull/6) |
| **Spec** | [SPEC.md](SPEC.md), version v0.2 |
| **Branch** | `phase/p6-release` |
| **Last session** | 2026-12-15 |

This document tracks the phase as it's built. Update it at the end of every session, so the next one can continue from here.

## Prompt to start or continue

Paste this prompt into a new Claude Code session to start or continue the phase. When the phase is done, replace it with "Phase done: no prompt needed."

```text
Start or continue phase P6 (Release 0.2.0) of phase-kit.

1. Use the phase-kit:phase-start skill for P6. Read only docs/phases/P6-release/HANDOVER.md and SPEC.md; they contain everything needed.
2. Carry on from "Next steps" in the handover. Every task is done; what is left is pull request #6, the release and the close (SPEC.md §4.3.10).
3. Follow SPEC.md. The review gates are those in CLAUDE.md's Process section, unless this prompt changes them for this session. If something in SPEC.md is wrong or unclear: if the deviation gate is on, stop and ask me before changing course; if it is off, make the smallest change that keeps every requirement, and mark it To review. Record every decision or deviation in the handover.
4. Notes for this phase:
   - Check first whether I have merged pull request #6, or left comments on it.
   - The CHANGELOG entry is dated 2026-12-15. If #6 isn't merged yet and today is later, change the date on the branch before I merge (P6-D5).
   - The release is tagged from this PC, in the main checkout, with no build. Its notes are the CHANGELOG entry: show them to me first. Nothing is tagged or published without my go-ahead, and nothing is deleted on GitHub.
   - After the release, I make A9: the upgrade in VS Code, then I merge exam-practice-simulator's pull request #6 and try 0.2.0 there.
   - Then record A8 and A9 on main, with the release.
5. Before the session ends, use the phase-kit:handover skill. If the pr gate is on, wait for me to merge the pull request; if it is off, the skill merges it once CI passes. After the merge: the phase-kit:release skill, which waits for my go-ahead, then phase-kit:phase-close.
```

## Current state

Every task is done, and every done criterion before the merge passes. Pull request [#6](https://github.com/davamix/phase-kit/pull/6) waits for Daniel's review.

- **The kit is 0.2.0.** `FB-29` and `FB-30` are fixed, and so are ten more problems that the runs and the tries found (P6-D10, P6-D11), each tried again. Its last commit is `7747fa9`; later ones change documents only.
- **The checks,** after that commit: `check_docs.py` and its `--templates` give 0 errors, both validations pass, no skill has a positional parameter, and the 79 tests pass on Daniel's PC from Git Bash and from PowerShell.
- **The acceptance record,** [ACCEPTANCE.md](ACCEPTANCE.md): 56 requirements pass, and so do A1 to A7. A8 and A9 wait for the release.
- **On `main` already:** specification v0.13 (`W-2`), and the feedback register with `FB-31` to `FB-98`. `FB-40` to `FB-98`, apart from `FB-76` and `FB-83`, wait for a triage before the next release.
- **exam-practice-simulator's** pull request [#6 there](https://github.com/davamix/exam-practice-simulator/pull/6) is open, with CI green. Daniel merges it once 0.2.0 is installed (A9): until then his installed 0.1.0 would stop on contract 2.
- **The run folders are deleted.** The private repositories `shelf-life-on`, `shelf-life-off` and `phase-kit-try` stay until Daniel deletes them.

## Next steps

1. **Daniel reviews and merges #6,** since the `pr` gate is on. Comments are dealt with first. If the merge comes after 2026-12-15, the CHANGELOG's date changes on the branch before it (P6-D5).
2. **`release` 0.2.0** on this PC: every check on `main`, the notes shown to Daniel, then, with his go-ahead, the tag `v0.2.0` and the repository's first GitHub release (A8).
3. **A9, Daniel:** the upgrade in VS Code, in a folder not switched to `phase-kit-dev`; then he merges exam-practice-simulator's #6 and tries 0.2.0 there.
4. **The records** on `main` (SPEC §4.3.10): CLAUDE.md's status line, the specification's Releases row, the register's Status, and A8 and A9 in ACCEPTANCE.md.
5. **`phase-close`,** which marks `W-2` `Done (P6)`.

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
| T7 | Done | off-4 to off-6 (session log): P4 merged; Shelf Life [1.0.0](https://github.com/davamix/shelf-life-off/releases/tag/v1.0.0) published and P4 closed; the assumptions listed and reviewed (A5). |
| T8 | Done | The offer stopped and changed nothing; the move on `contract-2`, its 34 rows seen and agreed by Daniel, then [#6 there](https://github.com/davamix/exam-practice-simulator/pull/6), CI green (session log). |
| T9 | Done | Ten fixes, each tried again: 3 new tests with 7 deliberate bugs, two tries by hand and four sessions (session log). The register, and specification v0.13, are on `main`. |
| T10 | Done | [ACCEPTANCE.md](ACCEPTANCE.md): 56 requirements, A1 to A7 pass, A8 and A9 wait for the release. The CHANGELOG entry, dated 2026-12-15 (P6-D5). |
| T11 | In review | This handover; the draft [#6](https://github.com/davamix/phase-kit/pull/6) updated and marked ready |

## Decisions and deviations

Anything decided during implementation that SPEC.md doesn't say, or that changes it. A change to a requirement goes into SPEC.md, the plan or the specification first. Review: `—` when the decision settles a point SPEC.md left open; `To review` when it was taken with a review gate off, or the user should see it; `Agreed` once they have.

| ID | Date | Decision | Reason | Review |
|---|---|---|---|---|
| P6-D8 | 2026-12-15 | off-5 is a new session whose prompt quotes off-4's notes, the ones agreed, and gives the go-ahead for them only: if `main` has moved or the notes it writes again differ in more than wording, it stops before the tag. | off-4's notes were in its own scratch folder, which a new session can't read, and `claude -c` would have resumed the failed off-6. `release` step 4 keeps an agreement only while the notes are unchanged. | — |
| P6-D9 | 2026-12-15 | off-6's review changes `EX-4` (`export` refuses the pantry file's own path, for 1.1.0, which answers P3 Q1 the other way), leaves `ST-2` and its Q2 for later, and agrees the rest. | SPEC §4.3.6 asks for one change and one item left for later without naming them. `EX-4` is the item off-6 put first that a requirement holds, and changing it after 1.0.0 tries a change for a release not planned yet. | — |
| P6-D10 | 2026-12-15 | Of the runs' findings, 0.2.0 fixes F41, F31, F8 with F29 and F42, F20, F34 with F35, F3 with F19, F25 with F40, and F53. The rest go into the feedback register as `FB-31` and on, their decisions left for a triage before the next release. | Daniel's choice in T9 (Q6): all four groups Claude recommended, and the four small ones. | Agreed |
| P6-D11 | 2026-12-15 | 0.2.0 also fixes `FB-83`, which try-c found: after a project's move to a newer contract, the branch of a phase in progress merges `main` (CONTRACT.md §12, step 6). The specification goes to v0.13 for it, where SPEC §6.2's A7 says v0.12. And `release`'s new wording is tried with a real release, 1.0.1 of Plant Water, in `davamix/phase-kit-try`. | Daniel's choices: every skill stopped on such a branch, so it falls under Q6; and SPEC §8 asks for each fix to be tried again. | Agreed |

## Known issues

**Decided in T9 (P6-D10).** Each finding is in the [feedback register](../../FEEDBACK.md), whose From column names it:

| Fixed in 0.2.0 | Register | Where |
|---|---|---|
| F41 | `FB-31` | `check_docs.py`, `split_row` |
| F8, F29, F42 | `FB-32` | CONTRACT.md §5; `doc-review`, `phase-docs`, `phase-close` |
| F20 | `FB-33` | `phase-docs` step 5 |
| F34, F35 | `FB-34` | CONTRACT.md §6; `phase-start`, `phase-docs`, `phase-close` |
| F31 | `FB-35` | `deliberate_bugs.py`, `read_log` |
| F3 | `FB-36` | The CLAUDE.md template; `deliberate-bugs` step 2 |
| F19 | `FB-37` | `release` step 3 |
| F25, F40 | `FB-38` | `release` step 8 |
| F53 | `FB-39` | CONTRACT.md §12 |
| Found by try-c | `FB-83` | CONTRACT.md §12, step 6 |

The findings, as the runs gave them. `on-n KF-n` is an item of that run's own kit feedback file.

| Finding | From | What |
|---|---|---|
| F1 | on-1 KF-1 | `project-init` doesn't say what to do when its round of questions can't be asked, or which Source an answer left to Claude's recommendation gives. |
| F2 | on-1 KF-2, off-6 | No rule for the Source of a number Claude adds to a quality the brief asks for in words ("quick"). **Seen again in off-1:** `SN-1`'s 7 days came from Claude's answer to Q3, and the requirement said `Requested`; off-6 found it, and the review made it `Agreed`. |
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
| F25 | on-6 KF-25, off-5 | `release` doesn't say where the results of the checks after the merge go: the acceptance record isn't named in step 8. off-5 adds: nor whether the specification's "Last updated" changes with its Releases row. |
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
| F38 | off-5 | `release` keeps the user's agreement to the notes only across a change to the repository. When the session ends between the notes and the go-ahead, the notes go with its scratch folder, and the next session has to be given them (P6-D8). |
| F39 | off-5 | `release` step 7 has no case for a first release, with no earlier release to install it over: P4-D5 of that project chose the code on `main` before its last phase. |
| F40 | off-5 | Neither `release` nor `phase-close` says where the release's own session goes in the last phase's handover: off-5 put it in the close's entry. |
| F41 | off-6, Claude | **A fault in `check_docs.py`:** `split_row` reads a backslash inside a code span as an escape, so `` `\` `` keeps the code span open, and the rest of the row becomes one cell. P3-D5's row in shelf-life-off has it: its Review cell, `To review`, is never read, and `--list-assumed` misses it (`GT-4`). In GitHub's Markdown, a backslash in a code span is literal. |
| F42 | off-6 | Besides F8 and F29, `--list-assumed` doesn't find a SPEC's own decisions (§4.5), answers that start "Changed, with the deviation gate off", or a CLAUDE.md change made with the `skills` gate off, which `phase-close` reports only in the conversation. |
| F43 | off-6 | `release` doesn't show the items still to review before the go-ahead: P4 Q3 of that project left them for after the release, and nothing showed them then. |
| F44 | off-6 | After a release, with every phase `Done`, a review that changes a requirement has no rule: `doc-review` step 5 sends it to "a task for a phase", the specification template has no "In 1.1" part, and a closed phase's SPEC whose answer changes for a later release has to raise its version while its quotes stay. off-6 wrote "From 1.1" in the requirement and a new §2 part. |
| F45 | off-6 | A plan decision, a SPEC's own decision, and a phase question agreed as drafted (with no change-log row) have nowhere to record the user's agreement; off-6 used the plan's change log. The Review column's legend doesn't say whether a review turns `—` into `Agreed`. |
| F46 | off-6 | No mark for an item left for a release's planning, as `ST-2` was: it stays `Assumed`, with a note in the change log. |
| F47 | off-6 | `doc-review` has no step for the "For later phases" rows that a review makes out of date, though `phase-docs` reads them later: P3's and P4's of that project still say the assumptions wait for review. |
| F48 | off-6 | `--list-assumed` cuts each item at 200 characters, so the user can't review from its output alone. |
| F49 | exam-1 | The stop for an older contract blocks every change, even one the contract's difference doesn't touch, such as an idea in the specification's §10. A session that can't push can't make the move, so it can't use `doc-review` at all. |
| F50 | exam-1, exam-2 | §12's row for contract 2 names only "For later phases", but contract 2's `check_docs.py` also refuses a `Kit feedback` line written by hand. As P6-D6 chose, the move gave it its value, with no step in §12: only this project wrote such a line. |
| F51 | exam-2 | No value for "keep the file, but file no issue": with `on`, `phase-close` offers to file every item, though this project's line says none is filed. |
| F52 | exam-2 | §12 doesn't say what goes into the rows when every phase is `Done` (only `Any` is left), or whether what CLAUDE.md already says gets a row; and it names fewer sources than `phase-close`, which reads the session log too. |
| F53 | exam-2 | §12 step 1's "like a small fix (§6)" leaves open whether the move needs an issue and a `fix/<name>` branch. The user's look at the rows is inside step 2's first bullet, where step 4 goes straight from the check to the commit: a stop before the commit would be clearer. |
| F54 | exam-2 | 0.2.0's kit feedback file gives each item its own Kit field, where this project's file has one header line for 0.1.0. §12 doesn't say whether an existing file changes. |
| F55 | exam-3 | CONTRACT.md §6 says a pull request links the plan and the specification on `main`. A pull request that changes them on its branch, as the move does, needs links to the branch. |
| F56 | exam-3 | §12 doesn't say whether CLAUDE.md's Checks run before the move's pull request (the session couldn't run `npm`; Claude ran the content check), or that the move is merged only once the newer kit is installed where the project is worked on. |

## Pending wiring

Connections to other phases left for later. ID `—` until `phase-close` registers the item in plan §5.4. For: the phase that completes it, or `—` if not chosen yet. P6 completes `W-2`, and leaves none.

| ID | What | For |
|---|---|---|

## For later phases

What this phase leaves for a later one: a decision, a limit, something left out of scope, a pitfall. `handover` adds items as they come up, `phase-close` completes the section, and `phase-docs` reads it when it writes a later phase's documents. For: a phase ID, several (`P4, P5`), or `Any`. What: the knowledge itself, in a sentence or two. Where: the exact place that says more, a file and section, or an ID.

| For | What | Where |
|---|---|---|
| Any | 57 findings of P6's runs and tries wait for a triage: `FB-40` to `FB-98`, apart from `FB-76`, and `FB-83`, which is fixed. The next release starts with it. | [FEEDBACK.md](../../FEEDBACK.md) §2 |
| Any | The kit is still untried on a second release of a project (`RL-3`), and P6's runs showed the gaps there: changing a requirement for a release not planned yet, and an item left for its planning. | `FB-70`, `FB-72` |
| Any | It is untried, too, on a project with no GitHub remote: most skills need pull requests and `gh`. | `FB-82` |
| Any | A `claude -p` session started in the background ends with the session that started it, and leaves no report. Its commits stay, and `claude -c -p` in its folder carries on from there. | Session log, try-a |
| Any | Trying each fix again found a fault in three of the ten: wording that seemed complete left out a case. A changed skill needs a session that reads it fresh. | Session log, "The fixes": `122d13e`, `6633e7d`, `7747fa9` |
| Any | `davamix/phase-kit-try` holds Plant Water at 1.0.1. Its P4, set up by hand, is released and still `In progress`: a try of `phase-close` on a release's last phase can start there. | Session log, try-d |

## How to verify

- The checks in CLAUDE.md, on this branch or on `main` after the merge.
- The requirements: [ACCEPTANCE.md](ACCEPTANCE.md) §4.
- The release, once it is out: `gh release view v0.2.0`, then A9.

## Session log

Newest first.

### 2026-12-15 (release 0.2.0)

- **Daniel merged #6** at `955df78`, on the day the CHANGELOG entry gives.
- **Before publishing,** on `main` at that commit: both `check_docs.py` runs with 0 errors, both validations, no positional parameter, the 79 tests from Git Bash and from PowerShell, and CI (run 49522294804): all pass.
- **With Daniel's go-ahead on the notes,** the tag `v0.2.0` on `955df78`, and [the release](https://github.com/davamix/phase-kit/releases/tag/v0.2.0), with no file: the repository's first GitHub release.
- **A8 and A9 pass** (ACCEPTANCE.md §5). Daniel upgraded the kit in VS Code and saw its nine skills, then merged exam-practice-simulator's #6 and tried `phase-start` there.
- **Recorded** in CLAUDE.md's status line, the specification's Releases row, the register's Status, and ACCEPTANCE.md.

### 2026-12-15 (the handover)

- T10 and T11: the acceptance record, the CHANGELOG entry, and this handover. The specification on `main` is merged into this branch.
- The two run folders are deleted, clean and fully pushed, with no memory notes to remove. So are this session's scratch projects and its worktree on `main`.
- Daniel's check before the pull request, A3, passed on 2026-12-12. The next ones are his: the review of #6, and A9.

### 2026-12-15 (the fixes)

- **Daniel decided the findings** (P6-D10). The fixes are in `87981a9` and `6633e7d`.
- **F41, `split_row`:** two new tests, `test_list_assumed_reads_a_row_with_a_backslash_in_code` and `test_a_review_value_after_a_backslash_in_code`, each with three cases. 4 deliberate bugs, all caught:

  | Bug | What it breaks | Caught by |
  |---|---|---|
  | B1-old-code | a backslash escapes inside a code span, as before the fix | both, on `` `\` `` |
  | B2-pipe-in-code-splits | a pipe inside a code span ends the cell | both, on the pipes in code |
  | B3-no-escape-outside-code | `\|` outside a code span ends the cell | both, on `a \| b` |
  | B4-backslash-dropped | the cell loses its backslash | the first, on `a \| b` |

- **F31, `read_log`:** one new test, `test_a_unittest_failure_in_the_systems_own_encoding`, with two cases: the system's encoding, and UTF-8. 3 deliberate bugs, all caught:

  | Bug | What it breaks | Caught by |
  |---|---|---|
  | B1-old-code | the log is read as UTF-8 only, as before the fix | the first case: `P\ufffdt\ufffd` |
  | B2-no-fallback | the same, inside `read_log` | the first case |
  | B3-always-the-fallback | UTF-8 is read in the system's encoding | the second case: `PÃ¢tÃ©` |

  The first case can fail only where the system's encoding isn't UTF-8, so on Windows.
- All 79 tests pass on Daniel's PC, from Git Bash and from PowerShell, with both script fixes: the 76 before, and 3 new. (The message of `87981a9` says five new tests, by mistake.)
- **F34 and F35 tried by Claude** on a scratch repository with a local remote. Two clones each marked a phase `In progress`: the second push was refused, and the rebase stopped on a conflict, since the rows are neighbours. CONTRACT.md §6 now says to keep both. With `main` in another worktree, `git switch main` failed, and the detached worktree with `git push origin HEAD:main` worked.
- **On `main`,** from a worktree: the register's `FB-31` to `FB-81`, and specification v0.12.
- **Tries in new sessions,** each in the scratchpad, loading this branch's kit, one at a time. The first three had every gate off and no remote.
  - **try-a** (F8, F20), 02:42 to 02:45 and 10:35 to 10:46: an invented app, Tip Split, from its brief to both phases' documents. It was cut off after specification v0.2, when the session that started it ended, and resumed with `-c`. Its 9 plan decisions and 10 SPEC decisions all start with `Assumed:`, and `--list-assumed` finds them. P2's SPEC, the release's last, lists the release's 22 requirements, each with a test or a check; Claude compared the list with the specification. It showed that `doc-review`'s new sentence left out the decisions of the plan's first draft: fixed in `122d13e`.
  - **try-c** (F53), 10:47 to 10:49: Plant Water on contract 1, with the go-ahead to move and to commit. It stopped before the commit, showed the rows and committed nothing. It found `FB-83`.
  - **try-b** (F29, F42), 10:49 to 10:55, in try-a's project: an `argparse` message that contradicts IN-4, then a lesson for CLAUDE.md. The deviation's answer and decision start with `Assumed:` in the SPEC, and both it and the CLAUDE.md change are `To review` in the handover. `--list-assumed` finds them.
  - **try-d** (F19, F25, F40), 11:06 to 11:10, with Daniel's go-ahead: `release` 1.0.1 of Plant Water in `davamix/phase-kit-try`, set up by Claude with a file whose name a requirement fixes. The file kept its name, and its hash is the notes'. The results after publishing went into the acceptance record and the handover. The session also updated the record's Status and rows, which `release` didn't say: added in `7747fa9`.
- **`FB-83` tried by Claude** on try-c's project: 4 errors on P2's branch before it merged the main branch, none after. The handover conflicted, since the branch had changed its "Pending wiring": CONTRACT.md §12 says to keep both (`f9bacac`).
- Only `davamix/phase-kit-try` changed on GitHub in the tries, and no issue was filed. Nothing was deleted there.

### 2026-12-15 (exam-practice-simulator's move)

- **T8, in `F:\Development\exam-practice-simulator`,** three turns with this branch's kit (`--plugin-dir`, which P1 showed loads the checkout's kit and not the installed 0.1.0). `main` was clean at `b49cb19`, with no open pull request.
  - **exam-1, the offer,** 01:51 to 01:52: asked to add an idea to the specification's §10 with `doc-review`, with no go-ahead to move. It stopped at the skill's first check, named contract 1 and CONTRACT.md §12, ran `check_docs.py` read only (7 errors), offered the move, and changed nothing: `main` still at `b49cb19`, no branch. Findings F49, F50.
  - **exam-2, the move,** 01:53 to 01:58, a new session with the go-ahead: `contract-2` from an up-to-date `main`, made with `--no-track`; "For later phases" in the four handovers, 6, 8, 10 and 10 rows, all `Any`; contract 2 in CLAUDE.md and in the plan's Kit row and §6; the `Kit feedback` line starting `on.`, with its own words kept (P6-D6). `check_docs.py`: 0 errors. It stopped before the commit. Claude checked the diff, LF endings, every row's references (each decision, section, heading and file exists), and three of the rows' figures against their sources, and showed Daniel all 34 rows. Findings F51 to F54.
  - **Daniel agreed the rows** as written.
  - **exam-3, the pull request,** 02:09 to 02:12, with `-c`: commit `6f3154b`, six files, documents only; [#6 there](https://github.com/davamix/exam-practice-simulator/pull/6), with full links, saying that Daniel merges it after 0.2.0 is installed; one CI run, 49435791648, passed, waited for with `wait_ci.py`. Findings F55, F56.
  - **Afterwards,** Claude ran that project's content check on the branch, which the session couldn't run: "No real question content: 76 files checked against 2169 texts of 1 question file(s)." The working copy is back on `main`. **A6 passes.**

### 2026-12-15 (the end of the gates-off run)

- Daniel confirmed that the weekly usage limit had reset. Each session ran with this branch's kit at `0a89ccd`, unchanged since `fd7e968`, one at a time, in `../shelf-life-off`.
- **off-5, `release` 1.0.0 then `phase-close` for P4,** a new session (P6-D8), 01:32 to 01:38. `main` was still at `f752714`, and the notes it wrote again had the same text as off-4's, so it published without stopping: the annotated tag `v1.0.0` on `f752714`, the release with no file, neither a draft nor a pre-release. Claude compared the published notes with those agreed: identical. Install check (A8 there), 38 results, all passing; the record on `main`, `49692ef`, with the status line "1.0.0 (2026-12-15) is released. The next release, if one is being built, and each phase's status are in plan §5.1." (`DO-11`). Then `phase-close`: P4 `Done`, both groups ticked, five new "For later phases" rows (eight in all), no wiring left (`11ec4b7`); the skills review with the gate off, nothing to change (`eca1e8b`); kit feedback off, so skipped; it stopped, with no phase left to start. Findings F38 to F40.
- **off-6, the assumptions,** in two turns of one conversation, 01:39 to 01:50.
  - **"What did you assume?"** `doc-review`'s "Reviewing the assumptions": `--list-assumed` gave 46 items, and the session added what the list can't find, by reading every document: P3-D5 (F41, which it traced to `split_row`), the plan's D-1 to D-13 (F8), 27 phase decisions with no mark, and the CLAUDE.md rule P1's close added. It put first what a user would notice, and changed nothing.
  - **The review** (P6-D9): specification v0.3 (`a62c2ad`): `EX-4` changed for 1.1, with a new "In 1.1" part in §2, §6 and Q6 to match, and a new question, Q8, `Assumed` with the gate off; `SN-1` from `Requested` to `Agreed` (F2). Plan v0.4, `agreed` (`3749243`): PQ-1, PQ-2, and the decisions in its change log. P3 SPEC v0.3, and the other phases' questions and decisions `Agreed` (`34dcb44`). `ST-2` and Q2 stay `Assumed`.
  - Afterwards: `check_docs.py` clean there, and `--list-assumed` gives 3 items, `ST-2`, Q2 and Q8. Findings F41 to F48.
- **A4 and A5 pass.** No session stopped where no gate says, and the one stop that holds whatever the gates, the release, held in off-4. Only `davamix/shelf-life-off` changed on GitHub, and no issue was filed.
- Claude found F41 on its own too, while comparing `--list-assumed` with the documents, before off-6 reported it.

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
