# <Project>: guide for Claude Code

<One paragraph: what the project is, who uses it and where it runs.>

**Status:** No release yet: <X.Y.Z> is being built. The phases' status is in plan §5.1.

## Process

- **Kit:** phase-kit, contract 2. Its CONTRACT.md defines the documents, IDs, statuses, git rules and review gates.
- **Review gates:** all
- **Kit feedback:** on. When phase-kit itself (a skill, a template, its contract or a script) is wrong, unclear or missing something, add an item to `docs/PHASE_KIT_FEEDBACK.md` at once, as that file says. `phase-close` reviews it.
- **This file's budget:** 12 KB. It is loaded in every session, so it holds only what every session needs; a lesson for one layer or a few phases goes into a project skill in `.claude/skills/`.
- **Documents:** `docs/SPECIFICATION.md` (what; requirements `XX-n`, questions `Qn`), `docs/IMPLEMENTATION_PLAN.md` (how; decisions `D-n`, phases `PN` and their status in §5.1, pending wiring `W-n`), and one folder per phase, `docs/phases/PN-<name>/`, with its `SPEC.md` and `HANDOVER.md`.
- **Working on a phase:** read only its HANDOVER.md and SPEC.md (skill `phase-kit:phase-start`). Each HANDOVER.md starts with a prompt that starts or continues the phase.
- **Precedence:** specification, then plan, then phase SPEC. Fix the higher document first, then let the change flow down.

## Skills

The kit's skills, as `phase-kit:<name>`: `project-init`, `doc-review`, `plan-draft`, `phase-docs`, `phase-start`, `handover`, `phase-close`, `deliberate-bugs`, `release`.

This project's own skills, in `.claude/skills/` (plan §7):

- None yet.

## Commands

Filled in by P1. They run from the repository's root, unless their row names another folder.

| Task | Command |
|---|---|
| Run the tests for deliberate bugs | <the test command, filtered to one module or class; for a runner whose console `deliberate_bugs.py` doesn't read, the option that writes JUnit XML or TRX, with `--results '<where the reports go>'`> |

## Checks

What the `handover` skill runs at the end of a session, in this order, and when. Filled in by P1.

1. 

## Phase rules

Rules `phase-docs` applies when it writes a phase's SPEC.md, on top of the kit's: which device a check counts on, what must be measured before a design relies on it, how a screen's layout is checked.

- None yet.

## Code structure

Filled in by P1, then kept current by each phase: the modules and packages, and where things live, one line each. The detail is in the phases' SPEC.md.

## Conventions

The rules every change follows: style, user-facing text, time, logging, tests. Filled in by P1.

## Release

How a release is built and checked, for the `release` skill. Filled in by the first release's last phase.

- **Version:** where it is set, and how it is raised.
- **Build:** the command, and the artifact it makes.
- **Checks:** what proves the artifact is right (signature, contents, size).
- **Install or upgrade check:** how the release is tried over the previous one.

## Environment

- **OS and shell:** 
- **Python:** `python3` (the kit's scripts need Python 3.9 or later)
- **GitHub CLI:** 
- **Tools:** SDKs and tools, with their paths when they aren't on PATH.

## Git

- The repository is <public / private / local for now: the user decides when to create it, before P1 starts, and whether it is public>.
- `main` always builds. Each phase is built on `phase/pN-<name>` and merged through a pull request with green CI.
- Specification, plan and phase SPEC versions, phase status changes and the pending-wiring register go straight to `main`. HANDOVER.md updates go on the phase branch.
- Never commit personal data or secrets (names, addresses, device serial numbers, keys, passwords, local configuration), in this file or any other. Secrets go in <the stack's own file for them, such as `.env`: P1 says which>, and personal data that the project needs in a file of its own, created when the user asks. Git ignores both. Examples and test data use specification §4.4.
- Tag and release only with the user's go-ahead.
