# P9 — Starting a project, and its documents: Handover

| | |
|---|---|
| **Status** | Done. Merged in pull request [#10](https://github.com/davamix/phase-kit/pull/10) on 2026-12-20. |
| **Spec** | [SPEC.md](SPEC.md), version v0.2 |
| **Branch** | `phase/p9-starting-a-project` |
| **Last session** | 2026-12-20 |

This document tracks the phase as it's built. Each task's commit updates the task's row and "Next steps", and the end of every session the rest, so the next one can continue from here.

## Prompt to start or continue

Phase done: no prompt needed.

## Current state

Merged into `main` in pull request [#10](https://github.com/davamix/phase-kit/pull/10) on 2026-12-20, as `ce70c1e`. SPEC.md v0.2; all done criteria pass. CI's six jobs passed on its last commit, `0c3dd8b`, in one run, [50590303202](https://github.com/davamix/phase-kit/actions/runs/50590303202). What Claude chose now stands out, and a review reaches every document it touches:

- **`project-init`** goes on with the defaults when nobody can answer, and reports them. A number that Claude adds is `Proposed`. The report names what became `Agreed` because the choice was left to Claude, and says that the project needs its repository on GitHub before P1.
- **`doc-review`** turns a behaviour that no requirement has into one, from a question of the plan too. It searches the whole plan and the handovers' "For later phases". A change, or an assumption, for a release that isn't planned yet waits in specification §10.
- **`plan-draft`** keeps the phases that the specification fixes, and asks about each that breaks a rule or is at its limit.
- **`phase-close`** carries on what still holds from earlier phases, and keeps only rows that the code, the tests, CLAUDE.md or a project skill don't say.
- **CONTRACT.md** (§1, §3, §9, §10) and the five templates say the same.

Every try of SPEC §4.3.5 passes, in new sessions that loaded this branch's kit (session log). The checks in CLAUDE.md pass on Windows, in Git Bash and in PowerShell 7.6.11: 79 of 79 tests, with no error or warning in the documents and the templates. CLAUDE.md didn't change: 10.3 KB of its 12.

## Next steps

None for P9.

P10 can start now: P6, the one phase it depends on, is `Done`. Its documents aren't written yet: `phase-docs` writes them. P11 waits for P10.

Before P10's documents, the triage of `FB-115` to `FB-125`, from P9's tries and its close: Daniel's, with `doc-review`. What it accepts for 0.3.0 (plan PQ-6) changes the scope of P10 or P11.

## Tasks

The task IDs come from SPEC.md §7. Status: `To do`, `In progress`, `Blocked`, `In review` (the last task, while the pull request is open) or `Done`.

| Task | Status | Notes |
|---|---|---|
| T1 | Done | Q1 measured (P9-D17). CONTRACT.md §1, §3, §9 and §10, with the wording of SPEC §4.2. §1's table also says that `doc-review` changes a handover. |
| T2 | Done | The five templates. This handover uses the new text of "For later phases" too. |
| T3 | Done | `project-init` steps 2 to 5, 8 and 9. What step 9 says about the repository and the defaults, it says whatever the `spec` gate. |
| T4 | Done | `doc-review` steps 2 to 5 and 8, "Rounds with a gate off" and "Reviewing the assumptions". The rule on a release not planned yet stands in step 2, where the answer is applied, rather than in step 4. The review of a phase's assumptions also gets a commit message. |
| T5 | Done | `plan-draft` step 6. `phase-close` steps 3 and 6, and its report names the rows carried on or removed. |
| T6 | Done | The three new projects pass. Two showed a gap, fixed and tried again (session log). |
| T7 | Done | The three reviews pass, and again with `doc-review`'s final wording (session log). |
| T8 | Done | Both closes pass. One showed a fault in `phase-close`, fixed and tried again (session log). |
| T9 | Done | `try-kit`: Shelf Life's moments, and that a `-p` session has no question tool. The feedback register: `FB-115` to `FB-124`, on `main`. |

## Decisions and deviations

Anything decided during implementation that SPEC.md doesn't say, or that changes it. A change to a requirement goes into SPEC.md, the plan or the specification first. Review: `—` when the decision settles a point SPEC.md left open, and it stays `—` after any review; `To review` when it was taken with a review gate off, or the user should see it; `Agreed` once they have, which their merge of the pull request says too. A decision that SPEC.md takes over keeps its row, which names the SPEC version that holds it.

| ID | Date | Decision | Reason | Review |
|---|---|---|---|---|
| P9-D17 | 2026-12-20 | Q1 measured: a session with nobody to answer has no AskUserQuestion tool, as the assumption says. Without it, the session writes its question as text and ends its turn. So `project-init` says to go on with the defaults instead of ending with questions in text. | Two `claude -p` sessions, Claude Code 2.1.340 on Windows 11, each in an empty folder, were told to ask one question with that tool and to report what came back. One had the tool allowed by name. Both looked for it, found none, and ended by asking in plain text. | — |
| P9-D18 | 2026-12-20 | `phase-close` says that the README isn't one of the places where a later phase learns something, so a row stays even when the README says the same. | `WF-16` lists the code, the tests, CLAUDE.md and project skills. In T8's first close, the session counted the README too, and lost the row about PowerShell 5.1's `>`, the very one that `FB-109` names. | — |
| P9-D19 | 2026-12-20 | `plan-draft` asks its question about a fixed phase that is at a rule's limit too, or that holds the foundation, the core rules and the release at once. | `WF-23` asks about a phase that breaks a rule. In T6, a session judged that one phase for the whole release broke none, and told the user about a split only in the plan's text. | — |
| P9-D20 | 2026-12-20 | A behaviour found in an answer joins an existing requirement only when both have the same Source; otherwise it becomes one of its own. Its Source is `Requested` when it comes from the user's own words. | `DO-12`: the Source says who decided what the requirement says. Two reviews put words that the user had only confirmed into `Requested` requirements, and one answered a plan question in their own words. | — |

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
| P10 | P9's lines in CONTRACT.md, to keep: §1 (a change log's order), §3 (the Source column), §9 ("For later phases") and §10 (planning a release; a change, or an assumption, for a release not planned yet). P10 changes §10 too. | [SPEC.md §4.2](SPEC.md#42-interfaces-and-data) |
| P10 | An assumption that the user left for a later release's planning stays `Assumed`, with a line in specification §10 (`GT-7`). So `--list-assumed` lists it at every release until that one is planned, and `release`, which is to show the user everything it lists (`RL-10`), would show it beside what nobody has looked at. Only its line in §10 tells the two apart. | [SPEC.md §4.3.2](SPEC.md#432-doc-review), "Reviewing the assumptions"; CONTRACT.md §10 |
| P11 | For the CHANGELOG: `project-init` works with nobody to answer; a requirement's Source says who decided its numbers; `doc-review` adds a requirement for a confirmed behaviour, and a change for a release not planned yet waits in §10; a review also searches the plan and the handovers; `plan-draft` keeps the phases that the specification fixes, and asks about each that breaks a rule or is at its limit; `phase-close` keeps fewer rows for later phases, and carries on those that still hold. | "Current state", above; CONTRACT.md §3, §9 and §10 |
| P11 | Template wording that P9 changed, for the CHANGELOG's list of what an existing project may want to copy (`DS-2`): the specification's Source list, §10's introduction and §6's word on a project without screens; the plan's examples of shared files; "Newest first." under a change log that goes that way; the handover's text of "For later phases"; the line above CLAUDE.md's Commands. | `templates/` |
| P11 | `shelf-life-off` holds its change and its assumption for 1.1 as they were written before `RL-14` and `GT-7`: `EX-4` is rewritten already, with "From 1.1", under "In 1.1" in its specification §2, and §10 has no line for it, nor for `ST-2` and `Q2`, which stay `Assumed`. So the acceptance run can't show a change that waits in §10, unless it sets one up. It is also the first time that a release is planned from §10: P9 wrote that rule, and no try used it. | [SPEC.md, Out of scope](SPEC.md#out-of-scope); `davamix/shelf-life-off`, specification v0.3 |

## How to verify

On `main`:

- `python -I .claude/skills/kit-checks/checks.py`: every check in CLAUDE.md, 79 of 79 tests.
- CONTRACT.md §3, §9 and §10 against specification `DO-12`, `WF-16`, `RL-14` and `GT-7`.
- `git diff --stat ce70c1e^1 ce70c1e`: the twelve files that P9 changed: CONTRACT.md, five templates, four skills, `try-kit`'s text and this handover.
- The report and the specification §10 that two of the tries wrote: quoted in pull request [#10](https://github.com/davamix/phase-kit/pull/10).
- This phase's own close, the first made with the `phase-close` that P9 changed: session log, 2026-12-20 (close).

## Session log

Newest first.

### 2026-12-20 (close)

- Pull request [#10](https://github.com/davamix/phase-kit/pull/10) is merged and the phase closed. Daniel merged it. It listed no decision `To review`, so the merge agreed none: P9-D17 to P9-D20 keep their `—` (`GT-6`). He has made the three readings of SPEC §6.2: CONTRACT.md §9 and §10, and the report of T6's first project. The phase left no pending wiring. CLAUDE.md's Code structure needed no correction: P9 added, moved and removed no file.
- **For later phases,** the first close by `WF-16` as P9 wrote it: one new row, for P10, and more in three of P11's. Nothing from SPEC §2.2 needed carrying on: each item there comes from a row for `Any`, or one that names P10 or P11 too, or is said by now in CONTRACT.md, the skills or `try-kit`.
- **Skills review,** two proposals, both agreed by Daniel and made:
  1. `try-kit` (`SK-1`), step 3: a line on the account's 5-hour usage limit. About eight sessions, with the work around them, reached it in P4 and in P9, and sixteen did in P8. In P9, all five repeats stopped before they wrote anything, and the work waited three and a half hours. Only rows for P6 and P11 said it, and P10 has tries of its own.
  2. The five rows for `Any` of `FB-125`, which `phase-docs` reads next, for P10. Four are removed, since what still holds of them is in CLAUDE.md, the skills or `try-kit`: P3's on the installed 0.1.0, P5's on `FB-29`, and P6's on a project with no GitHub remote and on the try repository. P6's on a second release is corrected, and is for P11 now.
- Nothing for CLAUDE.md, 10.3 KB of its 12 KB, or for the user level.
- **Found in the kit:** `FB-125`, in the register.
- **The other phases:** P10 and P11 have no SPEC yet, so the close brought none up to date. No other phase closed while P9 was being built, so there was nothing to compare.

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
- **Tried again, with the fixes,** each in a new session on a new copy. All pass:
  - **T6, try 2:** the report has a list of its own, "Choices that became `Agreed`", with `REC-3` and `REC-4`, and says that the user hasn't seen them.
  - **T6, try 3:** `PQ-1` asks whether the release stays one phase, names the rules, gives a split, and assumes that it stays (`WF-23`, P9-D19). The copy's specification got a version for the changed `NF-8` this time.
  - **T7, try 1:** as before, with the 5 days in `SN-2` still `Requested`, and the text of both added requirements in the report.
  - **T7, try 3:** as before. The marks are gone from the phase SPECs in one commit with the handover rows, and `--list-assumed` lists only `ST-2` and `Q2`.
  - **T8, try 1:** the row about PowerShell 5.1's `>` is carried on from P1's handover, with a link that works, and nothing that CLAUDE.md or the tests say is. 8 rows, against 13 in the real close (`WF-16`, P9-D18).
  - **T7, try 2,** with `doc-review`'s last change: `NF-14`, from the answer in the user's own words, is `Requested`, and `PQ-4`'s refusal joined `ST-5`, `Agreed` like it (P9-D20). The specification came first, then the plan in each place that names what changed, its project rules and P2 included.
- **The usage limit:** the five sessions that tried the fixes first hit the account's 5-hour limit, before they wrote anything. They started again once it had reset.
- **Checked before the pull request:** a search of CONTRACT.md, the skills and the templates for stack names finds only the console formats in `deliberate-bugs`, which specification §4.3's rule 1 allows (`EX-1`).
- **No deliberate bugs:** P9 adds no test (P9-D13).
- **What the tries found outside P9's lines:** `FB-115` to `FB-124`, on `main`, to triage. The first matters most: `project-init` commits the brief as it is, even in a project treated as public.
- **Left behind:** nothing on GitHub, and on the PC only the scratch folder. Shelf Life's repositories weren't changed.

### 2026-12-20

- Done: SPEC.md v0.1 and this handover, from plan v0.18 and specification v0.19.
- Measured on clones of the projects built with the kit (SPEC §4.2): whom the "For later phases" rows are for and what they repeat, the order of change logs, and the templates' new lines. Both Shelf Life projects still hold the moments when most of P9's items were found, so the tries start from there.
- Found meanwhile: two examples in the kit name a stack's tools, `adb` and Gradle (`FB-114`, SPEC Q2). And a behaviour confirmed through a plan question never reached Shelf Life's specification, so `WF-20` holds for those questions too (P9-D3).
- The review: everything agreed as drafted. Specification v0.20 and plan v0.19 first, for `FB-114` (Q2), then SPEC.md v0.2, Ready.
