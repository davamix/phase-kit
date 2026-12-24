# phase-kit: guide for Claude Code

This repository is a Claude Code plugin marketplace. It holds the core plugin, `plugins/phase-kit/`: a phased, spec-driven way to build projects with Claude, for any stack. Stack kits will live beside it, in `plugins/<stack>-kit/`. README.md says how the kit is installed and used.

**Status:** 0.1.0 (2026-12-07), 0.2.0 (2026-12-15), 0.3.0 (2026-12-23) and 0.4.0 (2026-12-24) are released. The next release, if one is being built, and each phase's status are in plan §5.1.

## Process

- **Kit:** phase-kit, contract 2. The kit is built with itself (specification `KD-1`): the CONTRACT.md in `plugins/phase-kit/` defines this repository's documents too.
- **Review gates:** all
- **Kit feedback:** off. This repository is the kit: a problem found in it while working here goes straight into the feedback register, `docs/FEEDBACK.md`, as the next `FB-n`, from `phase-kit`.
- **This file's budget:** 12 KB. It is loaded in every session, so it holds only what every session needs; a lesson for one layer or a few phases goes into a project skill in `.claude/skills/`.
- **Documents:** `docs/SPECIFICATION.md` (what the kit does; requirements `XX-n`, questions `Qn`), `docs/FEEDBACK.md` (every problem projects found, triaged as `FB-n`), `docs/IMPLEMENTATION_PLAN.md` once written (how; decisions `D-n`, phases `PN` and their status in §5.1, pending wiring `W-n`), and one folder per phase, `docs/phases/PN-<name>/`, with its `SPEC.md` and `HANDOVER.md`.
- **Working on a phase:** read only its HANDOVER.md and SPEC.md (skill `phase-kit:phase-start`). Each HANDOVER.md starts with a prompt that starts or continues the phase.
- **Precedence:** specification, then plan, then phase SPEC. Fix the higher document first, then let the change flow down.

## Skills

The kit being built drives the work here (plan §6.1), as `phase-kit:<name>`: `project-init`, `doc-review`, `plan-draft`, `phase-docs`, `phase-start`, `handover`, `phase-close`, `deliberate-bugs`, `release`. This repository follows its contract, which can be newer than the installed kit's, and then the installed kit stops here. In VS Code, a folder switched to the `phase-kit-dev` marketplace loads it (Commands, Environment); in the terminal, start Claude Code with `claude --plugin-dir ./plugins/phase-kit`. A session in another worktree loads the working copy the junction points to: to try a branch's changed skill there, use `--plugin-dir` with that worktree's `plugins/phase-kit`.

This project's own skills, in `.claude/skills/` (plan §7):

- `try-kit` (`SK-1`): tries the kit being built on a scratch project made from the templates. Every phase that changes a script or a skill uses it.
- `kit-bugs` (`SK-2`): runs deliberate bugs on this repository's own tests, with this checkout's runner and plain `unittest`. Every phase that adds tests uses it.
- `kit-checks` (`SK-3`): runs every check below at once, side by side. Every task uses it before its commit.

## Commands

On Windows, `python` instead of `python3`.

| Task | Command |
|---|---|
| Run every check at once (`kit-checks`) | `python3 -I .claude/skills/kit-checks/checks.py` |
| Check the kit's templates against the contract | `python3 -I plugins/phase-kit/scripts/check_docs.py --templates` |
| Check this repository's documents | `python3 -I plugins/phase-kit/scripts/check_docs.py` |
| Validate the marketplace and the plugin | `claude plugin validate .` and `claude plugin validate ./plugins/phase-kit --profile directory --strict` (Claude Code 2.1.305 or later) |
| Look for positional parameters in skills | `grep -n '\$[0-9]' plugins/phase-kit/skills/*/SKILL.md`, which must print nothing |
| Run the tests | `python3 -I -m unittest discover -s tests -v` |
| Run one test file, for deliberate bugs | `python3 -I -m unittest discover -s tests -p 'test_<name>.py'`, whose `FAIL:` and `ERROR:` lines name the tests (`TE-12`) |
| Build the sample project, Plant Water | `python3 -I tests/sample_project.py <folder>`, with `<folder>` outside the repository |
| Load the kit being built, for one session | `claude --plugin-dir ./plugins/phase-kit` |
| Load the kit being built in VS Code, in one folder | From that folder: `claude plugin enable phase-kit@phase-kit-dev --scope local` and `claude plugin disable phase-kit@phase-kit --scope local` (P1 SPEC Q2). `disable phase-kit@phase-kit-dev --scope local` and `enable phase-kit@phase-kit --scope local` undo it. |

## Checks

What the `handover` skill runs at the end of a session, in this order. `kit-checks` runs them all at once.

1. Both checks with `check_docs.py`: the templates, then this repository's documents.
2. Both plugin validations, the plugin's with the plugin directory's local checks.
3. The search for positional parameters in skills.
4. The tests. CI runs them on Linux, and on Windows from Git Bash and from PowerShell (`NF-1`). When a script changed, also run them locally in both Windows shells, the second with `kit-checks`' `--tests-only`, and say in the handover where each ran.

## Phase rules

Rules `phase-docs` applies when it writes a phase's SPEC.md, on top of the kit's.

- **Each phase names the feedback items it settles** (`FB-n`) in SPEC §2, next to the requirements. `phase-close` sets their Release in `docs/FEEDBACK.md`.
- **Contract first.** A phase that changes a section, an ID, a status or a gate changes CONTRACT.md first, then the templates, the skills that cite it and `check_docs.py`, all in the same phase.
- **A changed skill is tried** in a session that loads the kit being built, on a scratch project made from the templates, and the handover says what was tried.
- **Where a piece belongs** is decided by specification §4.3: the core kit names no stack.

## Code structure

- `.claude-plugin/marketplace.json`: the marketplace, listing its plugins.
- `plugins/phase-kit/.claude-plugin/`: `plugin.json`, with the plugin's name, version, licence and addresses, and `icon.png`.
- `plugins/phase-kit/README.md` and `LICENSE`: what an install carries of them. `LICENSE` is the root's, byte for byte. `PRIVACY.md` and `SECURITY.md` are at the root.
- `plugins/phase-kit/CONTRACT.md`: the single source of a project's document structure, IDs, statuses, review gates, git rules and where lessons go. Its fenced `headings`, `header`, `columns` and `gates` blocks are read by `check_docs.py`.
- `plugins/phase-kit/templates/`: a project's documents. `PROJECT_CLAUDE.md` is the template of a project's CLAUDE.md; it isn't named CLAUDE.md, so Claude Code doesn't load it as instructions here.
- `plugins/phase-kit/skills/<name>/SKILL.md`: the kit's skills, invoked in projects as `phase-kit:<name>`.
- `plugins/phase-kit/scripts/`: `check_docs.py`, `deliberate_bugs.py` and `wait_ci.py`.
- `tests/`: the tests (`test_*.py`, standard `unittest`): the scripts', run as users run the scripts, as subprocesses, and the plugin's own files' (`test_plugin_files.py`). `sample_project.py` builds Plant Water from the templates; `support.py` holds the helpers. Outside the plugin, so installs don't carry them (D-8).
- `.github/workflows/ci.yml`: CI on pull requests and pushes to `main`. Six jobs: Ubuntu, and Windows in Git Bash and in PowerShell, each with Python 3.9 and the latest. The 3.9 job on Linux runs on Ubuntu 24.04, the last with 3.9.
- `.gitattributes`: LF line endings in every checkout (`NF-8`), whatever `core.autocrlf` says.
- `.claude/skills/`: this project's skills (Skills above).
- `docs/`: this repository's own documents (Process above).

## Conventions

- **Keep the contract, templates, skills and checker in step:** see the "Contract first" phase rule.
- **Versions:** the contract's version, at the top of CONTRACT.md, changes only when existing projects' documents would have to change to keep working with the skills. The plugin's version follows semantic versioning (Release below).
- **Skills cite their files with `${CLAUDE_PLUGIN_ROOT}`,** which Claude Code substitutes when it loads a skill. CONTRACT.md and the templates are read as plain files, so they don't use it.
- **Quote a SKILL.md's description** when it contains a colon followed by a space, or starts with `[`: YAML misreads both.
- **No dollar sign followed by a digit in a SKILL.md:** a skill's text has its positional parameters replaced with the words it was invoked with. Shell code that needs them goes in `scripts/`.
- **Scripts** need Python 3.9 or later and its standard library only. They run as `python -I` on Windows and `python3 -I` elsewhere; paths from `${CLAUDE_PLUGIN_ROOT}` use forward slashes on Windows.
- **Windows first:** Daniel works on Windows with Git Bash and PowerShell. A script that starts another program finds it explicitly, never by a bare name Windows may resolve to something else.
- **Plain, short sentences,** British spelling, as in the documents the kit produces.

## Release

How a release of the kit is made, for the `release` skill.

- **Version:** `version` in `plugins/phase-kit/.claude-plugin/plugin.json`, raised on the release's last phase branch, with the release's entry in CHANGELOG.md.
- **CHANGELOG:** the release's entry names the template wording that an existing project may want to copy, and anything it should do once after updating (`DS-2`).
- **What the kit runs, writes or sends:** a release that changes it changes the plugin's README and `PRIVACY.md` first.
- **Build:** none: the release is the tagged commit on `main`.
- **Checks:** every check in Checks above, on `main`.
- **Tag:** `vX.Y.Z` on `main`, and a GitHub release. Its notes are the CHANGELOG entry as "What's new", then how to install and update, as the README says, and how the release was checked. Cloud sessions can't push tags: Daniel pushes the tag from his PC.
- **Install or upgrade check:** in VS Code, in a folder not switched to `phase-kit-dev`, such as exam-practice-simulator's: `/plugins`, refresh the `phase-kit` marketplace, and update the plugin. `claude plugin list` in that folder must then show `phase-kit@phase-kit` at the new version and enabled, and `phase-kit@phase-kit-dev` disabled: `/plugins` calls both `phase-kit`, and their skills are the same. Then, in a new session, type `/phase-kit` and see the skills listed.

## Environment

- **Daniel's PC:** Windows 11, VS Code with Claude Code, PowerShell 7 and Git Bash. Python is `python`; `python3` can be a Store shortcut there.
- **The kit being built, in VS Code on the PC:** the `phase-kit-dev` marketplace, `F:\Development\phase-kit-dev`, whose `plugins\phase-kit` is a junction to this checkout's (P1 SPEC Q2). It loads only in folders switched to it (Commands). The main checkout, `F:\Development\phase-kit`, is switched to it from P3 on (P3 SPEC Q1), so it loads whatever branch that checkout is on. Remove the junction with `cmd /c rmdir`, never with a recursive delete.
- **Cloud sessions:** Linux, with Python as `python3` and the `claude` CLI. They can push branches to this repository, but not tags.
- **GitHub CLI:** `gh`, signed in as davamix on the PC.

## Git

- The repository is public: https://github.com/davamix/phase-kit. Never commit personal data or secrets; examples use invented data.
- `main` always passes the Checks. Each phase is built on `phase/pN-<name>` and merged through a pull request.
- Specification, plan and phase SPEC versions, the feedback register, phase status changes and the pending-wiring register go straight to `main`. HANDOVER.md updates go on the phase branch.
- Tag and release only with Daniel's go-ahead.
