# phase-kit: guide for Claude Code

This repository is a Claude Code plugin marketplace. It holds the core plugin, `plugins/phase-kit/`: a phased, spec-driven way to build projects with Claude, for any stack. Stack kits will live beside it, in `plugins/<stack>-kit/`. README.md says how the kit is installed and used.

**Status:** 0.1.0 released on 2026-12-07. 0.2.0, from the first feedback round, is planned in six phases (plan v0.1, for review). The phases' status is in plan §5.1.

## Process

- **Kit:** phase-kit, contract 1. The kit is built with itself (specification `KD-1`): the CONTRACT.md in `plugins/phase-kit/` defines this repository's documents too.
- **Review gates:** all
- **Kit feedback:** off. This repository is the kit: a problem found in it while working here goes straight into the feedback register, `docs/FEEDBACK.md`, as the next `FB-n`, from `phase-kit`.
- **This file's budget:** 12 KB. It is loaded in every session, so it holds only what every session needs; a lesson for one layer or a few phases goes into a project skill in `.claude/skills/`.
- **Documents:** `docs/SPECIFICATION.md` (what the kit does; requirements `XX-n`, questions `Qn`), `docs/FEEDBACK.md` (every problem projects found, triaged as `FB-n`), `docs/IMPLEMENTATION_PLAN.md` once written (how; decisions `D-n`, phases `PN` and their status in §5.1, pending wiring `W-n`), and one folder per phase, `docs/phases/PN-<name>/`, with its `SPEC.md` and `HANDOVER.md`.
- **Working on a phase:** read only its HANDOVER.md and SPEC.md (skill `phase-kit:phase-start`). Each HANDOVER.md starts with a prompt that starts or continues the phase.
- **Precedence:** specification, then plan, then phase SPEC. Fix the higher document first, then let the change flow down.

## Skills

The installed kit's skills drive the work here, as `phase-kit:<name>`: `project-init`, `doc-review`, `plan-draft`, `phase-docs`, `phase-start`, `handover`, `phase-close`, `deliberate-bugs`, `release`. To run the version in this repository instead, start Claude Code with `claude --plugin-dir ./plugins/phase-kit`: do so to try a skill a phase has changed.

This project's own skills, in `.claude/skills/` (plan §7):

- None yet.

## Commands

On Windows, `python` instead of `python3`.

| Task | Command |
|---|---|
| Check the kit's templates against the contract | `python3 -I plugins/phase-kit/scripts/check_docs.py --templates` |
| Check this repository's documents | `python3 -I plugins/phase-kit/scripts/check_docs.py` |
| Validate the marketplace and the plugin | `claude plugin validate .` and `claude plugin validate ./plugins/phase-kit` |
| Look for positional parameters in skills | `grep -n '\$[0-9]' plugins/phase-kit/skills/*/SKILL.md`, which must print nothing |
| Load the kit being built, for one session | `claude --plugin-dir ./plugins/phase-kit` |

## Checks

What the `handover` skill runs at the end of a session, in this order.

1. Both checks with `check_docs.py`: the templates, then this repository's documents.
2. Both plugin validations.
3. The search for positional parameters in skills.
4. When a script changed: its tests, once `NF-4` adds them. Until then, the change is tried by hand on Linux, and on Windows from Git Bash and from PowerShell (`NF-1`), and the handover says where each ran.

## Phase rules

Rules `phase-docs` applies when it writes a phase's SPEC.md, on top of the kit's.

- **Each phase names the feedback items it settles** (`FB-n`) in SPEC §2, next to the requirements. `phase-close` sets their Release in `docs/FEEDBACK.md`.
- **Contract first.** A phase that changes a section, an ID, a status or a gate changes CONTRACT.md first, then the templates, the skills that cite it and `check_docs.py`, all in the same phase.
- **A changed skill is tried** in a session that loads the kit being built, on a scratch project made from the templates, and the handover says what was tried.
- **Where a piece belongs** is decided by specification §4.3: the core kit names no stack.

## Code structure

- `.claude-plugin/marketplace.json`: the marketplace, listing its plugins.
- `plugins/phase-kit/.claude-plugin/plugin.json`: the plugin's name, version and repository.
- `plugins/phase-kit/CONTRACT.md`: the single source of a project's document structure, IDs, statuses, review gates, git rules and where lessons go. Its fenced `headings`, `header`, `columns` and `gates` blocks are read by `check_docs.py`.
- `plugins/phase-kit/templates/`: a project's documents. `PROJECT_CLAUDE.md` is the template of a project's CLAUDE.md; it isn't named CLAUDE.md, so Claude Code doesn't load it as instructions here.
- `plugins/phase-kit/skills/<name>/SKILL.md`: the kit's skills, invoked in projects as `phase-kit:<name>`.
- `plugins/phase-kit/scripts/`: `check_docs.py`, `deliberate_bugs.py` and `wait_ci.sh`.
- `docs/`: this repository's own documents (Process above).

## Conventions

- **Keep the contract, templates, skills and checker in step:** see the "Contract first" phase rule.
- **Versions:** the contract's version, at the top of CONTRACT.md, changes only when existing projects' documents would have to change to keep working with the skills. The plugin's version follows semantic versioning (Release below).
- **Skills cite their files with `${CLAUDE_PLUGIN_ROOT}`,** which Claude Code substitutes when it loads a skill. CONTRACT.md and the templates are read as plain files, so they don't use it.
- **No dollar sign followed by a digit in a SKILL.md:** a skill's text has its positional parameters replaced with the words it was invoked with. Shell code that needs them goes in `scripts/`.
- **Scripts** need Python 3.9 or later and its standard library only. They run as `python -I` on Windows and `python3 -I` elsewhere; paths from `${CLAUDE_PLUGIN_ROOT}` use forward slashes on Windows.
- **Windows first:** Daniel works on Windows with Git Bash and PowerShell. A script that starts another program finds it explicitly, never by a bare name Windows may resolve to something else.
- **Plain, short sentences,** British spelling, as in the documents the kit produces.

## Release

How a release of the kit is made, for the `release` skill.

- **Version:** `version` in `plugins/phase-kit/.claude-plugin/plugin.json`, raised on the release's last phase branch, with the release's entry in CHANGELOG.md.
- **Build:** none: the release is the tagged commit on `main`.
- **Checks:** every check in Checks above, on `main`.
- **Tag:** `vX.Y.Z` on `main`, and a GitHub release whose notes are the CHANGELOG entry. Cloud sessions can't push tags: Daniel pushes the tag from his PC.
- **Install or upgrade check:** in VS Code, `/plugins`, refresh the `phase-kit` marketplace, update the plugin, then in a new session type `/phase-kit` and see the skills listed.

## Environment

- **Daniel's PC:** Windows 11, VS Code with Claude Code, PowerShell 7 and Git Bash. Python is `python`; `python3` can be a Store shortcut there.
- **Cloud sessions:** Linux, with Python as `python3` and the `claude` CLI. They can push branches to this repository, but not tags.
- **GitHub CLI:** `gh`, signed in as davamix on the PC.

## Git

- The repository is public: https://github.com/davamix/phase-kit. Never commit personal data or secrets; examples use invented data.
- `main` always passes the Checks. Each phase is built on `phase/pN-<name>` and merged through a pull request.
- Specification, plan and phase SPEC versions, the feedback register, phase status changes and the pending-wiring register go straight to `main`. HANDOVER.md updates go on the phase branch.
- Tag and release only with Daniel's go-ahead.
