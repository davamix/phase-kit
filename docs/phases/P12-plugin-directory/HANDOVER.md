# P12 — Plugin directory: Handover

| | |
|---|---|
| **Status** | Not started |
| **Spec** | [SPEC.md](SPEC.md), version v0.1, a draft that waits for its review |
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
4. SPEC.md is a draft: it waits for my answers to its §9. I work in the developer portal myself: give me each value to enter, and never write my contact address or account details into a file. Don't open the portal before I have agreed the icon (A1).
5. Before the session ends, or once all tasks are done, use the phase-kit:handover skill. When the done criteria pass, it opens the pull request. If the pr gate is on, wait for me to merge it; if it is off, the skill merges it once CI passes. After the merge: the phase-kit:release skill, which waits for my go-ahead, then the submission to the directory (SPEC.md §4.3.8), then phase-kit:phase-close.
```

## Current state

Nothing is built yet. SPEC.md v0.1 is a draft, and waits for Daniel's answers to its [open questions](SPEC.md#9-open-questions). The directory would refuse the plugin today, for its missing licence. With a licence and an icon, its local checks pass, as a throwaway clone showed on 2026-12-24 (SPEC §4.3.1). What the developer portal says about `.gitattributes` and the name isn't known yet: T2 finds out.

## Next steps

1. Daniel answers SPEC.md §9, and `phase-docs` applies the answers. Q1 to Q7 are his to decide; T2 measures Q8 and Q9.
2. Then T1: the licence, the icon and a first README in the plugin's folder.

## Tasks

The task IDs come from SPEC.md §7. Status: `To do`, `In progress`, `Blocked`, `In review` (the last task, while the pull request is open) or `Done`.

| Task | Status | Notes |
|---|---|---|
| T1 | To do | |
| T2 | To do | Needs Daniel, in the portal. |
| T3 | To do | |
| T4 | To do | Follows the answers to Q2 and Q3. |
| T5 | To do | |
| T6 | To do | |
| T7 | To do | |
| T8 | To do | Needs Daniel, in the portal. |
| T9 | To do | |

## Decisions and deviations

Anything decided during implementation that SPEC.md doesn't say, or that changes it. A change to a requirement goes into SPEC.md, the plan or the specification first. Review: `—` when the decision settles a point SPEC.md left open, and it stays `—` after any review; `To review` when it was taken with a review gate off, or the user should see it; `Agreed` once they have, which their merge of the pull request says too. A decision that SPEC.md takes over keeps its row, which names the SPEC version that holds it.

| ID | Date | Decision | Reason | Review |
|---|---|---|---|---|

## Known issues

- The Software Directory Terms haven't been read for this phase: a session couldn't open Anthropic's support site on 2026-12-24. Daniel gave the policy's text, and reads the Terms himself (A6).

## Pending wiring

Connections to other phases left for later. ID: the `W-n` that the plan gave the item from the start, or `—` until `phase-close` registers it in plan §5.4. For: the phase that completes it, or `—` if not chosen yet.

| ID | What | For |
|---|---|---|

## For later phases

What this phase leaves for a later one, and what that phase couldn't learn from the code, the tests, CLAUDE.md or a project skill: a decision, a limit, something left out of scope, a pitfall. `handover` adds items as they come up, `phase-close` completes the section, and `phase-docs` reads it when it writes a later phase's documents. For: the phases it is for when the plan has them (`P4`, or `P4, P5`), or `Any`. What: the knowledge itself, in a sentence or two. Where: the exact place that says more, a file and section, or an ID.

| For | What | Where |
|---|---|---|

## How to verify

- `claude plugin validate ./plugins/phase-kit --profile directory --strict`: refused today, `LICENSE_MISSING`. From T1 on, it passes.
- `python -I .claude/skills/kit-checks/checks.py`: every check of CLAUDE.md.

## Session log

Newest first.

### 2026-12-24

- Done: SPEC.md v0.1 and this handover, after specification v0.27 (`DS-5`) and plan v0.27. The directory's local checks measured on this repository and on a throwaway clone, deleted since (SPEC §4.3.1).
- Notes: the directory's documentation was read on claude.com and code.claude.com. The policy's text came from Daniel. The documentation and the local command differ on one point, whether the repository's README counts for a plugin in a subfolder: P12 gives the plugin its own (P12-D2).
