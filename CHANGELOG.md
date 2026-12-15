# Changelog

## 0.2.0 — 2026-12-15

The first feedback round: the 24 problems that the first project built with the kit found, and 16 more found while building this release. Contract version 2.

- **Contract 2:** each HANDOVER.md has a "For later phases" section, which `handover` and `phase-close` fill and `phase-docs` reads. A project on contract 1 is offered the move, as CONTRACT.md §12 says, and moved only with your go-ahead, after you have seen what goes into the section.
- **Deliberate bugs on Windows, with results to trust:** the runner finds Git Bash (or the Bash that `PHASE_KIT_BASH` names), runs the command once before any bug, counts only the reports of each bug's own run, shows the first line of each failure, tells a file that didn't load from a failing test, reads `unittest`, keeps accented letters on Windows, and exits 0 only if every bug was caught. `--by-exit-code` is for checks without tests, such as a type check.
- **`wait_ci.py`** replaces `wait_ci.sh`: no shell needed, with `--interval` and `--timeout`.
- **`check_docs.py`** warns about a question left open in a `Done` phase, names the way to move an older project, checks CLAUDE.md's `Kit feedback` line, and reads a table row with a backslash in code.
- **Phases:** each manual check says who makes it and when, and `handover` waits for yours. Pull requests have full links and one CI run, and can open early as a draft. A SPEC agreed without changes keeps its version, and "agreed, start it" is one commit.
- **Review gates:** CONTRACT.md §5 and the README list every stop of each gate, the one before the next phase's documents included. What Claude decides with a gate off can always be found: the plan's and a SPEC's decisions start with `Assumed:`, and `check_docs.py --list-assumed` lists them with the rest.
- **Phases in parallel:** CONTRACT.md §6 says what to do when a push to `main` is refused, and when another worktree has `main`.
- **Releases:** a release's last phase ends with its merge, then `release`, then `phase-close`. That phase's SPEC lists every requirement of the release, with what shows it. `release` handles a project with no build, a file whose name must not change, and a change you ask for on seeing the notes, and it records the checks made after publishing.
- **Starting a project:** one question about the repository, never the kit's own; a README with no status to go out of date; a `.gitattributes`; a status line in CLAUDE.md that names releases, not documents. Notes about one machine are proposed for `~/.claude/CLAUDE.md`.
- **Kit feedback:** a project can keep a file of what it finds wrong with the kit, on by default. `phase-close` offers to file its items as issues, only with your go-ahead.
- **The kit's repository** is built with the kit: a specification, a plan, a feedback register, and tests run in CI on Linux and Windows.

## 0.1.0 — 2026-12-07

First version, for testing on a new project. Contract version 1.

- **CONTRACT.md:** the documents, their required sections, IDs, statuses, git rules, lifecycle and releases in one place, generalised from workout-timer and pills-reminder.
- **Review gates** (`spec`, `plan`, `phase-spec`, `deviation`, `pr`, `skills`), set in CLAUDE.md and changeable per session. With a gate off, Claude takes its draft assumption and marks it `Assumed` or `To review`; `doc-review` lists them for a later review.
- **CLAUDE.md budget** (12 KB): CLAUDE.md holds only what every session needs; lessons for one layer or a few phases go into project skills. `check_docs.py` warns above the budget, and `phase-close` proposes what to move.
- **Pending-wiring register,** plan §5.4: `phase-close` registers each phase's items as `W-n` and marks those it completes, and `phase-docs` reads the register instead of every handover.
- **`check_docs.py`:** checks a project, or the kit's templates, against the contract, and lists what was assumed.
- **Skills:** `project-init` and `plan-draft` (new); `doc-review`, `phase-docs`, `phase-start`, `handover`, `phase-close`, `deliberate-bugs` and `release`, generalised from pills-reminder. `deliberate-bugs` now runs any test command, reading JUnit XML or TRX reports, and keeps a file's line endings. `phase-close` sorts lessons by who needs them, and proposes kit feedback as GitHub issues.
- **Templates:** specification, plan, phase SPEC, HANDOVER, ACCEPTANCE, CLAUDE.md and a brief.
