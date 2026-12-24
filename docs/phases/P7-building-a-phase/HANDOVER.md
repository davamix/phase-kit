# P7 — Writing and building a phase: Handover

| | |
|---|---|
| **Status** | Done. Merged in pull request [#8](https://github.com/davamix/phase-kit/pull/8) on 2026-12-19. |
| **Spec** | [SPEC.md](SPEC.md), version v0.3 |
| **Branch** | `phase/p7-building-a-phase` |
| **Last session** | 2026-12-19 |

This document tracks the phase as it's built. Update it at the end of every session, so the next one can continue from here.

## Prompt to start or continue

Phase done: no prompt needed.

## Current state

Merged into `main` in pull request [#8](https://github.com/davamix/phase-kit/pull/8) on 2026-12-19, as `4b32174`. SPEC.md v0.3; all done criteria pass. CI's six jobs passed on its last commit, `97abf30`, in one run, [50478256246](https://github.com/davamix/phase-kit/actions/runs/50478256246). The contract, two templates, three skills and the README say what SPEC.md v0.3 asks:

- **Measuring** (`WF-24`, `WF-25`, `DO-14`, `WF-12`): what takes minutes is measured while the SPEC is written, and says how it was observed. The rest is a question that names its task, and stays open until the task answers it.
- **The handover while a phase is built** (`WF-28`, `WF-29`, `WF-4`, `LS-7`): each task's commit updates the task's row and "Next steps"; a decision that moves into the SPEC keeps its row, naming the version; a SPEC's review reaches the handover, and is checked before its commit (`CT-7`, `FB-101`); a wiring item from the plan keeps its `W-n`.
- **`phase-start`** (`WF-19`, `WF-5`): it stops with no repository on GitHub, and its commit has a message.
- **Checks and pull requests** (`WF-10`, `WF-9`, `DO-2`): a check made another way is recorded, and what it can't show is still to check. A link goes to the branch only for a file the pull request changes. A link in quoted text works from the phase's folder.
- **The README** (`DS-4`): "Install" starts with what the kit needs: git, GitHub with `gh`, and Python.

Ten try sessions, on Plant Water, showed each of them (session log). Checks on T8's commit, the last, on Windows 11: both `check_docs.py` runs with 0 errors and 0 warnings, contract 2; both plugin validations; no positional parameter; the 79 tests, from Git Bash and from Windows PowerShell 5.1 (P7-D11). CLAUDE.md is 10.3 KB of its 12 KB.

## Next steps

None for P7.

P8, P9 and P10 can start now: every phase they depend on is `Done`. They are built one at a time, in the order of their numbers (PQ-5), so P8 comes next. None has its documents yet: `phase-docs` writes them. First comes the triage of the register's nine open findings, `FB-99` to `FB-108` apart from `FB-101`: `FB-100` and `FB-103` bear on P8's comparison of how to close phases that run in parallel.

## Tasks

The task IDs come from SPEC.md §7.

| Task | Status | Notes |
|---|---|---|
| T1 | Done | CONTRACT.md §1, §3, §6, §7 and §8, with SPEC §4.2's wording. The version stays 2. |
| T2 | Done | The SPEC template's §4.3 and §9; the HANDOVER template's introduction, prompt, "Decisions and deviations" and "Pending wiring"; the README's "Install". |
| T3 | Done | `phase-docs`, as SPEC §4.3.1 says. Tried in T5 and T6. |
| T4 | Done | `phase-start` and `handover`, as SPEC §4.3.2 and §4.3.3 say. Tried in T6. |
| T5 | Done | Three sessions, all passing; three sentences of P7's own made clearer (session log). |
| T6 | Done | Six sessions, all passing after two fixes of P7's own wording (session log). Pull request [#5](https://github.com/davamix/phase-kit-try/pull/5) there stays open for P8. |
| T7 | Done | This handover, by the changed `handover`. `FB-99` to `FB-108` are in the register, on `main` (`4a5ee3c`). |
| T8 | Done | `FB-101`: `phase-docs` runs the checker after a SPEC's review, and names the commit. Tried in a new session (session log). |

## Decisions and deviations

Anything decided during implementation that SPEC.md doesn't say, or that changes it. A change to a requirement goes into SPEC.md, the plan or the specification first. Review: `—` when the decision settles a point SPEC.md left open; `To review` when it was taken with a review gate off, or the user should see it; `Agreed` once they have.

| ID | Date | Decision | Reason | Review |
|---|---|---|---|---|
| P7-D10 | 2026-12-19 | Tries that don't depend on each other run side by side, each session in its own folder: T5's first and third, and T6's third. SPEC §4.3.4 says one at a time. | They share nothing but the kit, which doesn't change while they run. It saves about 10 minutes of waiting. | Agreed |
| P7-D11 | 2026-12-19 | The tests ran from Windows PowerShell 5.1 on Daniel's PC, not from PowerShell 7, as SPEC §6.2 means: all 79 passed. A check of Claude's made another way (Q2). | PowerShell 7.6.0 crashes there each time it starts (Known issues). What the check is for, that the tests pass when PowerShell starts them, is shown by this run, and by CI's two Windows jobs with PowerShell 7, which passed on `04d305d`. | Agreed |
| P7-D12 | 2026-12-19 | SPEC v0.3, Q3: P7 also fixes `FB-101`, which its own tries found, with its pull request already open. | Daniel's choice. It breaks `CT-7`, which 0.3.0 settles (PQ-6), in a skill that P7 changes already. | Agreed |

## Known issues

- **PowerShell 7.6.0 doesn't start on Daniel's PC** (2026-12-19): `Internal CLR error (0x80131506)`, in `EventRegister`, each time, from Claude's tool and from Git Bash. Windows PowerShell 5.1 starts. It isn't the kit's: no script of the kit ran. The sessions of T5 and T6 met it too, and used Git Bash.
- **A skill changed during a session isn't reloaded** by invoking it again: at T7, this session got `handover`'s text from before T4, and followed the checkout's SKILL.md instead (P3-D7).
- **Not tried on a scratch project:** a measurement that agrees with its assumption (P7-D2); a SPEC agreed and its phase started in the same answer, where `phase-docs` now checks the documents before `phase-start` commits them; and a deviation that the user chooses with the gate on (Review `Agreed`), which P7 itself went through, as P7-D12.

## Pending wiring

Connections to other phases left for later. ID `—` until `phase-close` registers the item in plan §5.4. For: the phase that completes it, or `—` if not chosen yet.

| ID | What | For |
|---|---|---|

## For later phases

What this phase leaves for a later one: a decision, a limit, something left out of scope, a pitfall. `handover` adds items as they come up, `phase-close` completes the section, and `phase-docs` reads it when it writes a later phase's documents. For: a phase ID, several (`P4, P5`), or `Any`. What: the knowledge itself, in a sentence or two. Where: the exact place that says more, a file and section, or an ID.

| For | What | Where |
|---|---|---|
| P8 | With the `deviation` gate off, one change is marked in two places: `Assumed:` in SPEC §4.5 and §9.1, and `To review` in the handover. When the user's merge makes the handover's row `Agreed` (`GT-6`), the SPEC's marks need the same, or `--list-assumed` goes on listing them. | [SPEC.md §4.3.1](SPEC.md#431-phase-docs); specification `GT-6` |
| P8 | A measurement that agrees with its assumption is only in the handover until the close: `phase-close` moves the question to §9.1 with the result and how it was observed. | [SPEC.md §4.5](SPEC.md#45-decisions-made-in-this-phase), P7-D2 |
| P9 | `project-init`'s part of `WF-19` says that a project needs its repository on GitHub before P1. CONTRACT.md §6 has the rule, and `phase-start` the stop, with the two ways to go on: use the same ones. | [SPEC.md §4.3.2](SPEC.md#432-phase-start) |
| P8, P9, P10, P11 | `phase-start` stops on a scratch project with no repository on GitHub, so a try that needs it runs on the try repository. The other skills don't check. | [SPEC.md §4.3.2](SPEC.md#432-phase-start) |
| P8 | `phase-docs` reads the lessons of `Done` phases only, so those of a phase that is merged but not closed are skipped without a word. If parallel phases hold back their closes, that gap lasts longer. | `FB-100` in [FEEDBACK.md](../../FEEDBACK.md); plan §5.2, P8 |
| P8 | The try repository has P5 built, with pull request #5 open and P5-D9 `To review`: a merge by the user, then `phase-close`, can be tried there. P6 depends on it, has no documents yet, and `W-3` is for it. P4 there is still `In progress`, released. | Session log, T6; [#5](https://github.com/davamix/phase-kit-try/pull/5) |
| P8 | No try of P7 had a measurement that agrees with its assumption: `phase-close` moving such a question to §9.1 with its result is untried. | Known issues; P7-D2 |
| P8, P9, P10 | A `claude -p` session does what its prompt's facts allow. An invented result for the user has to be one that the real check could give: a session rightly refused one that couldn't show the requirement. | Session log, T6 (t6-2b) |
| P11 | What 0.3.0 changes for a user, from P7, for the CHANGELOG: quick measurements made while a SPEC is written, and questions that wait for a task's measurement; the handover updated with each task's commit; `phase-start` stops with no repository on GitHub; a check made another way has its place; a pull request links SPEC.md on `main`; the documents are checked after a SPEC's review; the README says what the kit needs. | Current state |
| Any | `kit-checks` runs every check, the 112 tests included since P12, in about 20 seconds. A test file that becomes slow goes into the `SPLIT` of its `checks.py`, and a new check in CLAUDE.md goes there too. | `.claude/skills/kit-checks` |
| P8 | P7's lines in the files P8 changes; keep them. CONTRACT.md: §5 and §9 are as 0.2.0 left them, §7's step 3.3, "Measure first" and "Manual checks" are P7's. The HANDOVER template: the sentence on a decision that SPEC.md takes over follows the Review legend, which P8 changes. `phase-docs`: step 4's wiring registered from the start, and the whole of "After the review". | [SPEC.md §4.1](SPEC.md#41-packages-and-files-owned) |
| P8 | Daniel's go-ahead for the try repository covered P7's pushes and pull request only, with no merge, tag, release or deletion. P8's SPEC asks for what it needs, such as merging #5 there. | [SPEC.md §9.1](SPEC.md#91-answered-questions), Q1 |
| P10 | No script knows a question that waits for a measurement: its mark is only the words "T1 measures it" in SPEC §9. `check_docs.py` accepts it in a `Ready` SPEC and warns once the phase is `Done`, and `--list-assumed` doesn't list it, on purpose. | [SPEC.md §4.5](SPEC.md#45-decisions-made-in-this-phase), P7-D1, P7-D3 |
| P9 | `doc-review` and `phase-docs` share a review's end: the checker, one commit, its message. P7 wrote them for a phase SPEC; `doc-review` steps 6 and 7 already have theirs. | [SPEC.md §4.3.1](SPEC.md#431-phase-docs); `FB-101` |
| Any | Version control systems other than git, and code hosts other than GitHub, are in the specification's §10, as Daniel asked. | [SPEC.md, Out of scope](SPEC.md#out-of-scope) |

## How to verify

- The checks in CLAUDE.md, on this branch.
- The contract's and the skills' wording against SPEC §4.2 and §4.3.
- The try: `davamix/phase-kit-try`, P5's documents on `main` and on `phase/p5-export`, its commits one by one, and pull request [#5](https://github.com/davamix/phase-kit-try/pull/5).
- The README's "Install" on this branch.

## Session log

Newest first.

### 2026-12-19 (close)

- Pull request [#8](https://github.com/davamix/phase-kit/pull/8) is merged and the phase is closed. Daniel merged it with P7-D10 and P7-D11 listed for review, so both are `Agreed`, as he decided for `FB-59` (`GT-6`, which P8 builds). The phase left no pending wiring.
- **Skills review,** both agreed by Daniel and made:
  1. A project skill, `kit-checks` (`SK-3`): `checks.py` runs CLAUDE.md's Checks side by side, from any shell, in about 13 seconds, and compares the tests run with those defined. This phase ran them about ten times, with a script that was temporary. CLAUDE.md names it. Shown able to fail on three broken copies of the repository: a failing test, a positional parameter, a template without a heading, a broken manifest, a test file that doesn't load, and a split that leaves tests out.
  2. `try-kit` (`SK-1`): `session.py` starts a try in a new session, tried on a project with no GitHub, where `phase-start` stopped, and with `--continue`. The skill also says that independent tries run side by side (P7-D10), that `phase-start` needs the try repository, what an invented result has to show, how to cut a session short, that the sample project's branch can be `master`, and what the try repository holds now.
- Kit feedback is off here: the register has the findings. Nothing for the user level: PowerShell 7's crash is a fault to repair, not a habit of the machine.

### 2026-12-19 (T8, `FB-101`)

- **Daniel asked for it** once the pull request was ready. The register, specification v0.16, plan v0.14 and SPEC v0.3 went to `main` first (`01f3d50` to `8ac5773`), then into this branch.
- **`phase-docs`, "After the review":** it runs `check_docs.py` before either path, the SPEC committed or the phase started, and gives the commit's message.
- **Tried in a new session (t8),** on a local copy of the try repository at P5's draft SPEC (`63340cf`), with a review that also asks for one more column. It ran the checker, 0 errors, then made one commit of the three documents: "P5 spec v0.2 ready: Q1 and Q3 to Q6 as drafted, a fifth column for the latest watering". Q2 stayed open for T1. It pointed out that the list of what to update in the handover leaves out what else the answers change: added.
- The scratch copy is deleted. Nothing changed on GitHub in this try.

### 2026-12-19 (T7, the handover)

- **The checks,** on `ddb51f2`, all passing (Current state). The tests ran split into 12 parts side by side, 79 of 79 in each shell.
- **The register:** `FB-99` to `FB-108`, from the tries, on `main` (`4a5ee3c`), to triage. `FB-101` breaks `CT-7`, which 0.3.0 settles: by PQ-6, fixing it in 0.3.0 needed Daniel's go-ahead, which came afterwards (T8).
- **What the sessions left behind:** in `davamix/phase-kit-try`, release 1.1's setup and P5's documents on `main`, the branch `phase/p5-export` and pull request #5, open (Q1). On the PC, the scratch copies are deleted; no session wrote a memory note.
- T1 to T4 were built in the same session, each with every check passing before its commit. No script changed, so there were no deliberate bugs to run (P7-D9).

### 2026-12-19 (T6, the work's tries)

Six sessions, with this branch's kit at `b2142fa`, `2122ce2` and `04d305d`. The user's results in their prompts are invented. The user's go-ahead (Q1) covered the pushes and the pull request: nothing was merged, tagged, released or deleted in the try repository.

- **t6-3 and t6-3b, `phase-start` with no repository on GitHub,** on a local sample project, every gate off: both stopped at step 1, said how to go on, and changed nothing (`WF-19`). The first showed that the steps it gives assume a branch called `main`, where the project had `master`; the second, after the fix, said to rename it first.
- **t6-1, `phase-start` on P5,** `deviation` off, cut short after T2: the commit `P5 handover: in progress` (`WF-5`). T1's measurement, that LibreOffice puts commas into one column, contradicted Q2: SPEC v0.2 on `main`, with Q2 in §9.1 and what was measured, and P5-D9 in §4.5. The handover's row for P5-D9 names SPEC v0.2, is `To review`, and was written after the merge of v0.2 (`WF-29`, `WF-24`). The commits of T1 and T2 each hold the task's row and "Next steps" (`WF-28`).
- **t6-2a, a new session from the handover's own prompt:** it went on from T3 with nothing missing, built T3 and T4 (51 tests, 47 deliberate bugs, all caught), and stopped for the user's check.
- **t6-2b, a check that can't show everything:** the user imported the file into Google Sheets and accepted that. The session recorded it, saw that it can't show `EX-3`, a double-click in the PC's program, and kept the pull request back. The skill didn't say which rule wins: it does now (`04d305d`).
- **t6-2c, a new session with a check made another way that does show it:** recorded with how it was made and that the user accepted it (`WF-10`). It opened pull request [#5 there](https://github.com/davamix/phase-kit-try/pull/5): one CI run on its last commit, passed; nine links, all to files that exist, those the pull request changes on its branch, the plan and SPEC.md on `main` (`WF-9`); P5-D9 listed for review with its SPEC version (`WF-29`).
- **Not tried:** see Known issues. A check of Claude's made another way (Q2) came up in P7 itself, as P7-D11.

### 2026-12-19 (T5, the documents' tries)

Three `claude -p` sessions with this branch's kit (`b2142fa`), on Plant Water's new P5, "Export", set up by hand on the try repository's `main` (`836d8bb`). Claude checked each point in the files, not only in the reports.

- **t5-1, `phase-docs` with every gate on:** P5's SPEC v0.1 and handover (`63340cf` there).
  - The quoted links lead to the specification's §4.3 and §4.4 from P5's folder: 6 relative links, none broken (`DO-2`).
  - SPEC §4.3.5 holds five things measured while it was written, each with its command, system and date (`DO-14`, `WF-25`).
  - Q2, which file form the user's spreadsheet program reads, says "T1 measures it": the session left it to a task unprompted, so no question was added by hand (`WF-24`).
  - `W-3`, which the plan registered from the start, is in the handover with its ID (`LS-7`).
- **t5-2, the review, every answer as drafted:** one commit (`21d3f3c` there) with the SPEC, its handover and the plan's status. `Ready v0.1`, no change-log row; five questions in §9.1, Q2 still in §9 (`WF-12`, `WF-24`); the handover no longer says that the SPEC waits (`WF-4`).
- **t5-3, `phase-docs` with the `phase-spec` gate off,** on a local copy with no remote: `Ready v0.1`, eight answers and four decisions starting `Assumed:`, its Q4 for T1 still open and unmarked, and no change-log row about the assumptions (`WF-12`, `WF-24`, P7-D3).
- **Wording fixed after them,** all P7's own: a probe may read a setting but not change it, and a measurement that needs the user is a task; what the review updates in the handover also covers its Status row, links to questions that moved, and the session log.

### 2026-12-19

- Done: SPEC.md v0.1 and this handover, from plan v0.12 and specification v0.14. Then Daniel's review: SPEC.md v0.2, with plan v0.13 and specification v0.15.
