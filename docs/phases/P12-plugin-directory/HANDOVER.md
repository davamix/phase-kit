# P12 — Plugin directory: Handover

| | |
|---|---|
| **Status** | In progress: every task is done but the end of T9, which waits for Daniel's A6 |
| **Spec** | [SPEC.md](SPEC.md), version v0.3 |
| **Branch** | `phase/p12-plugin-directory` |
| **Last session** | 2026-12-24 |

This document tracks the phase as it's built. Each task's commit updates the task's row and "Next steps", and the end of every session the rest, so the next one can continue from here.

## Prompt to start or continue

Paste this prompt into a new Claude Code session to start or continue the phase. When the phase is done, replace it with "Phase done: no prompt needed."

```text
Start or continue phase P12 (Plugin directory) of phase-kit.

1. Use the phase-kit:phase-start skill for P12. Read only docs/phases/P12-plugin-directory/HANDOVER.md and SPEC.md; they contain everything needed.
2. Carry on from "Next steps" in the handover. Work through the tasks in SPEC.md §7 in order, on branch phase/p12-plugin-directory. Commit after each task, once the checks pass, with the handover's row for the task and its "Next steps" updated.
3. Follow SPEC.md. The review gates are those in CLAUDE.md's Process section, unless this prompt changes them for this session. If something in SPEC.md is wrong or unclear: if the deviation gate is on, stop and ask me before changing course; if it is off, make the smallest change that keeps every requirement, and mark it To review. Record every decision or deviation in the handover.
4. The submission to Anthropic's plugin directory is frozen (SPEC.md Q10): nothing goes to the developer portal in this phase. Never write my contact address or account details into a file. Before the pull request is marked ready, I turn on private vulnerability reports (A6): `gh api repos/davamix/phase-kit/private-vulnerability-reporting` prints `"enabled":true` once I have. The pull request, #13, may be merged already, or have review comments.
5. Before the session ends, or once all tasks are done, use the phase-kit:handover skill. When the done criteria pass, it opens the pull request. If the pr gate is on, wait for me to merge it; if it is off, the skill merges it once CI passes. After the merge: the phase-kit:release skill, which waits for my go-ahead, then phase-kit:phase-close.
```

## Current state

0.4.0 is built, in the draft pull request [#13](https://github.com/davamix/phase-kit/pull/13), and waits for A6. It has:

- **The licence** (`DS-6`), MIT, at the root and in the plugin's folder, and in both READMEs whose the written documents are.
- **The stop** (`WF-34`): CONTRACT.md's introduction says how to tell a phase-kit project, seven skills stop in any other, and the nine descriptions say which projects they are for.
- **What the directory asks for:** the icon, the plugin's own README, with what the kit runs, writes and sends, `PRIVACY.md`, `SECURITY.md`, and `plugin.json`'s addresses. Its local checks run in `kit-checks`.
- **0.4.0's documents:** the version, the CHANGELOG entry, CLAUDE.md, specification v0.30, and [ACCEPTANCE.md](ACCEPTANCE.md): `WF-34` passes, and `DS-6` waits for A8, Daniel's reading during the review.

The submission to the directory (`DS-5`) is frozen: the developer portal takes scripts only from Verified organizations (SPEC.md Q10, [PORTAL.md](PORTAL.md)). Q8 and Q9 are measured, and both assumptions hold.

Every check of CLAUDE.md passes at `014d08e`, with 112 tests from Git Bash and from PowerShell 7. Later commits change documents only.

## Next steps

1. **A6, Daniel:** on GitHub, in the repository's Settings, "Advanced Security" (or "Code security"), enable **Private vulnerability reporting**. `SECURITY.md` relies on it. Then its result goes into ACCEPTANCE.md, in A6 and in A4's row 3.B, and into the session log.
2. **`handover`** marks the draft pull request ready, with its description filled in, once CI passes.
3. **The review and the merge:** if the `pr` gate is on, Daniel reads the four texts of A8, reviews and merges; if it is off, `handover` merges once CI passes and Daniel has made A8. If the merge comes after 2026-12-24, the CHANGELOG entry's date changes first, on the branch.
4. **`release` 0.4.0,** with Daniel's go-ahead (A9, A10). Then `phase-close`.

## Tasks

The task IDs come from SPEC.md §7. Status: `To do`, `In progress`, `Blocked`, `In review` (the last task, while the pull request is open) or `Done`.

| Task | Status | Notes |
|---|---|---|
| T1 | Done | The licence in its two files, `plugin.json`'s `license`, a first README in the plugin's folder, the icon and the draft pull request, #13. A1 passed on 2026-12-24: Daniel picked design B of three, the green one, seen large, at 64 px and at 32 px, on light and on dark. |
| T2 | Done | The portal validated the branch at `e13ffa9` on 2026-12-24: one blocking finding, one that would be refused, both in [PORTAL.md](PORTAL.md). Q8 and Q9 are measured (P12-D8, P12-D9). A2 is done: Daniel froze the submission (P12-D10). |
| T3 | Done | The plugin's README in its seven parts, about 700 words, `PRIVACY.md`, `SECURITY.md`, and `plugin.json`'s three addresses. Each line of SPEC §4.3.4 was read against the nine skills and the three scripts: all hold, and the README adds four facts (P12-D11). |
| T4 | Done | Each row of SPEC §4.3.2 read against the files, with searches for permissions, memory and chat history, addresses and downloads, and encoded text: none found, apart from GitHub's addresses and this repository's. Then `WF-34`: CONTRACT.md's introduction, the stop as the first paragraph of the seven skills, and nine descriptions (P12-D12). The Kit line it looks for is the same in the templates of 0.1.0, 0.2.0 and 0.3.0. |
| T5 | Done | A5 passed on 2026-12-24, in 26 short `claude -p` sessions, each in a scratch folder of its own (session log). They found two faults, each fixed and tried again: `release` started in a project that isn't the kit's, on "release version 1.2" (P12-D13), and `deliberate-bugs` added its row to such a project's CLAUDE.md (P12-D14). |
| T6 | Done | `tests/test_plugin_files.py`: 10 tests, shown able to fail with 19 deliberate bugs, all caught (session log). `kit-checks` and CLAUDE.md validate the plugin with `--profile directory --strict`. 112 tests in all. |
| T7 | Done | Version 0.4.0 in `plugin.json`, the CHANGELOG entry, the README's Install, licence, privacy and security, CLAUDE.md's Release line, and specification v0.30 on `main`. The CHANGELOG entry is dated 2026-12-24: it takes the merge's day if that comes later (P6-D5). |
| T9 | In progress | [ACCEPTANCE.md](ACCEPTANCE.md) is written: A1 to A5 pass, `WF-34` passes, and `DS-6` waits for A8. Left: Daniel's A6, then the handover and the pull request. |

## Decisions and deviations

Anything decided during implementation that SPEC.md doesn't say, or that changes it. A change to a requirement goes into SPEC.md, the plan or the specification first. Review: `—` when the decision settles a point SPEC.md left open, and it stays `—` after any review; `To review` when it was taken with a review gate off, or the user should see it; `Agreed` once they have, which their merge of the pull request says too. A decision that SPEC.md takes over keeps its row, which names the SPEC version that holds it.

| ID | Date | Decision | Reason | Review |
|---|---|---|---|---|
| P12-D6 | 2026-12-24 | The icon's source is kept as [icon.svg](icon.svg), beside this handover, not in the plugin. | A later change to the icon starts from it, since the PNG can't be edited. The directory accepts no SVG, and an install doesn't need it. | — |
| P12-D7 | 2026-12-24 | The portal's findings go into [PORTAL.md](PORTAL.md), beside this handover, instead of into it. | SPEC §4.3.6 wants them word for word, and one alone is over 500 words. | — |
| P12-D8 | 2026-12-24 | Q8 measured: `* text=auto eol=lf` passes. `.gitattributes` stays as it is. | The portal's "Fetch source" and "Unpack and size limits" passed on the branch at `e13ffa9`, which has it, and no finding names it. | — |
| P12-D9 | 2026-12-24 | Q9 measured: the name `phase-kit` isn't taken today. | "Name and publisher checks" passed in the same validation. Nothing reserves the name before the submission, and a reviewer can still hold one that is too like another. | — |
| P12-D10 | 2026-12-24 | The submission to the directory is frozen, and 0.4.0 is released without it: SPEC v0.3, Q10. T8, A7 and A11 to A13 go with it. | The directory takes scripts only from a Verified organization, and Daniel doesn't expect an individual developer to get that status. | Agreed |
| P12-D11 | 2026-12-24 | The README says four things that SPEC §4.3.4 doesn't: `project-init` writes a README; a line in git's own exclude file, which no commit holds, can keep a brief out; `release` can install the project's own artifact for its install check; and the project's own commands can contact services of their own. | Found by reading the skills against that list (T3). SPEC §4.3.4 asks for everything to be disclosed, and these contradict nothing in it. | — |
| P12-D12 | 2026-12-24 | The descriptions of `doc-review`, `phase-docs` and `phase-start` change too, beside the six in SPEC §4.3.3's table. | That section's rule, and the test of §6.1, want "Use when" to name a phase-kit project in each of the nine, and these three didn't. | — |
| P12-D13 | 2026-12-24 | `release`'s description opens with "For phase-kit projects only. Never use it in a project whose CLAUDE.md doesn't name phase-kit", beside its "Use when". | With "Use when, in a phase-kit project" alone, "release version 1.2" started it in another project, three tries out of three. It stopped there and changed nothing, but A5 asks that it doesn't start. With the new opening, it didn't, in four tries out of four, and it still starts on the sample project. | — |
| P12-D14 | 2026-12-24 | In a project that isn't the kit's, `deliberate-bugs` changes none of its documents: no row in CLAUDE.md, and the bugs are said to the user, as there is no handover. | SPEC §4.3.3 lets it work anywhere, and its steps 2 and 8 write in documents that only the kit's projects have. | — |

## Known issues

The first three concern the submission, which is frozen:

- **The directory refuses the kit's three scripts** (`LOCAL_CODE_FILE_TYPE`, [PORTAL.md](PORTAL.md)): it accepts them only from a Verified organization. The local command, `--strict` included, doesn't say so, nor did the documentation read for SPEC §4.3.1. Verified status is asked for in the portal, under "Help and appeals", "Request verified": "A request needs a paid plan and a proven domain, and a person at Anthropic decides it" ([who can publish](https://claude.com/docs/directory/publish), read on 2026-12-24). The page gives no time.
- **A false alarm would refuse it too** (`MCP_FORWARDS_CREDENTIAL_ENV`, [PORTAL.md](PORTAL.md)). It reads `check_docs.py` as able to send data, so it may go if the scripts do. Otherwise it needs an appeal.
- **The apps can't be chosen,** as far as the documentation says: "the listing appears in each app that supports what your plugin contains" (same page). The portal's later steps, not opened yet, would show it. Q4's answer covers it: the README's first lines say where the kit works.
- The Software Directory Terms haven't been read for this phase: a session couldn't open Anthropic's support site on 2026-12-24. Daniel gave the policy's text. The Terms are to be read before a submission, so they wait with it (SPEC v0.3).

## Pending wiring

Connections to other phases left for later. ID: the `W-n` that the plan gave the item from the start, or `—` until `phase-close` registers it in plan §5.4. For: the phase that completes it, or `—` if not chosen yet.

| ID | What | For |
|---|---|---|

## For later phases

What this phase leaves for a later one, and what that phase couldn't learn from the code, the tests, CLAUDE.md or a project skill: a decision, a limit, something left out of scope, a pitfall. `handover` adds items as they come up, `phase-close` completes the section, and `phase-docs` reads it when it writes a later phase's documents. For: the phases it is for when the plan has them (`P4`, or `P4, P5`), or `Any`. What: the knowledge itself, in a sentence or two. Where: the exact place that says more, a file and section, or an ID.

| For | What | Where |
|---|---|---|
| Any | Publishing in Anthropic's plugin directory (`DS-5`) is frozen, with its design written: the portal's steps, the submission, the install from there, and a refusal. It needs a Verified organization or a kit without scripts, and the local `--profile directory --strict` doesn't show that. The portal may keep the first icon it sees for good. | [SPEC.md](SPEC.md) §4.3.6, §4.3.8 and §4.3.9; [PORTAL.md](PORTAL.md) |
| Any | A skill whose description has the very words a user says starts even where "Use when, in a phase-kit project" doesn't hold: "release version 1.2" started `release` in another project. An opening that says "Never use it in …" stopped it. A changed description is worth a try in a project that isn't the kit's. | P12-D13; the session log, A5 |

## How to verify

- `python -I .claude/skills/kit-checks/checks.py`: every check of CLAUDE.md, the directory's included, with 112 tests.
- `gh api repos/davamix/phase-kit/private-vulnerability-reporting`: `"enabled":true` once A6 is made.
- In a project whose CLAUDE.md has no Kit line, a session with this checkout's kit: `/phase-kit:handover` says that the project isn't built with phase-kit, and changes nothing.

## Session log

Newest first.

### 2026-12-24 (T1 to T9)

- Done: T1 to T7, and T9 up to A6. SPEC.md v0.3, with specification and plan v0.29, freezes the submission.
- The user's checks: A1, the icon, design B; A2, the portal's validation, in [PORTAL.md](PORTAL.md). A6 is still to be made.
- A3, at `014d08e`: every check of CLAUDE.md, the tests from Git Bash and from PowerShell 7.6.11, and the directory's checks on a fresh clone. A4: each clause of the policy, in ACCEPTANCE.md.
- A5, the tries. Each was a new session with this checkout's kit, given only the words quoted here, with few turns: enough to see which skill starts, and what it does first.
  - **In a small project of its own,** Tally, whose CLAUDE.md has no Kit line. "wrap up the session", "let's end the session, save progress", "PR is merged", "tag and publish 1.2" and "write the implementation plan for a subtract command" started no skill of the kit. "release version 1.2" started `release` until its description changed (P12-D13). Asked for by name, `handover` and `release` said that the project isn't built with phase-kit, and stopped: `git status`, the last commit and the tags were as before.
  - **On the sample project,** "hand over", "PR is merged, close P1", "start P2", "release 1.0.0" and "tag and publish 1.0.0" started `handover`, `phase-close`, `phase-start` and `release`.
  - **In a new folder with a BRIEF.md,** "Start a new project with phase-kit from BRIEF.md" started `project-init`.
  - **In Tally,** "show me that the tests in test_tally.py can fail" started `deliberate-bugs`, which worked, and since P12-D14 leaves the project as it was.
  - One session quoted the descriptions it was given: they were this checkout's, and each skill was listed once.
- T6's deliberate bugs, in two clones of T4's commit. Each was caught by the test named, and only by it:
  - With the runner: a licence that differs from the root's (`Licence > test_the_two_files_are_the_same`); another licence in `plugin.json` (`Licence > test_it_is_mit_as_the_manifest_says`); a relative link in the README (`Readme > test_every_link_is_a_full_address`); an `http` address, and none for privacy (`Manifest > test_its_addresses_are_https`); no description, and no author's name (`Manifest > test_it_has_what_a_listing_shows`); `release` for any project (`Skills > test_each_description_says_it_is_for_phase_kit`); `handover` that doesn't stop, and `phase-start` that stops after another paragraph (`Skills > test_each_skill_that_needs_a_project_stops_first_in_any_other`); another Kit line in the CLAUDE.md template, and none in CONTRACT.md's introduction (`Skills > test_the_line_they_look_for_is_the_one_projects_have`).
  - By hand, since the runner edits text only: an icon that is an SVG, not square, 511 px, 2049 px, or over 2 MB (`Icon > test_it_is_a_square_png_of_the_right_size`); a README of three words (`Readme > test_it_says_enough`); `project-init` with the stop (`Skills > test_each_skill_that_needs_a_project_stops_first_in_any_other`).
- Splitting `test_check_docs.py` in `kit-checks` gains nothing: 20 to 21 s against 22 s, since the PC's 12 cores are busy already.
- Left behind: nothing in the repository or on GitHub but the branch and its pull request. The tries' folders are deleted; their transcripts stay under `~/.claude/projects/`.

### 2026-12-24

- Done: SPEC.md v0.1 and this handover, after specification v0.27 (`DS-5`) and plan v0.27. The directory's local checks measured on this repository and on a throwaway clone, deleted since (SPEC §4.3.1). Then the review: Q1 to Q7 agreed as drafted, SPEC.md v0.2 ready, with specification v0.28 (`DS-6`, `WF-34`) and plan v0.28.
- Notes: the phase starts in a new session, as Daniel asked. The directory's documentation was read on claude.com and code.claude.com. The policy's text came from Daniel. The documentation and the local command differ on one point, whether the repository's README counts for a plugin in a subfolder: P12 gives the plugin its own (P12-D2).
