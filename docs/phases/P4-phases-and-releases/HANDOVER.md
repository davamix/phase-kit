# P4 — Phases and releases: Handover

| | |
|---|---|
| **Status** | In progress: T1 next |
| **Spec** | [SPEC.md](SPEC.md), version v0.2 |
| **Branch** | `phase/p4-phases-and-releases` |
| **Last session** | 2026-12-11 |

This document tracks the phase as it's built. Update it at the end of every session, so the next one can continue from here.

## Prompt to start or continue

Paste this prompt into a new Claude Code session to start or continue the phase. When the phase is done, replace it with "Phase done: no prompt needed."

```text
Start or continue phase P4 (Phases and releases) of phase-kit.

1. Use the phase-kit:phase-start skill for P4. Read only docs/phases/P4-phases-and-releases/HANDOVER.md and SPEC.md; they contain everything needed.
2. Carry on from "Next steps" in the handover. Work through the tasks in SPEC.md §7 in order, on branch phase/p4-phases-and-releases. Commit after each task, once the checks pass.
3. Follow SPEC.md. The review gates are those in CLAUDE.md's Process section, unless this prompt changes them for this session. If something in SPEC.md is wrong or unclear: if the deviation gate is on, stop and ask me before changing course; if it is off, make the smallest change that keeps every requirement, and mark it To review. Record every decision or deviation in the handover.
4. Notes for this phase:
   - P4 is built in the main checkout, on its branch. The folder is switched to phase-kit-dev, so sessions there load this branch's kit (plan §6.1). If a session lists no phase-kit skills, check the junction first. Commit each skill's change whole: a session may load a half-changed one.
   - The pull request is a draft from T1 (P4-D7). At the end, the handover skill as T3 changes it updates the draft and marks it ready: its first use.
   - T6 makes the try repository, davamix/phase-kit-try, private (SPEC Q3): I gave the go-ahead in the SPEC's review. The tries merge, tag and publish only there, and nothing there is deleted without my go-ahead.
   - The tries use try-kit. A claude -p session needs --plugin-dir and --add-dir, both <checkout>/plugins/phase-kit, can't run compound commands, and can't wait for an answer: its prompt gives the gates for that session and any go-ahead.
   - No script changes: no new tests and no deliberate bugs (P4-D6). CI's six jobs still run on each push.
5. Before the session ends, or once all tasks are done, use the phase-kit:handover skill. When the done criteria pass, it opens the pull request. If the pr gate is on, wait for me to merge it; if it is off, the skill merges it once CI passes, and closes the phase.
```

## Current state

Not started. SPEC.md v0.2 is `Ready`: Q1 to Q3 answered as drafted, and specification v0.9 records Q1 in `WF-12`. P2 and P3 are `Done`, and the main checkout, on `main`, is switched to `phase-kit-dev`.

## Next steps

1. Once SPEC.md is `Ready`, start the phase with `phase-start` in the main checkout, and run T1: CONTRACT.md's §1, §5, §6, §7 and §10, then push the branch and open the draft pull request.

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
| T8 | To do | |

## Decisions and deviations

Anything decided during implementation that SPEC.md doesn't say, or that changes it. A change to a requirement goes into SPEC.md, the plan or the specification first. Review: `—` when the decision settles a point SPEC.md left open; `To review` when it was taken with a review gate off, or the user should see it; `Agreed` once they have.

| ID | Date | Decision | Reason | Review |
|---|---|---|---|---|
| P4-D9 | 2026-12-11 | When the user's checks before the pull request wait, `handover` still saves the session: it updates and pushes the handover, naming the checks that wait, and leaves the pull request as it is. | T6's first session met step 3's "stop until they report" beside "if it isn't complete, go on to step 4", and had to guess. SPEC §4.3.3 says only that it waits. | To review |
| P4-D10 | 2026-12-11 | With the `pr` gate off, `handover` asks for the user's checks for the review, and waits for them, before it merges. CONTRACT.md §7 says so too. | With the gate off there is no reviewer, and the merge needs every done criterion, manual checks included. SPEC §4.3.3 left it open. | To review |
| P4-D11 | 2026-12-11 | `handover`'s next steps for a complete phase say who merges as a condition of the `pr` gate, as the prompt does. | T6's second session: P2's handover assumed the gate was on, and that session's prompt turned it off. `DO-9`'s reason holds for the next steps too. | To review |
| P4-D12 | 2026-12-11 | In a release's last phase, `phase-docs` replaces the end of the prompt's point 5, instead of adding to it: "…if it is off, the skill merges it once CI passes. After the merge: the phase-kit:release skill, which waits for my go-ahead, then phase-kit:phase-close." | T6's third session: added to the template's "…merges it once CI passes, and closes the phase", it contradicted itself. SPEC §4.2's wording is a suggestion; this one says what `RL-4` needs. | To review |
| P4-D13 | 2026-12-11 | `phase-start` gives a kit template's path in the conversation only, and never writes it into the project's files. | T6's fourth session wrote the template's absolute path into P3's handover. With an installed kit, that path is in the user's folder and can hold their name (`NF-5`), which Q2 meant to keep out of the repository. | To review |
| P4-D14 | 2026-12-11 | `release`'s "Before" allows the `Open` wiring items the release's last phase completes: its `phase-close`, after the release, marks them `Done`. | T7: under `RL-4`'s order, "no `Open` item for this release" can't hold before `phase-close` runs, so the two skills blocked each other (`W-2` in Plant Water). | To review |
| P4-D15 | 2026-12-11 | A release's record goes straight to `main` with no new version (CONTRACT.md §1, §6), and `release` gives the Releases row's form, `X.Y.Z (<date>, tag vX.Y.Z, commit <short sha>)`. | T7: once the record comes after the merge (`RL-4`), the contract said neither where it goes nor whether it raises the specification's version. | To review |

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
| P6 | The try repository, with Plant Water and its test releases, stays for P6's run of the whole lifecycle. Nothing there is deleted without Daniel's go-ahead. | [SPEC.md Q3](SPEC.md#91-answered-questions) |
| P6 | `release` handles a release with no build, as this repository's: the release is the tagged commit, with no artifact and no hash. | P4-D4; [SPEC.md §4.3.5](SPEC.md#435-release) |

## How to verify

- The tests: `python -I -m unittest discover -s tests -v` from the repository's root (`python3` on Linux).
- The documents and the templates: `python -I plugins/phase-kit/scripts/check_docs.py`, and the same with `--templates`.
- The plugin: `claude plugin validate .` and `claude plugin validate ./plugins/phase-kit`.
- Positional parameters: `grep -n '\$[0-9]' plugins/phase-kit/skills/*/SKILL.md` prints nothing.

## Session log

Newest first.

### 2026-12-11 (review)

- Done: Daniel agreed the SPEC, with Q1 to Q3 answered as drafted. Specification v0.9 records Q1 in `WF-12`; SPEC.md v0.2 is `Ready`. For Q3, Claude makes the try repository at T6.

### 2026-12-11

- Done: SPEC.md v0.1 and this handover written, with `phase-docs`.
- Notes: the phase waits for the SPEC's review (the `phase-spec` gate is on).
