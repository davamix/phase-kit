# Changelog

## 0.1.0 — 2026-12-07

First version, for testing on a new project. Contract version 1.

- **CONTRACT.md:** the documents, their required sections, IDs, statuses, git rules, lifecycle and releases in one place, generalised from workout-timer and pills-reminder.
- **Review gates** (`spec`, `plan`, `phase-spec`, `deviation`, `pr`, `skills`), set in CLAUDE.md and changeable per session. With a gate off, Claude takes its draft assumption and marks it `Assumed` or `To review`; `doc-review` lists them for a later review.
- **CLAUDE.md budget** (12 KB): CLAUDE.md holds only what every session needs; lessons for one layer or a few phases go into project skills. `check_docs.py` warns above the budget, and `phase-close` proposes what to move.
- **Pending-wiring register,** plan §5.4: `phase-close` registers each phase's items as `W-n` and marks those it completes, and `phase-docs` reads the register instead of every handover.
- **`check_docs.py`:** checks a project, or the kit's templates, against the contract, and lists what was assumed.
- **Skills:** `project-init` and `plan-draft` (new); `doc-review`, `phase-docs`, `phase-start`, `handover`, `phase-close`, `deliberate-bugs` and `release`, generalised from pills-reminder. `deliberate-bugs` now runs any test command, reading JUnit XML or TRX reports, and keeps a file's line endings. `phase-close` sorts lessons by who needs them, and proposes kit feedback as GitHub issues.
- **Templates:** specification, plan, phase SPEC, HANDOVER, ACCEPTANCE, CLAUDE.md and a brief.
