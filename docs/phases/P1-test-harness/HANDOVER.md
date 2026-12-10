# P1 — Test harness: Handover

| | |
|---|---|
| **Status** | In progress |
| **Spec** | [SPEC.md](SPEC.md), version v0.3 |
| **Branch** | `phase/p1-test-harness` |
| **Last session** | 2026-12-10 |

This document tracks the phase as it's built. Update it at the end of every session, so the next one can continue from here.

## Prompt to start or continue

Paste this prompt into a new Claude Code session to start or continue the phase. When the phase is done, replace it with "Phase done: no prompt needed."

```text
Start or continue phase P1 (Test harness) of phase-kit.

1. Use the phase-kit:phase-start skill for P1. Read only docs/phases/P1-test-harness/HANDOVER.md and SPEC.md; they contain everything needed.
2. Carry on from "Next steps" in the handover. Work through the tasks in SPEC.md §7 in order, on branch phase/p1-test-harness. Commit after each task, once the checks pass.
3. Follow SPEC.md. If something in it is wrong or unclear, follow the review gates in CLAUDE.md: if the deviation gate is on, stop and ask me before changing course. Record every decision or deviation in the handover.
4. T1(a) needs a throwaway workflow on a probe branch: delete the branch once its runs are read. T1(b) needs me on my Windows PC, in VS Code: give me the steps to try, one at a time. Until P3, the installed phase-kit 0.1.0 drives the work.
5. Before the session ends, or once all tasks are done, use the phase-kit:handover skill. When the done criteria pass, it opens the pull request; if the pr gate is on, wait for me to merge it.
```

## Current state

SPEC.md v0.3 is Ready. T1(a) is done; T1(b) is in progress with Daniel. Nothing else is built yet.

T1(a)'s measurements come from a probe workflow on the runners, run 48626831290 on 2026-12-10, whose branch is deleted, and from the same probe on Daniel's PC:

- **A bare `bash` on Windows:** `windows-latest`, Windows Server 2025 (image `win25-vs2026`), has WSL's launcher at `C:\Windows\System32\bash.exe`, with no Linux distribution installed. From Python, a bare `bash` starts that launcher under Git Bash and under PowerShell alike, since Windows looks in System32 before PATH. It prints "Windows Subsystem for Linux has no installed distributions." and exits 1. On Daniel's PC, from Git Bash, the same: WSL's launcher, exit 1, even though `shutil.which("bash")` names Git's. So `W-1`'s marks are needed (P1-D5).
- **Python:** `setup-python` downloads 3.9.13 on Windows. `ubuntu-latest` is now Ubuntu 26.04 (image `ubuntu26`): it has no 3.9, and its oldest is 3.10, while Ubuntu 24.04 still has 3.9.25. The latest 3.x is 3.15.2. Hence SPEC v0.3 (Q3, P1-D6).
- **For P2 (D-3):** `git --exec-path` is `C:/Program Files/Git/ucrt64/libexec/git-core` on the runners and `C:/Program Files/Git/mingw64/libexec/git-core` on Daniel's PC. On both, Git Bash is `C:/Program Files/Git/bin/bash.exe`, three folders above it.
- **For T6:** `core.autocrlf` is `true` in Git's system config on the Windows runners and on Daniel's PC, so their checkouts have CRLF line endings today. After T6, Daniel's working copy needs renormalising once.

## Next steps

1. T1(b), with Daniel: how the VS Code extension loads the kit from a checkout (Q2).
2. T2: `tests/support.py` and `tests/sample_project.py`.

## Tasks

The task IDs come from SPEC.md §7.

| Task | Status | Notes |
|---|---|---|
| T1 | In progress | (a) done: see Current state. (b) with Daniel. |
| T2 | To do | |
| T3 | To do | |
| T4 | To do | |
| T5 | To do | |
| T6 | To do | |
| T7 | To do | |
| T8 | To do | |

## Decisions and deviations

Anything decided during implementation that SPEC.md doesn't say, or that changes it. A change to a requirement goes into SPEC.md, the plan or the specification first. Review: `—` when the decision settles a point SPEC.md left open; `To review` when it was taken with a review gate off, or the user should see it; `Agreed` once they have.

| ID | Date | Decision | Reason | Review |
|---|---|---|---|---|
| P1-D5 | 2026-12-10 | `W-1`'s marks are needed: the `deliberate_bugs.py` tests whose result depends on the test command running are marked as expected to fail on Windows. | T1(a): from Python, a bare `bash` is WSL's launcher on the Windows runners, from both shells, and on Daniel's PC. | — |
| P1-D6 | 2026-12-10 | The Linux 3.9 job runs on `ubuntu-24.04`, and CI uses `checkout@v7` and `setup-python@v7`: SPEC v0.3, Q3. | T1(a): Ubuntu 26.04 has no Python 3.9; v4 and v5 target the deprecated Node 20. | Agreed |

## Known issues

- `deliberate_bugs.py` starts a bare `bash`, which on Daniel's PC and on GitHub's Windows runners is WSL's launcher (`FB-1`, measured in T1). P2 fixes it; until then its tests carry `W-1`'s marks on Windows (P1-D5).

## Pending wiring

Connections to other phases left for later. ID `—` until `phase-close` registers the item in plan §5.4. For: the phase that completes it, or `—` if not chosen yet.

| ID | What | For |
|---|---|---|
| W-1 | T1 found that a bare `bash` isn't Git Bash on GitHub's Windows runners, so the `deliberate_bugs.py` tests that need the test command to run are marked as expected to fail on Windows (P1-D5). P2 removes the marks. | P2 |

## How to verify

Nothing to verify yet. Once T2 is done: `python3 -I -m unittest discover -s tests -v` from the repository's root (`python` on Windows).

## Session log

Newest first.

### 2026-12-10

- Done: SPEC.md v0.1 and this handover written, with `phase-docs`.
- Notes: the phase waits for the SPEC's review (the `phase-spec` gate is on).
