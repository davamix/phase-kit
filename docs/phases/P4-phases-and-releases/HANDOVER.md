# P4 — Phases and releases: Handover

| | |
|---|---|
| **Status** | Done. Merged in pull request [#4](https://github.com/davamix/phase-kit/pull/4) on 2026-12-11. |
| **Spec** | [SPEC.md](SPEC.md), version v0.2 |
| **Branch** | `phase/p4-phases-and-releases` |
| **Last session** | 2026-12-20 |

This document tracks the phase as it's built. Update it at the end of every session, so the next one can continue from here.

## Prompt to start or continue

Phase done: no prompt needed.

## Current state

Merged into `main` in pull request [#4](https://github.com/davamix/phase-kit/pull/4) on 2026-12-11, as `1df5d7a`. SPEC.md v0.2; all done criteria pass. The pull request was a draft from T1; the `handover` skill as P4 changed it updated its description and marked it ready (P4-D7). CI's six jobs passed on its last commit, `dc25f29`, in one run, [48841398842](https://github.com/davamix/phase-kit/actions/runs/48841398842), from the push: marking it ready started none. Daniel merged it with no review comments. The two checks left for the reviewer stayed unticked in its description: his merge is taken as their result. The decisions P4-D5 to P4-D15 stay `To review` until he says otherwise.

- **The contract** (T1, T6, T7): CONTRACT.md §5 lists every stop each gate makes. §6 has a pull request opened early as a draft, one CI run, and full links. §7 has the manual checks' who and when, "ready and start" in one commit, and the order at a release's end. §10 has a change asked for on seeing the release notes. §1 says a SPEC agreed without changes keeps its version, and names the acceptance record's template. With P4-D10 and P4-D15: the review's checks with the `pr` gate off, and a release's record.
- **The templates** (T2): the SPEC template's §6.2 says who makes each manual check and when, and its §8 has the group "After the merge" for a release's last phase. The HANDOVER template's prompt describes each gate as a condition.
- **The skills** (T3 to T7): `handover`, `phase-close`, `release`, `phase-docs` and `phase-start`, as SPEC §4.3 says, with the fixes P4-D9 to P4-D15 that the tries led to. P2's and P3's lines are kept.
- **The README's gates section** (T5) lists every stop, as CONTRACT.md §5 does.
- **The tries** (T6, T7): eight `claude -p` sessions loading this branch's kit, on Plant Water in the private try repository [davamix/phase-kit-try](https://github.com/davamix/phase-kit-try). P2 went from its start to its close through a draft pull request, #1. P3, release 1.0's last phase, went from its documents to its close through #2, a README fix in #3 asked for on seeing the notes, and the published release `v1.0.0`. The session log says what each session showed.
- **Checks,** on `ec4c8c4`, on Windows 11 in Git Bash: `check_docs.py --templates` and `check_docs.py` 0 errors and 0 warnings, contract 2; both plugin validations passed; no positional parameter in the skills; the tests, 72, all passed. CI's six jobs passed on every earlier push of the branch, one run each. CLAUDE.md is 10.1 KB of its 12 KB.

## Next steps

None for P4.

The phase that can start now, with every dependency `Done` in plan §5.1:

- **P5** (Starting a project, and kit feedback): no SPEC.md or HANDOVER.md yet. `phase-docs` writes them, taking this section's rows for P5.

P6 waits for P5.

## Tasks

The task IDs come from SPEC.md §7.

| Task | Status | Notes |
|---|---|---|
| T1 | Done | CONTRACT.md §1, §5, §6, §7 and §10; draft pull request opened |
| T2 | Done | SPEC template §6.2 and §8; HANDOVER template's prompt |
| T3 | Done | `handover`: the user's checks, the open pull request, the handover pushed first, full links, a release's last phase |
| T4 | Done | `phase-close`: the release's check, the pull request's link, the `phase-spec` gate; `release`: no build, a change on seeing the notes |
| T5 | Done | `phase-docs`, `phase-start` and the README's gates section |
| T6 | Done | Try repository `davamix/phase-kit-try`; Plant Water's P2 from start to close, P3's documents, review and start, in five sessions; P4-D9 to P4-D13 from them |
| T7 | Done | Plant Water's P3, release 1.0's last phase, from its tasks to its close, in three sessions: `v1.0.0` published; P4-D14 and P4-D15 from them |
| T8 | Done | This handover, with the changed `handover`: draft #4 updated and marked ready |

## Decisions and deviations

Anything decided during implementation that SPEC.md doesn't say, or that changes it. A change to a requirement goes into SPEC.md, the plan or the specification first. Review: `—` when the decision settles a point SPEC.md left open; `To review` when it was taken with a review gate off, or the user should see it; `Agreed` once they have.

| ID | Date | Decision | Reason | Review |
|---|---|---|---|---|
| P4-D9 | 2026-12-11 | When the user's checks before the pull request wait, `handover` still saves the session: it updates and pushes the handover, naming the checks that wait, and leaves the pull request as it is. | T6's first session met step 3's "stop until they report" beside "if it isn't complete, go on to step 4", and had to guess. SPEC §4.3.3 says only that it waits. | Agreed |
| P4-D10 | 2026-12-11 | With the `pr` gate off, `handover` asks for the user's checks for the review, and waits for them, before it merges. CONTRACT.md §7 says so too. | With the gate off there is no reviewer, and the merge needs every done criterion, manual checks included. SPEC §4.3.3 left it open. | Agreed |
| P4-D11 | 2026-12-11 | `handover`'s next steps for a complete phase say who merges as a condition of the `pr` gate, as the prompt does. | T6's second session: P2's handover assumed the gate was on, and that session's prompt turned it off. `DO-9`'s reason holds for the next steps too. | Agreed |
| P4-D12 | 2026-12-11 | In a release's last phase, `phase-docs` replaces the end of the prompt's point 5, instead of adding to it: "…if it is off, the skill merges it once CI passes. After the merge: the phase-kit:release skill, which waits for my go-ahead, then phase-kit:phase-close." | T6's third session: added to the template's "…merges it once CI passes, and closes the phase", it contradicted itself. SPEC §4.2's wording is a suggestion; this one says what `RL-4` needs. | Agreed |
| P4-D13 | 2026-12-11 | `phase-start` gives a kit template's path in the conversation only, and never writes it into the project's files. | T6's fourth session wrote the template's absolute path into P3's handover. With an installed kit, that path is in the user's folder and can hold their name (`NF-5`), which Q2 meant to keep out of the repository. | Agreed |
| P4-D14 | 2026-12-11 | `release`'s "Before" allows the `Open` wiring items the release's last phase completes: its `phase-close`, after the release, marks them `Done`. | T7: under `RL-4`'s order, "no `Open` item for this release" can't hold before `phase-close` runs, so the two skills blocked each other (`W-2` in Plant Water). | Agreed |
| P4-D15 | 2026-12-11 | A release's record goes straight to `main` with no new version (CONTRACT.md §1, §6), and `release` gives the Releases row's form, `X.Y.Z (<date>, tag vX.Y.Z, commit <short sha>)`. | T7: once the record comes after the merge (`RL-4`), the contract said neither where it goes nor whether it raises the specification's version. | Agreed |

## Known issues

- P4-D14 and P4-D15 came from T7's last session. No later session has tried them.
- The tries' sixth session ended at the account's 5-hour usage limit, before its report. Its work, up to pull request #2, was checked in the try repository instead.

## Pending wiring

Connections to other phases left for later. ID `—` until `phase-close` registers the item in plan §5.4. For: the phase that completes it, or `—` if not chosen yet.

| ID | What | For |
|---|---|---|

## For later phases

What this phase leaves for a later one: a decision, a limit, something left out of scope, a pitfall. `handover` adds items as they come up, `phase-close` completes the section, and `phase-docs` reads it when it writes a later phase's documents. For: a phase ID, several (`P4, P5`), or `Any`. What: the knowledge itself, in a sentence or two. Where: the exact place that says more, a file and section, or an ID.

| For | What | Where |
|---|---|---|
| P6 | The try repository, with Plant Water and its test releases, stays for P6's run of the whole lifecycle. Nothing there is deleted without Daniel's go-ahead. | [SPEC.md Q3](SPEC.md#91-answered-questions) |
| P6 | `release` handles a release with no build, as this repository's: the release is the tagged commit, with no artifact and no hash. | P4-D4; [SPEC.md §4.3.5](SPEC.md#435-release) |
| P6 | The try repository holds Plant Water at `v1.0.0`, with P1 to P3 `Done`. A new run of the whole lifecycle needs a new sample project there, or another private repository: rewriting its `main` needs Daniel's go-ahead. | [Session log](#session-log), T7 |
| P6 | Eight `claude -p` sessions for T6 and T7 reached the account's 5-hour usage limit once. A whole-lifecycle run should plan its sessions, and check the try repository when one ends early. | [Known issues](#known-issues) |
| P6 | `release` records a release straight on `main`, with no new version: the specification's Releases row takes `X.Y.Z (<date>, tag vX.Y.Z, commit <short sha>)`. | P4-D15 |
| P6 | What 0.2.0 changes for a user, from P4, for the CHANGELOG: every stop of each gate in CONTRACT.md §5 and the README; a manual check's who and when; full links, a draft pull request used, and one CI run; a SPEC agreed without changes keeps its version; "ready and start" in one commit; a release's last phase ends with the merge, `release`, then `phase-close`; `release` with no build, and a change asked for on seeing the notes. | SPEC §2; P4-D9 to P4-D15 |
| P5 | The files P5 changes carry P4's lines. Keep them: `phase-close` step 1's release check, step 3's pull request link and CI result and both groups of done criteria, step 8's `phase-spec` gate; CONTRACT.md §1's release record and SPEC agreed without changes, §6's three bullets on pull requests, §7's manual checks. | SPEC §4.3.1, §4.3.4; P4-D10, P4-D15 |
| P6 | P6 is 0.2.0's last phase: its SPEC's §8 has the group "After the merge", and names the acceptance record's template, as `phase-docs` now writes them. It ends with its pull request, the merge, `release`, then `phase-close`, which checks `v0.2.0` is published before closing it (`RL-4`). | CONTRACT.md §7; P4-D3 |
| P6 | P4-D14 and P4-D15 weren't tried after their fix: P6's release of 0.2.0 is their first use. `release` may start with `Open` wiring that P6 itself completes, and records the release straight on `main`. | P4-D14, P4-D15 |
| P6 | For the lifecycle with the gates off (`GT-4`): with `phase-spec` off, `phase-close` goes straight on to the next phase's documents, and `phase-docs` commits a new SPEC once, as `Ready v0.1`, its answers `Assumed:`. Neither was tried in P4, whose tries had `phase-spec` on at those steps. | P4-D5, P4-D8 |
| Any | `tests/sample_project.py` keeps the SPEC template's "After the merge" group in every phase, and writes no §1 goal or §2.2. A try that needs a realistic phase, or that runs `handover` (which reads that group), sets these up first, as T6 did. | [Session log](#session-log), T6 |
| Any | `try-kit` with a GitHub repository: a `claude -p` session can push, open and merge pull requests and publish a release with `--permission-mode acceptEdits` and `--allowedTools "Bash(git *)" "Bash(gh *)" "Bash(python *)"`. Give it `< /dev/null`, or it waits 3 s for input. It may put a worktree inside the project's folder, `.worktrees/`, which it can't leave: remove it afterwards. | [Session log](#session-log), T6, T7 |

## How to verify

- The tests: `python -I -m unittest discover -s tests -v` from the repository's root (`python3` on Linux).
- The documents and the templates: `python -I plugins/phase-kit/scripts/check_docs.py`, and the same with `--templates`.
- The plugin: `claude plugin validate .` and `claude plugin validate ./plugins/phase-kit`.
- Positional parameters: `grep -n '\$[0-9]' plugins/phase-kit/skills/*/SKILL.md` prints nothing.
- The tries: [davamix/phase-kit-try](https://github.com/davamix/phase-kit-try)'s pull requests #1 to #3 and its release `v1.0.0`. `gh run list --commit <full sha>` gives a commit's CI runs; a short SHA gives none.

## Session log

Newest first.

### 2026-12-20 (the decisions to review)

- P4-D9 to P4-D15 are `Agreed`, as Daniel answered at P8's close. Pull request [#4](https://github.com/davamix/phase-kit/pull/4), which he merged, listed all seven, and since P8 such a merge agrees them (`GT-6`). The general case is `FB-113`.

### 2026-12-11 (close)

- Done: pull request [#4](https://github.com/davamix/phase-kit/pull/4) merged by Daniel on 2026-12-11, as `1df5d7a`. The phase is closed on `main`: plan §5.1 `Done`, SPEC §8 ticked, this handover finished. No pending wiring came from P4 or was for it.
- Skills review, as Daniel picked: `try-kit` (`SK-1`) gets a step for what needs GitHub, on the try repository: a realistic sample project, the `claude -p` flags, each prompt's gates and answers, a session that ends early, the full SHA, worktrees inside the folder. At the user level, a new `~/.claude/CLAUDE.md` on Daniel's PC notes that an Edit sent beside a committing Bash command can be held while the commit goes ahead. CLAUDE.md and the phase rules: nothing to change. Feedback register: nothing new; the kit's flaws the tries found were fixed in P4 (P4-D9 to P4-D15).

### 2026-12-11 (implementation)

- Done: T1 to T8. The contract, the SPEC and HANDOVER templates, the five skills and the README's gates section, each task committed once the checks passed, and CI's six jobs passed on each push, one run each. Pull request [#4](https://github.com/davamix/phase-kit/pull/4) opened as a draft at T1 (P4-D7), and this handover marks it ready.
- T2: the template's "After the merge" group says "published the release", not the SPEC's suggested "vX.Y.Z": the sample builder replaces every "vX.Y" with a version, which would give "v0.3.Z".
- T6, the try repository: `davamix/phase-kit-try`, private, made with `gh repo create`. Plant Water from this branch's templates, set up with P2 `Ready` and not started, real manual checks, P2-D2 opening its pull request early, and a one-job CI workflow. A first session quoted the new `handover` description: sessions started with `--plugin-dir` load this branch's kit.
- T6, the sessions:
  1. `phase-start` opened P2's draft, #1, as its SPEC said. `handover` stopped for the user's check before the pull request, saved the session and left the draft alone; the skill's wording made it guess (P4-D9). It also corrected P2's SPEC, which the sample builder leaves without §1 and §2.2: not the kit's fault.
  2. With the user's results and the gates `phase-spec`: `handover` asked for both user checks, the review's included, before merging with `pr` off (P4-D10). It pushed the handover, then updated #1 and marked it ready: one CI run on its last commit, from the `pull_request` event. Full links, the plan on `main`, the phase's files on its branch. `phase-close` recorded the link and CI's result, and stopped before P3's documents. P2's next steps had assumed `pr` on (P4-D11).
  3. `phase-docs` found P3 to be release 1.0's last phase, from plan §5.1: §8's two groups, ACCEPTANCE.md and its template named, acceptance checks A1 to A6, a "(Claude, after the merge)" check. Point 5 contradicted itself (P4-D12).
  4. First review round, four answers that change the specification and the plan, and P3-D5 changed: specification v0.4 and plan v0.3 first, each in its own commit, then SPEC v0.2. The plan §3 permissions only with the prompt's go-ahead, as a stop whatever the gates.
  5. Second round, the other six as drafted, "start P3": the SPEC kept v0.2 with no change-log row, and one commit on `main`, "P3 spec v0.2 ready; P3 in progress". No draft, as P3-D5 then said. `phase-start` gave the template's path, and the session wrote it into P3's handover (P4-D13).
- T7, the sessions:
  1. P3's tasks stopped at T3: Plant Water's design needed a third permission, and plan §3 changes stop whatever the gates. The next session removed the template's path from the handover, as P4-D13 says.
  2. With that answer: plan v0.4, SPEC v0.3 and v0.4, T3 to T5, ACCEPTANCE.md from the template, CLAUDE.md's Release section with no build. `handover` pushed its commit at 14:58:04 UTC and created #2 at 14:58:27: one CI run on it. "Left for the reviewer" held the review's check. This session ended at the usage limit before its report; the try repository showed its work. Claude merged #2, as the user would with `pr` on.
  3. `phase-close` stopped: no release yet. `release` 1.0.0 with no build; asked, on seeing the notes, for a README, it stopped, made the change in #3 as a small fix, merged it once CI passed, started again from step 1 on the new commit, found the notes byte for byte the same and published without asking again. `v1.0.0`, not a draft or a pre-release, no assets. `phase-close` then closed P3, both groups ticked, "Released as v1.0.0". It met two flaws: `release` waited for `phase-close` to mark the last phase's wiring done (P4-D14), and a release's record had no rule (P4-D15).
- Notes: in this session, an Edit sent beside a Bash command that commits it can be held for a re-check while the commit goes ahead: twice, a commit held a decision's row without its skill change, and the next commit made it.
- What the session left behind: the private try repository `davamix/phase-kit-try`, with Plant Water at `v1.0.0`, its pull requests #1 to #3 merged, and branches `phase/p2-watering`, `phase/p3-reminders` and `fix/readme`, for P6. The local scratch copy is deleted. The try sessions saved no memory notes; their transcripts stay in Claude Code's projects folder.

### 2026-12-11 (review)

- Done: Daniel agreed the SPEC, with Q1 to Q3 answered as drafted. Specification v0.9 records Q1 in `WF-12`; SPEC.md v0.2 is `Ready`. For Q3, Claude makes the try repository at T6.

### 2026-12-11

- Done: SPEC.md v0.1 and this handover written, with `phase-docs`.
- Notes: the phase waits for the SPEC's review (the `phase-spec` gate is on).
