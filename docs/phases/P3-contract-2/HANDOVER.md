# P3 — Contract 2: Handover

| | |
|---|---|
| **Status** | In progress: T1, measuring how this branch's kit loads in VS Code |
| **Spec** | [SPEC.md](SPEC.md), version v0.2 |
| **Branch** | `phase/p3-contract-2` |
| **Last session** | 2026-12-11 |

This document tracks the phase as it's built. Update it at the end of every session, so the next one can continue from here.

## Prompt to start or continue

Paste this prompt into a new Claude Code session to start or continue the phase. When the phase is done, replace it with "Phase done: no prompt needed."

```text
Start or continue phase P3 (Contract 2) of phase-kit.

1. Use the phase-kit:phase-start skill for P3. Read only docs/phases/P3-contract-2/HANDOVER.md and SPEC.md; they contain everything needed.
2. Carry on from "Next steps" in the handover. Work through the tasks in SPEC.md §7 in order, on branch phase/p3-contract-2. Commit after each task, once the checks pass; T3 and T4 are pushed together (P3-D5).
3. Follow SPEC.md. If something in it is wrong or unclear, follow the review gates in CLAUDE.md: with the deviation gate on, stop and ask me before changing course. Record every decision or deviation in the handover.
4. Notes for this phase:
   - P3 runs beside P2 (plan PQ-3). P3 is built in the main checkout, F:\Development\phase-kit, on its branch; from T1 on, that folder is switched to the phase-kit-dev marketplace, so the junction serves this branch's kit (SPEC Q1). P2 works in its own worktree. Documents for main go through a temporary worktree on origin/main.
   - Since T1, sessions in the main checkout load this branch's kit through the phase-kit-dev junction, not the installed one. Its skills are 0.1.0's until this phase changes them; from T3 on, the branch is on contract 2, where the installed kit would stop.
   - Moving this repository to contract 2 (T4) needs my go-ahead, and my agreement to P1's "For later phases" rows.
   - Deliberate bugs on check_docs.py: the kit-bugs skill, as it is on this branch (until P2 is merged, with its unittest wrapper and, on Windows, a runner that starts Git Bash).
   - The pull request is a draft from T1. The handover skill would create a second one (FB-27): at its pull request step, update the draft with `gh pr edit --body-file` and `gh pr ready` instead (P3-D6).
5. Before the session ends, or once all tasks are done, use the phase-kit:handover skill. When the done criteria pass, it opens the pull request; with the pr gate on, wait for me to merge it.
```

## Current state

Started on 2026-12-11, in the main checkout, on `phase/p3-contract-2` (SPEC Q1). SPEC.md v0.2 is `Ready`.

- **T3 is committed, not pushed (P3-D5):** CONTRACT.md is contract 2, with "For later phases" and §12, "Contract versions"; the templates follow it; `check_docs.py` names an older project's version and §12, asks for a kit update on a newer one, and checks the new section's For column. The tests: 38, all passing, apart from the 2 marked for `W-1`, which fail as expected on Windows. This repository's own check fails by design until T4 moves it: 5 errors, the version in CLAUDE.md and the plan, and the section missing in three handovers.
- **T2 is done:** `check_docs.py` warns about a question still open in the SPEC of a `Done` phase (`CT-8`).
- **T1 is done:** the main checkout's folder is switched to `phase-kit-dev`, and sessions there, in VS Code and in the CLI, load this branch's working copy of the kit. Its skills are still 0.1.0's, and the repository follows contract 1, until T3.
- **Draft pull request:** [#2](https://github.com/davamix/phase-kit/pull/2) is open, so CI runs on every push (P3-D6). Its six jobs passed on `a99cc10`.

## Next steps

1. T4: the contract check in the six skills (SPEC §4.2, Q3). Then, in a new session in this folder, which loads this branch's kit, run one of those skills: it stops on the contract-1 repository and offers the move. With Daniel's go-ahead, and his agreement to P1's rows (SPEC §4.3.5), move the repository as CONTRACT.md §12 says. Once every check passes, push T3 and T4 together.

## Tasks

The task IDs come from SPEC.md §7.

| Task | Status | Notes |
|---|---|---|
| T1 | Done | VS Code and the CLI, in the main checkout switched to `phase-kit-dev`, load this branch's kit (session log). Draft pull request [#2](https://github.com/davamix/phase-kit/pull/2). |
| T2 | Done | `check_docs.py` warns for each question still open in a `Done` phase's SPEC (`CT-8`); 2 new tests. Their deliberate bugs come in T7. |
| T3 | Done | Contract 2: CONTRACT.md, the templates, `check_docs.py`'s version messages and For check, the sample project; 6 new or changed tests. Committed, not pushed: this repository's own check fails until T4 (P3-D5). |
| T4 | To do | |
| T5 | To do | |
| T6 | To do | |
| T7 | To do | |

## Decisions and deviations

Anything decided during implementation that SPEC.md doesn't say, or that changes it. A change to a requirement goes into SPEC.md, the plan or the specification first. Review: `—` when the decision settles a point SPEC.md left open; `To review` when it was taken with a review gate off, or the user should see it; `Agreed` once they have.

| ID | Date | Decision | Reason | Review |
|---|---|---|---|---|

## Known issues

- Between T3 and T4, the repository's own check fails by design: CONTRACT.md says 2, and the documents still say 1 (P3-D5).

## Pending wiring

Connections to other phases left for later. ID `—` until `phase-close` registers the item in plan §5.4. For: the phase that completes it, or `—` if not chosen yet.

| ID | What | For |
|---|---|---|

## How to verify

- The tests: `python -I -m unittest discover -s tests -v` from the repository's root (`python3` on Linux).
- The documents and the templates: `python -I plugins/phase-kit/scripts/check_docs.py`, and the same with `--templates`.

## Session log

Newest first.

### 2026-12-11, T3

- CONTRACT.md, contract 2:
  - the version line, and the top paragraph: an older project moves as §12 says, with the user's go-ahead; a newer one needs a newer kit;
  - §1's "Self-contained phases": lessons come from each `Done` phase's "For later phases";
  - §2: the handover's heading and columns block, `For later phases | For | What | Where`;
  - §7: what `handover` and `phase-close` do with the section and with answered questions;
  - §9: the destination "a later phase", and a paragraph on the section, which holds knowledge, not work;
  - §12, "Contract versions": the table of versions, what a skill does with an older project, and the four steps from 1 to 2 (Q2: a `contract-2` branch and a pull request).
- Templates: the HANDOVER's section, between "Pending wiring" and "How to verify"; contract 2 in the CLAUDE.md template's Kit line and in the plan template's Kit row and §6.
- `check_docs.py`: an older contract gives "follows contract 1, but this kit is contract 2: with the user's go-ahead, move the project as CONTRACT.md §12 says. Don't change the number by hand."; a newer one gives "…: update the kit." Every other check still runs (P3-D2). Each For in "For later phases" must be `Any` or phases of plan §5.1; empty rows and an empty table pass (P3-D3).
- `sample_project.py`: P1's section gets one row, for P2; P2's stays empty.
- Tests: run before the checker changed, the 4 for its new messages failed: older contract, newer contract, a For that isn't a phase, a For left empty. Passing from the start: a handover without the section (the contract's blocks find it), and rows for `P2, P3` and `Any`.
- The tests: 38 run on Windows, from Git Bash and from PowerShell. All pass, apart from the 2 marked for `W-1`. The templates pass `--templates`. This repository's own check gives the 5 errors the move fixes, as P3-D5 expects.

### 2026-12-11, T2

- `check_docs.py`: `check_phase_spec` takes the plan's phases, and warns for each row of "9. Open questions" in the SPEC of a phase whose status is `Done`: "Q2 is still open, but P1 is Done: answer it, and move it to §9.1" (`CT-8`).
- Tests, in `test_check_docs.py`: an open question in P1, `Done` in the sample plan, gives the warning, with exit 0; the same in P2, `In progress`, gives nothing. Run before the change, the first failed and the second passed.
- The tests: 33 run on Windows, from Git Bash and from PowerShell, Python 3.12.8. All pass, apart from the 2 marked for `W-1`, which fail as expected.

### 2026-12-11, T1

- Started with `phase-start`, in the main checkout (SPEC Q1): P3 `In progress` on `main` (`7ea77f9`), then the branch and this handover's status.
- T1, the measurement, with Daniel:
  - The `phase-kit-dev` marketplace was still registered, but its junction, `F:\Development\phase-kit-dev\plugins\phase-kit`, was gone: the `plugins` folder was empty. With Daniel's go-ahead it was recreated with `cmd /c mklink /J`, to this checkout's `plugins\phase-kit`.
  - The main checkout's folder was switched with `claude plugin enable phase-kit@phase-kit-dev --scope local` and `claude plugin disable phase-kit@phase-kit --scope local`, which wrote its gitignored `.claude/settings.local.json`. `claude plugin list` there shows the installed kit disabled, and `phase-kit-dev` enabled by the project's local settings.
  - A temporary marker, "Branchprobe.", at the start of `phase-docs`' description, uncommitted on this branch. Asked to quote that description (`try-kit`'s check, CLI 2.1.340): a `claude -p` session in the main checkout gave "Branchprobe. Write the SPEC.md and HANDOVER.md of a"; one in a folder that isn't switched gave the installed 0.1.0's text. Daniel's new VS Code session in the main checkout gave "Branchprobe. Write the SPEC.md and HANDOVER.md of a" too.
  - The marker was removed with `git restore`.
- Draft pull request [#2](https://github.com/davamix/phase-kit/pull/2) opened, with links in full (`WF-9`). CI's six jobs passed on `a99cc10`.
- What the session left on Daniel's PC, on purpose: the junction, recreated, and the main checkout switched to `phase-kit-dev` for the rest of the phase and after (plan §6.1). A scratch folder for the control session, in the session's scratchpad.

### 2026-12-11

- Done: SPEC.md v0.1 and this handover written, with `phase-docs`, after P2's SPEC was agreed. Then the SPEC's review: Q1 to Q3 answered as drafted, recorded in plan v0.6, SPEC v0.2 `Ready`.
- Notes: Daniel starts P2 and P3 when he chooses; neither is started yet.
