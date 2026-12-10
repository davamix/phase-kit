# P1 — Test harness: Handover

| | |
|---|---|
| **Status** | In progress |
| **Spec** | [SPEC.md](SPEC.md), version v0.4 |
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

SPEC.md v0.4 is Ready, with no open question. T1 to T7 are done: `tests/sample_project.py` builds Plant Water from the kit's templates, and it passes `check_docs.py` with no error and no warning, with LF and with CRLF; `--list-assumed` lists its four items. `tests/test_check_docs.py` has 21 tests, all of SPEC.md §4.3.2, and they pass on Windows from Git Bash in about 3 seconds. `tests/test_deliberate_bugs.py` has 9 tests, all of SPEC.md §4.3.3. On Windows, from Git Bash and from PowerShell, 28 tests pass and the 2 that need the test command to run fail as expected (`W-1`). With a scratch copy of `deliberate_bugs.py` that starts `C:/Program Files/Git/bin/bash.exe`, all 9 pass on Windows, those 2 included. Every new test passed on its first run: T8 shows each can fail.

CI (`.github/workflows/ci.yml`) runs on the draft pull request [#1](https://github.com/davamix/phase-kit/pull/1). Its first run, 48635632113 on commit `2cc90e6`, passed in all six jobs: on Ubuntu 24.04 with Python 3.9.25 and on Ubuntu 26.04 with 3.15.2, 30 tests pass; on Windows, in Git Bash (`C:\Program Files\Git\bin\bash.EXE`) and in PowerShell 7, with 3.9.13 and 3.15.2, 28 pass and 2 fail as expected (`W-1`). The search for positional parameters ran in the four Bash jobs. After T6, the line-endings test passes in all six, so the Windows checkouts keep LF despite `core.autocrlf` (`NF-8`).

`try-kit` (`SK-1`) is in `.claude/skills/`, and CLAUDE.md has its Skills, Commands, Checks, Code structure and Environment lines; it is 9.3 KB of its 12 KB.

T1(a)'s measurements come from a probe workflow on the runners, run 48626831290 on 2026-12-10, whose branch is deleted, and from the same probe on Daniel's PC:

- **A bare `bash` on Windows:** `windows-latest`, Windows Server 2025 (image `win25-vs2026`), has WSL's launcher at `C:\Windows\System32\bash.exe`, with no Linux distribution installed. From Python, a bare `bash` starts that launcher under Git Bash and under PowerShell alike, since Windows looks in System32 before PATH. It prints "Windows Subsystem for Linux has no installed distributions." and exits 1. On Daniel's PC, from Git Bash, the same: WSL's launcher, exit 1, even though `shutil.which("bash")` names Git's. So `W-1`'s marks are needed (P1-D5).
- **Python:** `setup-python` downloads 3.9.13 on Windows. `ubuntu-latest` is now Ubuntu 26.04 (image `ubuntu26`): it has no 3.9, and its oldest is 3.10, while Ubuntu 24.04 still has 3.9.25. The latest 3.x is 3.15.2. Hence SPEC v0.3 (Q3, P1-D6).
- **For P2 (D-3):** `git --exec-path` is `C:/Program Files/Git/ucrt64/libexec/git-core` on the runners and `C:/Program Files/Git/mingw64/libexec/git-core` on Daniel's PC. On both, Git Bash is `C:/Program Files/Git/bin/bash.exe`, three folders above it.
- **For T6:** `core.autocrlf` is `true` in Git's system config on the Windows runners and on Daniel's PC, so their checkouts had CRLF line endings. T6's `.gitattributes` overrides it.

T1(b), with Daniel in VS Code (extension 2.1.341) on 2026-12-10, answered Q2: SPEC.md §9.1 has the method, and P1-D7 the reason. What it left on Daniel's PC:

- `F:\Development\phase-kit-dev`: the `phase-kit-dev` marketplace, whose `plugins\phase-kit` is a junction to `F:\Development\phase-kit\plugins\phase-kit`. Remove the junction with `cmd /c rmdir` before deleting the folder.
- In the user settings: `phase-kit@phase-kit` enabled, as before, and `phase-kit@phase-kit-dev` installed but disabled.
- `F:\Development\phase-kit-try`: an empty git repository whose `.claude/settings.local.json` loads the kit being built and turns 0.1.0 off. T7's `try-kit` can build its sample project elsewhere and switch it the same way.
- Seen there: `/phase-kit` lists the nine skills, `/plugins` shows `phase-kit-dev` enabled and `phase-kit` disabled, and a change to a skill's description in the checkout reached a new session and `/reload-plugins`. VS Code's suggestion menu kept the old description: only the session reads the folder live. This is the user's manual check of SPEC §6.2.
- For P3: a session in another worktree loads the kit of the working copy the junction points to.

## Next steps

1. T8: deliberate bugs on `check_docs.py` and `deliberate_bugs.py`, with the kit's runner, to show that each new test can fail (SPEC.md §6.2, `TE-1`). Record the bugs and the tests that caught them here.
2. Then the `handover` skill: the done criteria, the pull request's description, and #1 out of draft.
3. At `phase-close`: plan §7's `SK-1` becomes done.

## Tasks

The task IDs come from SPEC.md §7.

| Task | Status | Notes |
|---|---|---|
| T1 | Done | (a) on the runners, (b) with Daniel: see Current state. |
| T2 | Done | The builder fills each template's header rows and the tables under given headings, and stops with `TemplateChanged` when a template no longer has them. |
| T3 | Done | 21 tests: the templates and the sample project pass, with LF and CRLF; `--list-assumed`; each of the 17 errors and warnings, with its exit code. |
| T4 | Done | 9 tests. The mark `needs_the_test_command` is on the 2 whose result needs the command to run: caught, and not caught. The others don't start it, or check only the restore, which works either way. |
| T5 | Done | Six jobs pass on [#1](https://github.com/davamix/phase-kit/pull/1), a draft until the phase is done. |
| T6 | Done | `* text=auto eol=lf`. The renormalisation changed nothing: all 38 tracked files were already LF in git; only working copies made with `core.autocrlf` had CRLF. The new test failed on Daniel's CRLF working copy, listing the 29 files, and passes once it was refreshed with `git rm -r --cached .` and `git reset --hard`, on a clean tree. |
| T7 | Done | Tried as its steps say, on 2026-12-10: see the session log. |
| T8 | To do | |

## Decisions and deviations

Anything decided during implementation that SPEC.md doesn't say, or that changes it. A change to a requirement goes into SPEC.md, the plan or the specification first. Review: `—` when the decision settles a point SPEC.md left open; `To review` when it was taken with a review gate off, or the user should see it; `Agreed` once they have.

| ID | Date | Decision | Reason | Review |
|---|---|---|---|---|
| P1-D5 | 2026-12-10 | `W-1`'s marks are needed: the `deliberate_bugs.py` tests whose result depends on the test command running are marked as expected to fail on Windows. | T1(a): from Python, a bare `bash` is WSL's launcher on the Windows runners, from both shells, and on Daniel's PC. | — |
| P1-D6 | 2026-12-10 | The Linux 3.9 job runs on `ubuntu-24.04`, and CI uses `checkout@v7` and `setup-python@v7`: SPEC v0.3, Q3. | T1(a): Ubuntu 26.04 has no Python 3.9; v4 and v5 target the deprecated Node 20. | Agreed |
| P1-D7 | 2026-12-10 | The kit being built is loaded through a second marketplace, `phase-kit-dev`, whose plugin is a junction to the checkout, and is switched on per project with the CLI's `--scope local` (SPEC v0.4, Q2). | One user can't register two marketplaces with the same name, so the checkout's own `phase-kit` marketplace would replace the installed one for every project. The extension has no per-folder plugin setting, and its `/plugins` dialog changes the user scope only. | — |

## Known issues

- `deliberate_bugs.py` starts a bare `bash`, which on Daniel's PC and on GitHub's Windows runners is WSL's launcher (`FB-1`, measured in T1). P2 fixes it; until then its tests carry `W-1`'s marks on Windows (P1-D5).

## Pending wiring

Connections to other phases left for later. ID `—` until `phase-close` registers the item in plan §5.4. For: the phase that completes it, or `—` if not chosen yet.

| ID | What | For |
|---|---|---|
| W-1 | T1 found that a bare `bash` isn't Git Bash on GitHub's Windows runners, so the `deliberate_bugs.py` tests that need the test command to run are marked as expected to fail on Windows (P1-D5). P2 removes the marks. | P2 |

## How to verify

- The sample project: `python3 -I tests/sample_project.py <folder>`, then `python3 -I plugins/phase-kit/scripts/check_docs.py --root <folder>` (`python` on Windows): no error, no warning.
- The tests: `python3 -I -m unittest discover -s tests -v` from the repository's root.

## Session log

Newest first.

### 2026-12-10, implementation

- Done: the SPEC's review (v0.2, `FB-25` registered and accepted as `TE-11`), T1 to T7. SPEC v0.3 (Q3) and v0.4 (Q2) came from T1.
- Tried, `try-kit` (`SK-1`), following its steps in this session: the sample project built in the session's scratchpad; `check_docs.py` from the checkout on it, with no error and no warning; `claude --plugin-dir <checkout>/plugins/phase-kit` in it, with a temporary marker in `phase-docs`'s description, reverted afterwards: the session got the checkout's description, and without the option the installed 0.1.0's; the scratch folder deleted. The VS Code way was tried in T1(b). `claude -p` in this repository gets `try-kit`'s description, so its frontmatter parses.
- Tests run: on Windows from Git Bash and from PowerShell, and in CI on Ubuntu and on Windows in both shells.

### 2026-12-10

- Done: SPEC.md v0.1 and this handover written, with `phase-docs`.
- Notes: the phase waits for the SPEC's review (the `phase-spec` gate is on).
