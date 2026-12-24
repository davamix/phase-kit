# phase-kit — Implementation Plan

| | |
|---|---|
| **Status** | v0.29, agreed |
| **Last updated** | 2026-12-24 |
| **Based on** | [SPECIFICATION.md](SPECIFICATION.md) v0.29 |
| **Kit** | phase-kit, contract 2 |

[SPECIFICATION.md](SPECIFICATION.md) says *what* the kit does. This plan says *how* it is built: the stack, the technical decisions, the architecture and the phases of work. Each phase gets its own specification and handover documents. Like the specification, it is a living document for every release: release 0.1.0 was built before it, and 0.2.0 is its first release.

How to read it:

- IDs are used as in the specification, so each item can be accepted, changed or discarded on its own:
  - `D-n`: technical decisions
  - `PN`: phases, numbered across every release
  - `W-n`: pending wiring between phases
  - `SK-n`: this repository's own skills
  - `PQ-n`: open questions about the plan
- Requirement IDs such as `TE-3` or `NF-1` refer to the specification, and `FB-n` to the [feedback register](FEEDBACK.md).

---

## Contents

1. [Tech stack](#1-tech-stack)
2. [Architecture](#2-architecture)
3. [Security and privacy](#3-security-and-privacy)
4. [Testing strategy](#4-testing-strategy)
5. [Phases](#5-phases)
6. [Working method](#6-working-method)
7. [Skills and context](#7-skills-and-context)
8. [Open questions](#8-open-questions)
9. [Change log](#9-change-log)

---

## 1. Tech stack

| Area | Choice |
|---|---|
| Language | Markdown for the contract, the templates and the skills; Python for the scripts |
| UI | None: skills invoked in Claude Code |
| Build | None: the plugin is its files |
| Platform versions | Claude Code with plugin support; Python 3.9 to the latest; Windows 11, macOS and Linux |
| Modules | One plugin, `phase-kit`; stack kits later, beside it |
| Storage | None: the kit writes only a project's own files |
| Tests | Python's `unittest`, in `tests/` at the repository's root |
| CI | GitHub Actions: Ubuntu and Windows, Python 3.9 and the latest; on Windows, from Git Bash and from PowerShell |

### 1.1 Technical decisions

| ID | Decision | Reason |
|---|---|---|
| D-1 | The plugin stays plain files: Markdown for the contract, templates and skills, and Python scripts. No build step. | The kit is instructions and small tools; there is nothing to compile. `DS-1`. |
| D-2 | Every script is Python with its standard library only. `wait_ci.sh` becomes `wait_ci.py`. | Python is already required (`NF-2`). A shell script isn't started the same way from Git Bash and from PowerShell (`FB-1`, `NF-1`). |
| D-3 | On Windows, `deliberate_bugs.py` runs the project's command with the Git Bash next to git: `git --exec-path`, three folders up, then `bin/bash.exe`. Elsewhere it runs `bash` from PATH. On every system, a variable, `PHASE_KIT_BASH`, overrides the path (P2 Q1). | A bare `bash` is WSL's launcher on Windows, and `shutil.which` finds that one from PowerShell (`FB-1`). A project's commands are written for Bash, as CLAUDE.md's Commands list them. |
| D-4 | CONTRACT.md's fenced blocks stay the single source of the required headings, header rows and table columns. Contract 2 adds the handover's "For later phases" section there. | `CT-4`: the checker and the templates can't drift apart. |
| D-5 | CONTRACT.md gets a "Versions" section: what each contract version changed, and the steps that move a project to it. Every skill's contract check points there when a project is older; there is no separate skill. `check_docs.py` names the project's version and that section. | `CT-9`. One place to keep up to date, and the skills the specification lists stay the same. |
| D-6 | "For later phases" is a table, `\| For \| What \| Where \|`. For is a phase ID, several, or `Any`. What is the knowledge itself, in a sentence or two. Where links to the exact place that says more: a file and section, or an ID. | `WF-16`, Q7: a later phase gets the exact knowledge, or a link to it, without reading whole documents. |
| D-7 | The kit feedback rule lives in the project's CLAUDE.md, in its `Kit feedback` line, so every session and every skill follows it without each skill repeating it. `phase-close` reviews the file. | `LS-5`, `LS-6`. It is how exam-practice-simulator collected its 24 items. |
| D-8 | The tests live in `tests/` at the repository's root, outside the plugin, so installs don't carry them. They build every project they need in temporary folders, from the kit's templates, with invented data. | `NF-4`, `NF-5`. |
| D-9 | CI runs on pull requests and on pushes to `main`: the template check, this repository's check, the tests and the search for positional parameters. `claude plugin validate` stays a local check. | `NF-4`, `NF-1`, contract §6. The validation needs the Claude Code CLI, which the runners don't have. |
| D-10 | 0.3.0 adds no skill, script or template. Each new rule is written once, in CONTRACT.md or in the skill that applies it, and the contract stays at version 2. | Specification §2. The gaps are missing steps in skills that exist, and no project's documents have to change. |
| D-11 | Only `phase-docs` changes another phase's SPEC. `phase-close` finds the phases that need it and hands them over, at each close. It also compares what the phase learnt with the phases that closed while it was being built (P8 Q1). | `phase-docs` already has the rules this needs: versions, the gates (`GT-8` says which one applies), and a phase in progress on its own branch. A check in `phase-start` would have it read other phases' handovers (`WF-5`). The comparison comes from Daniel's proposal, to hold back the closes of phases built in parallel. P8's SPEC compared both ways: holding them back would keep every phase that depends on a merged one waiting for the slowest. |

## 2. Architecture

### 2.1 Modules and packages

```
.claude-plugin/marketplace.json     the marketplace
plugins/phase-kit/                  the core kit: everything a user installs
├── .claude-plugin/plugin.json
├── CONTRACT.md
├── templates/                      BRIEF, PROJECT_CLAUDE, SPECIFICATION, IMPLEMENTATION_PLAN,
│   │                               PHASE_KIT_FEEDBACK
│   └── phase/                      SPEC, HANDOVER, ACCEPTANCE
├── skills/<name>/SKILL.md          nine skills
└── scripts/                        check_docs.py, deliberate_bugs.py, wait_ci.py (from P2)
tests/                              unittest tests for the scripts (from P1)
.github/workflows/ci.yml            CI (from P1)
.claude/skills/                     this repository's own skills (SK-n)
docs/                               this repository's documents
```

### 2.2 Components

| Component | What it does | Talks to |
|---|---|---|
| CONTRACT.md | Defines a project's documents, IDs, statuses, gates and rules; its fenced blocks hold the required structure. | Read by the skills when they need a definition, and by `check_docs.py`. |
| Templates | The documents a project gets. | Written into projects by the skills; checked against the contract by `check_docs.py --templates`. |
| Skills | The lifecycle, from the brief to the release. | Read a project's CLAUDE.md seams (Commands, Checks, Phase rules, Release, Environment); run the scripts through `${CLAUDE_PLUGIN_ROOT}`. |
| `check_docs.py` | Checks a project, or the templates, against the contract; lists what was assumed. | Reads CONTRACT.md and a project's documents. |
| `deliberate_bugs.py` | Applies each bug, runs the project's test command, restores the file, names the tests that caught it. | Runs the project's command in Bash; reads JUnit XML and TRX reports, or common console formats. |
| `wait_ci.py` | Waits for every CI run of one commit. | Runs `gh`. |
| Tests and CI | Check the scripts and the templates on every pull request. | Run the scripts on projects built in temporary folders. |

### 2.3 Contract version 2

Phases P3 to P5 must agree on what contract 2 is:

- **What changes:** each HANDOVER.md has a required section, "For later phases", after "Pending wiring", with the columns of D-6. CONTRACT.md's version line says 2, and its new "Versions" section says what changed and how a project moves from 1 (D-5).
- **How a project moves:** with the user's go-ahead, each HANDOVER.md gets the section, filled for `Done` phases from what their SPEC's "Out of scope" and §4.5 and their handover's decisions leave for later; CLAUDE.md's Process line and the plan's Kit row say contract 2; `check_docs.py` passes. The move is one commit, on a branch `contract-2` merged through a pull request, like a small fix (P3 Q2).
- **The kit itself moves first:** this repository's documents move to contract 2 in P3, as the first use of `CT-9`.
- **The installed kit:** once this repository follows contract 2, the installed 0.1.0 stops on it (`CT-3`). Sessions here load the kit being built instead (§6.1).

### 2.4 A project's CLAUDE.md after 0.2.0

The seams the skills read, with what 0.2.0 adds:

- **Process:** the Kit line (contract 2), Review gates, and the new `Kit feedback: on` or `off` (`LS-6`).
- **Commands:** a row for the test command that writes a report, for deliberate bugs (`TE-10`).
- **Checks, Phase rules, Release, Environment:** unchanged. Notes about one machine go to the user level instead (`EX-8`).

## 3. Security and privacy

- **The kit stores and sends nothing of its own.** Its scripts run only where the user works: `check_docs.py` reads files; `deliberate_bugs.py` changes one file at a time, puts it back, and runs the command the session gives it; `wait_ci.py` runs `gh`.
- **Network:** only git and `gh`, for the project's own repository, and an issue on the kit's repository with the user's go-ahead (`LS-4`).
- **Dependencies:** none outside Python's standard library, in the scripts and in the tests. CI uses only GitHub's own actions (`actions/checkout`, `actions/setup-python`).
- **Kit feedback and issues** carry no private data from a project (`NF-5`).
- **This repository is public:** no personal data or secrets; examples and test data are invented.

## 4. Testing strategy

- **Unit tests** (`unittest`, D-8), one file per script:
  - `check_docs.py`: a project built from the templates passes; each kind of error, introduced one at a time, is found; a contract-1 project is named as one, with the way to move it.
  - `deliberate_bugs.py`: a toy repository with a stand-in test command that writes JUnit XML or TRX reports, covering `FB-1` to `FB-4`, `FB-11`, `FB-12`, `FB-20`, `FB-22`, `FB-25`, `FB-26`, `FB-28` and `FB-52`, and files with Windows line endings.
  - `wait_ci.py`: with a stand-in for `gh`.
- **CI** (D-9): on Ubuntu and on Windows, from Git Bash and from PowerShell, with Python 3.9 and the latest.
- **Deliberate bugs on the kit's own scripts:** new tests that pass at once are shown able to fail with the kit's runner (`TE-1`).
- **Skills** can't be unit-tested. Each phase that changes a skill tries it in a session that loads the kit being built, on a scratch project made with `SK-1`, and its handover says what was tried. The release's last phase runs the lifecycle that way: the whole of it for 0.2.0, and a project's second release for 0.3.0 (PQ-4).
- **Windows by hand:** before the release, Daniel runs the release's acceptance on his PC (User, before the pull request).

## 5. Phases

### 5.1 Overview

| Phase | Name | Folder | Release | Depends on | Status |
|---|---|---|---|---|---|
| P1 | Test harness | `docs/phases/P1-test-harness/` | 0.2.0 | — | Done |
| P2 | Scripts on Windows, and the bug runner | `docs/phases/P2-scripts/` | 0.2.0 | P1 | Done |
| P3 | Contract 2 | `docs/phases/P3-contract-2/` | 0.2.0 | P1 | Done |
| P4 | Phases and releases | `docs/phases/P4-phases-and-releases/` | 0.2.0 | P3 | Done |
| P5 | Starting a project, and kit feedback | `docs/phases/P5-project-start/` | 0.2.0 | P4 | Done |
| P6 | Release 0.2.0 | `docs/phases/P6-release/` | 0.2.0 | P2, P5 | Done |
| P7 | Writing and building a phase | `docs/phases/P7-building-a-phase/` | 0.3.0 | P6 | Done |
| P8 | Closing a phase | `docs/phases/P8-closing-a-phase/` | 0.3.0 | P7 | Done |
| P9 | Starting a project, and its documents | `docs/phases/P9-starting-a-project/` | 0.3.0 | P6, P8 | Done |
| P10 | Releases, and the scripts | `docs/phases/P10-releases-and-scripts/` | 0.3.0 | P6, P8, P9 | Done |
| P11 | Release 0.3.0 | `docs/phases/P11-release/` | 0.3.0 | P8, P9, P10 | Done |
| P12 | Plugin directory | `docs/phases/P12-plugin-directory/` | 0.4.0 | P11 | Done |

```mermaid
flowchart LR
    P1["P1 Test harness"] --> P2["P2 Scripts"]
    P1 --> P3["P3 Contract 2"]
    P3 --> P4["P4 Phases and releases"]
    P4 --> P5["P5 Project start"]
    P2 --> P6["P6 Release 0.2.0"]
    P5 --> P6
    P6 --> P7["P7 Building a phase"]
    P6 --> P9["P9 Starting a project"]
    P6 --> P10["P10 Releases and scripts"]
    P7 --> P8["P8 Closing a phase"]
    P8 --> P9
    P8 --> P10
    P9 --> P10
    P8 --> P11["P11 Release 0.3.0"]
    P9 --> P11
    P10 --> P11
    P11 --> P12["P12 Plugin directory"]
```

**Running phases in parallel, in 0.2.0:** after P1, P2 can run beside P3, P4 and P5: it owns the scripts other than the checker, while those three change the contract, the templates and the skills. P3, P4 and P5 run one after the other, because they change the same skills and sections of the contract. As it turned out, P2 starts once P3 is merged, and P4 waits for P2 to be done (§6.1). The critical path is P1, P3, P4, P5, P6. The riskiest phase is P3: it changes the contract every project follows, and moves this repository first.

**Running phases in parallel, in 0.3.0:** P10 could run beside P7, P8 and P9, since it owned whole skills, until the triage of P9's findings gave it changes to the skills of P8 and P9 (v0.20). So could P9, until the triage of P8's findings gave it a change to `phase-close` (v0.18). They are built one at a time, in the order of their numbers (PQ-5). P7 and P8 come first because this repository is built with the kit being built (§6.1): the rest of 0.3.0 is then written, built and closed with the skills they change. The critical path is P7, P8, P9, P10, P11. The riskiest phase is P8: closing a phase then changes the SPECs of other phases, one of which may be in progress on its own branch.

**0.4.0 has one phase,** P12, so nothing runs in parallel. Its risk lay outside this repository, and came true: the directory takes scripts only from a Verified organization. The submission is frozen (P12 Q10), and 0.4.0 doesn't wait for it.

**Rules that make parallel work safe:**

- **Ownership.** Each phase owns the files its SPEC lists. P2 owns `deliberate_bugs.py`, `wait_ci.py` and the `deliberate-bugs` skill; P3 owns `check_docs.py` and CONTRACT.md during its phase. A change to a file another phase owns is listed line by line in both SPECs: P2 changes only the lines of `handover` that start the CI wait, and one Commands row of the CLAUDE.md template. In 0.3.0, P7 owns `phase-docs`, `phase-start` and `handover`; P8 `phase-close`, and in `phase-docs`, `phase-start` and `handover` what `WF-16`, `WF-26`, `WF-30` and `WF-31` need; P9 `project-init`, `doc-review` and `plan-draft`, and in `phase-close` what `WF-16` still needs; P10 `release`, `deliberate-bugs` and the scripts, and in `project-init`, `doc-review`, `phase-close` and the CLAUDE.md template what it settles of `FB-115` to `FB-126`; P11, in `project-init`, `doc-review`, `release` and `check_docs.py`, what it settles of `FB-128` to `FB-134`. CONTRACT.md is shared: each SPEC lists the sections it changes.
- **Tests per script.** Each script has its own test file, so P2 and P3 don't edit the same tests.
- **Pending wiring.** A connection left for later goes into §5.4.
- **Branches.** Each phase works on its own branch, in its own git worktree when phases run in parallel. P2's branch starts from `main` after P3 is merged, so its handover follows contract 2 from the start.

### 5.2 Phase details

The summaries below are the source for each phase's own SPEC.md, which expands them.

#### P1 — Test harness

- **Goal:** the kit's scripts and documents are checked on every pull request, on Linux and on Windows from Git Bash and PowerShell, before any phase changes them.
- **Covers:** `NF-4`, `NF-8`, `KD-1`.
- **Scope:**
  - Measure first: how a bare `bash` resolves on GitHub's Windows runners, and how the VS Code extension can load the kit being built (§6.1).
  - `tests/` for `check_docs.py`, with a project built from the templates and each kind of error of 0.1.0's own test, and for `deliberate_bugs.py` as it is now.
  - `.github/workflows/ci.yml`, as D-9 says.
  - `.gitattributes` with `* text=auto eol=lf`, and the files renormalised.
  - `SK-1`, the skill that builds a scratch project to try the kit on.
  - CLAUDE.md's Commands and Checks, with the tests and CI.
- **Done when:** CI passes on both systems; the new tests are shown able to fail with deliberate bugs; a Windows checkout keeps LF in the scripts.

#### P2 — Scripts on Windows, and the bug runner

- **Goal:** deliberate bugs give results that can be trusted, with any test runner and on Windows, and the CI wait runs without a shell.
- **Covers:** `TE-2` to `TE-13`, `NF-1`, and `WF-6`'s CI wait. Settles `FB-1` to `FB-4`, `FB-11`, `FB-12`, `FB-20`, `FB-22`, `FB-25`, `FB-26` and `FB-28`.
- **Scope:**
  - `deliberate_bugs.py`: Git Bash on Windows (D-3); a first run without any bug; only the reports of each bug's own run; an exit code that says whether every bug was caught; each failure's first line; files that didn't load; class names that are file paths; `--by-exit-code`; each write of a bug's file in a later whole second than the one before; no summary line taken for a test, and `unittest`'s failure lines read; no blank line that ends a bugs file's block taken as part of the bug.
  - The `deliberate-bugs` skill (`TE-10`), and the CLAUDE.md template's Commands row for a test command that writes a report.
  - `wait_ci.py` in place of `wait_ci.sh` (D-2), and `handover`'s lines that start it.
  - Tests for every change; the expected-failure marks of `W-1` removed.
  - `SK-2` without its `unittest` wrapper and its Windows steps, which the runner no longer needs.
- **Done when:** the tests pass in CI on both systems and both Windows shells; on Daniel's PC, a deliberate-bugs run works from Git Bash and from PowerShell (User, before the pull request).

#### P3 — Contract 2

- **Goal:** each handover carries what its phase leaves for later phases, the checker finds questions left open, and a project on contract 1 can move to contract 2. This repository moves first.
- **Covers:** `CT-8`, `CT-9`, `WF-11`, `WF-16`, `DO-2`, `LS-2`, and `WF-4`'s and `WF-7`'s parts about them. Settles `FB-7` and `FB-19`.
- **Scope:**
  - CONTRACT.md: version 2, the "For later phases" section (D-6), the lesson routing of §9, and the "Versions" section (D-5).
  - The HANDOVER template.
  - `check_docs.py`: open questions in `Done` phases, and the message for an older contract, with tests.
  - The skills: the contract check, in the six skills that change a project's documents, offers the move (P3 Q3); `handover` adds items as they come up; `phase-close` completes the section and moves answered questions; `phase-docs` reads the section from every `Done` phase.
  - This repository moved to contract 2: its CLAUDE.md, plan and handovers.
- **Done when:** the tests pass; a contract-1 scratch project moves to contract 2 and passes the check; this repository passes as contract 2, with sessions loading the kit being built.

#### P4 — Phases and releases

- **Goal:** the steps around a phase's pull request and a release are defined where 0.1.0 left gaps.
- **Covers:** `WF-9`, `WF-10`, `WF-12`, `WF-14`, `WF-15`, `WF-17`, `RL-2`, `RL-4` to `RL-6`, `GT-1`, `GT-5`, `DO-9`, and parts of `DO-4`, `WF-4`, `WF-6` and `WF-7`. Settles `FB-5`, `FB-6`, `FB-13`, `FB-16`, `FB-18`, `FB-21`, `FB-23`, `FB-24` and `FB-27`.
- **Scope:**
  - CONTRACT.md: every stop each gate makes (§5), full links in pull requests and a pull request opened early as a draft (§6), the order at a release's end (§7).
  - The phase SPEC template: who makes each manual check and when (§6.2); two groups of done criteria for a release's last phase (§8).
  - The HANDOVER template's prompt, with each gate as a condition.
  - The skills `handover`, `phase-close`, `phase-docs`, `phase-start` and `release`, for the requirements above.
  - The README's gates table.
- **Done when:** each changed skill is tried on a scratch project with the kit being built, a release's last phase included, up to its close; the checks pass.

#### P5 — Starting a project, and kit feedback

- **Goal:** a new project starts with an optional kit feedback file, a README that doesn't go stale, stable line endings and a clear brief.
- **Covers:** `WF-1`, `WF-13`, `DO-7`, `DO-8`, `DO-10`, `DS-1`, `DS-3`, `LS-4` to `LS-6`, `EX-8`, and part of `DO-4`. Settles `FB-8` to `FB-10`, `FB-14`, `FB-15` and `FB-17`.
- **Scope:**
  - CONTRACT.md §1 and §9: the kit feedback file.
  - The templates: the CLAUDE.md template's `Kit feedback` line (D-7); the brief's "Repository" example; the plan named as plain text in the specification template.
  - `project-init`: the kit feedback question; one question about a public repository; never the kit's own repository; a README without status; `.gitattributes`; notes about one machine sent to the user level.
  - `plan-draft`: the link to the plan. `phase-close`: the review of the kit feedback file, and notes about one machine.
  - `check_docs.py`: the `Kit feedback` line's value.
  - The README's install check.
- **Done when:** a project started with the kit being built asks about kit feedback and writes what it should; the checks pass.

#### P6 — Release 0.2.0

- **Goal:** 0.2.0 is released, tried end to end on Windows, and the first project built with the kit moves to contract 2.
- **Covers:** `KD-2`, `KD-3`, `DS-2`, `WF-8` and `GT-4` as tried, `DO-11`, part of `TE-6`, and the acceptance of every requirement 0.2.0 adds or changes. Settles `FB-29` and `FB-30`.
- **Scope:**
  - First, the two fixes from P5, before the lifecycle is tried: `deliberate_bugs.py` shows the first line of a `unittest` failure when the test has a docstring (`FB-29`), with its test; the CLAUDE.md template, `project-init`, `plan-draft` and `release` follow `DO-11` (`FB-30`).
  - The whole lifecycle on a scratch project with the kit being built, on Daniel's PC, with the gates on and then off, and the assumptions listed (`GT-4`). The run with the gates off builds two phases in parallel, the first try of `WF-8` (P6 Q4).
  - exam-practice-simulator moved to contract 2 (PQ-1). Its pull request is merged after the release, once 0.2.0 is installed on Daniel's PC (P6 Q5).
  - `ACCEPTANCE.md`; the plugin's version 0.2.0 and CHANGELOG; the register's Release column; the README.
  - The release, in the order `RL-4` sets: pull request, merge, `release`, then `phase-close`.
- **Done when:** `v0.2.0` is tagged and published, the upgrade check passes in VS Code (User), and the phase is closed.

#### P7 — Writing and building a phase

- **Goal:** a phase's documents say what was measured and how, and stay up to date while the phase is built, even when a session is cut short.
- **Covers:** `DO-2`, `DO-14`, `WF-4`, `WF-5`, `WF-9`, `WF-10`, `WF-12`, `WF-24`, `WF-25`, `WF-28`, `WF-29`, `LS-7`, `DS-4`, `phase-start`'s part of `WF-19` and `phase-docs`' part of `CT-7`. Settles `FB-47` to `FB-50`, `FB-53`, `FB-55`, `FB-57`, `FB-63`, `FB-80`, `FB-87` to `FB-89` and `FB-101`.
- **Scope:**
  - CONTRACT.md: a SPEC agreed without changes (§1), a decision that moves into a SPEC (§3), links in a pull request (§6), measuring, each task's commit and a check made another way (§7), wiring registered from the start (§8).
  - The phase SPEC and HANDOVER templates.
  - `phase-docs`: questions that a measurement answers, and measuring while the SPEC is written; links in quoted text; the handover updated with the SPEC's review; a decision that keeps its row.
  - `phase-start`: the stop without a GitHub remote; the handover's commit message; each task's commit updates the handover.
  - `handover`: the links, a check made another way, and the rows of decisions that moved.
  - The README's "Install": what the kit needs, and the repository on GitHub that each project needs.
- **Done when:** each changed skill is tried in a new session on a scratch project, with a measurement that contradicts its draft assumption and a SPEC changed during implementation; the checks pass.

#### P8 — Closing a phase

- **Goal:** closing a phase leaves nothing out of date: its decisions, its handover, CLAUDE.md, and the SPECs already written for other phases. A phase that is merged but not closed yet isn't overlooked.
- **Covers:** `WF-7`, `WF-16`, `WF-27`, `GT-6`, `LS-6`, `LS-8`, `CT-11`, `DO-16`, `WF-26`, `WF-30`, `WF-31`, `GT-8`, and what 0.2.0 lacks of `CT-1`. Settles `FB-54`, `FB-56`, `FB-59`, `FB-61`, `FB-64`, `FB-65`, `FB-71`, `FB-77`, `FB-81`, `FB-84` to `FB-86`, `FB-90`, `FB-100`, `FB-102` to `FB-104` and `FB-108`.
- **Scope:**
  - What closing a phase does about the phases that run beside it, settled in its SPEC (P8 Q1, D-11): each phase closes once it is merged; the SPECs it affects are brought up to date then, a phase in progress included; and what it learnt is compared with the phases that closed meanwhile (`WF-26`).
  - CONTRACT.md: a task's statuses (§4), what the user's merge agrees and which gate a SPEC's change follows (§5), CLAUDE.md corrected on `main` after a SPEC's review (§6), the close (§7), what the `Kit feedback` line says after `on` (§9), local dates (§11), and the rules of every move to a newer contract (§12).
  - The HANDOVER template: what Review's `—` means after a review, and a task's statuses. The README's table of gates, with `GT-8`.
  - `phase-docs`: the phases merged but not closed, with the offer to close them first; an answer that contradicts CLAUDE.md; and a SPEC brought up to date when another phase closes. `phase-start`: the stop when a phase in progress has no branch. `phase-start` and `handover`: a newer SPEC taken from `main`.
  - `phase-close`: the decisions that the merge agreed; "How to verify"; the merge's local date, which `gh`'s own `--jq` can give; CLAUDE.md's Code structure; one step that owns each "For later phases" row; the skills review's proposals written before it asks; no offer to file issues when the line says none; the plan's last phase; the phases that the close affects, and the comparison (`WF-26`).
- **Done when:** `phase-close` is tried on the try repository after a merge by the user and after one by Claude, and on a plan's last phase. `phase-docs` is tried with another phase merged but not closed, and with an answer that contradicts CLAUDE.md; `phase-start` on a phase in progress whose branch is missing. What `phase-close` does about phases running in parallel is tried on phases that do, in the project that the SPEC names. The checks pass.

#### P9 — Starting a project, and its documents

- **Goal:** what Claude chose stands out from what the user asked for, and a review reaches every document it touches, a change for a later release included.
- **Covers:** `WF-18`, `WF-20` to `WF-23`, `DO-12`, `DO-13`, `DO-15`, `GT-7`, `RL-14`, `EX-1`, `project-init`'s part of `WF-19`, and what `WF-16` and `DO-6` still lack. Settles `FB-40` to `FB-46`, `FB-70`, `FB-72`, `FB-73`, `FB-82`, `FB-91`, `FB-109`, `FB-111`, `FB-112` and `FB-114`.
- **Scope:**
  - CONTRACT.md: the order of a change log (§1); the Source column (§3); what a "For later phases" row is for (§9); a change, or an assumption, left for a release not planned yet (§10).
  - The templates of the specification, the plan, CLAUDE.md and a phase SPEC, and the HANDOVER template's text for "For later phases".
  - `phase-close`: the rows that the phase took from earlier ones and that still hold, from its SPEC §2.2; no row for what the code, the tests, CLAUDE.md or a project skill says already.
  - `project-init`: the defaults when it can't ask, and the GitHub repository a project needs before P1.
  - No stack's tool in an example of `project-init` or of the CLAUDE.md template.
  - `doc-review`: a requirement for a confirmed behaviour that has none; the worked example's data; the plan searched for each ID; "For later phases" rows out of date; what waits in specification §10.
  - `plan-draft`: the phases that the specification fixes, and examples of shared files that any project can have.
- **Done when:** these are tried in new sessions: a project started with no way to ask, a review that moves the worked example's limit and confirms a behaviour with no requirement, a change for a release not planned yet, and the close of a phase whose SPEC took rows from an earlier one; the checks pass.

#### P10 — Releases, and the scripts

- **Goal:** a release shows what is still to review before it is published, and checks and records what was published; the scripts' results are whole. What P9's tries found is fixed before P11's acceptance run uses it.
- **Covers:** `CT-6`, `CT-7`, `CT-10`, `TE-14`, `RL-1`, `RL-2`, `RL-7` to `RL-13`, the release's date in `DO-16`, `WF-32`, `WF-33`, what 0.2.0 lacks of `TE-1`, `DO-5`, `WF-1`, `WF-2` and `NF-5`, and what `WF-7`, `WF-16` and `LS-6` still lack. Settles `FB-52`, `FB-58`, `FB-60`, `FB-66` to `FB-69`, `FB-74`, `FB-93` to `FB-98`, `FB-107`, `FB-115` to `FB-117`, `FB-119` to `FB-122` and `FB-124` to `FB-127`.
- **Scope:**
  - `check_docs.py`: an error for a merge's conflict markers, and `--list-assumed` with each item whole. `deliberate_bugs.py`: its results in a file too, which the `deliberate-bugs` skill names. Tests for each change.
  - `deliberate-bugs`: where the handover records the bugs, and an exception that the bug itself causes.
  - CONTRACT.md §10, and the ACCEPTANCE template: a check still to come, and a discarded requirement.
  - `release`: which steps the go-ahead is for; the version against the notes; the items still to review shown with the notes; notes shown again in a new session; a first release; the tag's commit and the published notes checked; the acceptance record linked on `main`; the Releases row and the handover's next step; `check_docs.py` before the record is committed.
  - `project-init`: the brief of a public project left out of the commit; the warning about the brief before the first commit, in the question about the repository; a private project's brief left out too when nobody can answer; a brief that stays out in `.gitignore`, when the session may not write git's local exclude file; a tool's path only when it isn't on PATH, with no user's name in it; the interface texts that Claude worded, in the report. The CLAUDE.md template's Git section without the kit feedback file.
  - Personal data and secrets, for every project: the rule, and where they go instead, in CONTRACT.md §6 and the CLAUDE.md template's Git section, so `project-init` no longer adds it only to a public one. Each place in the kit that limits it to a public project: its question about the repository, the ACCEPTANCE template, and the notes that `release` writes.
  - `doc-review`: the search for an answered question's ID; a question about the specification that a review of the plan opens.
  - `phase-close`: the rows of other `Done` phases that the closed phase's work makes untrue, with CONTRACT.md §9; the closing entry's date; CI's result and its commit, from one command.
- **Done when:** the tests pass in CI on both systems and both Windows shells, and are shown able to fail; `release` is tried on the try repository, and a first release as the SPEC says; these are tried in new sessions: a public project started from a brief file, with kit feedback off, a private one, for its warning and for the rule on personal data, a review of the plan that opens a question about the specification, and the close of a phase whose work makes an earlier phase's row untrue; the checks pass.

#### P11 — Release 0.3.0

- **Goal:** 0.3.0 is released, tried on a project's second release. What P10's tries found is fixed first, so that the acceptance run and the phase's own release use it.
- **Covers:** `RL-3` as tried, what 0.2.0 lacks of `DS-2`, `CT-12`, `DO-17`, `RL-15`, what `WF-22`, `WF-32`, `WF-33`, `RL-12` and `NF-5` still lack, and the acceptance of every requirement 0.3.0 adds or changes. Settles `FB-105`, `FB-113` and `FB-128` to `FB-134`.
- **Scope:**
  - First, what P10's tries found:
    - `project-init`: the question's options are the choices still open, so a private project that stays local can keep its brief; the kinds of personal data seen in the brief, named before the question, and the warning that anyone with access to the repository sees it; CLAUDE.md's Git line naming a kept brief as the exception.
    - CONTRACT.md §11: the draft assumption of a choice that the user keeps open, which `doc-review` step 2 names too. §6 has held `NF-5`'s exception for a brief that the user keeps since P10.
    - `doc-review`: the handover rows for a phase that a review takes work from.
    - `check_docs.py`: a change log's order, and its newest version against the header. Tests for each.
    - `release`: the checks that the acceptance record waits for, made from the published release, downloaded again in a new session; their results recorded, a review whose result is the merge included; the handover's Status, current state, next step and prompt once the release is out.
  - Then the plugin's version, 0.3.0, so that the runs' sessions report the kit they load.
  - The acceptance run with the kit being built (PQ-4), and its findings (PQ-6).
  - The specification at 0.3.0: §2, §4.2, §4.8 and the In column. The README and the CHANGELOG, whose entry names the template wording that an existing project may want to copy, and what it should do once after updating: for 0.3.0, ask for a review of the assumptions, since earlier phases' decisions can still say `To review`. CLAUDE.md's Release section asks both of every release.
  - `ACCEPTANCE.md`, and the release, in the order `RL-4` sets: pull request, merge, `release`, then `phase-close`.
- **Done when:** the new tests pass in CI on both systems and both Windows shells, and are shown able to fail; `project-init` and `doc-review` are tried in new sessions on what P10's tries found, and `release` in the phase's own release; `v0.3.0` is tagged and published, the upgrade check passes in VS Code (User), and the phase is closed.

#### P12 — Plugin directory

- **Goal:** 0.4.0 is released, with a licence and what else Anthropic's plugin directory asks of a plugin, all but having no scripts. Publishing it there (`DS-5`) is frozen (P12 Q10).
- **Covers:** `DS-6`, `WF-34`, and the acceptance of every requirement 0.4.0 adds. Settles `FB-144` and `FB-145`.
- **Scope:**
  - What the directory's checks ask for and the plugin lacks: a licence, an icon, and a README in the plugin's folder.
  - The Software Directory Policy, clause by clause: what the kit does already, and what has to change in the skills, the documents and the repository's settings.
  - The skills in a project that isn't built with the kit: CONTRACT.md says how to tell, the seven skills that need a phase-kit project stop, and each description says when its skill applies.
  - The directory's local checks, run with this repository's own from then on.
  - The developer portal's validation, once, on the phase's branch. It found the limit on scripts.
  - `ACCEPTANCE.md`, and the release, in the order `RL-4` sets: pull request, merge, `release`, then `phase-close`.
- **Done when:** the directory's local checks pass; every clause of the policy that applies to the kit has its answer; the changed skills are tried in new sessions; `v0.4.0` is tagged and published; and the phase is closed.

### 5.3 Requirement coverage

Every requirement in the specification is assigned to a phase, to release 0.1.0, or to no phase yet.

| Requirements | Phases |
|---|---|
| `CT-1`–`CT-7`, `DO-1`, `DO-3`, `DO-5`, `DO-6`, `WF-2`, `WF-3`, `WF-5`, `GT-2`, `GT-3`, `TE-1`, `RL-1`, `LS-1`, `LS-3`, `EX-1`, `EX-2`, `NF-2`, `NF-3`, `NF-5`–`NF-7` | 0.1.0, built before this plan. P1's tests cover the scripts' part of them. What 0.2.0 still lacked of them (specification §4.8): `WF-5` in P7, `CT-1` in P8, `DO-6` and `EX-1` in P9, `CT-6`, `CT-7`, `TE-1`, `RL-1`, `DO-5`, `WF-2` and `NF-5` in P10; `CT-7` also in P7 (`FB-101`), and `NF-5` also in P11 (`FB-129`). |
| `NF-4`, `NF-8`, `KD-1` | P1 |
| `TE-2`–`TE-13`, `NF-1` | P2; `TE-6` also P6 (`FB-29`) |
| `CT-8`, `CT-9`, `WF-11`, `WF-16`, `DO-2`, `LS-2` | P3; `DO-2` also P7 (`FB-49`), `WF-16` also P8 (`FB-90`, `FB-100`), P9 (`FB-109`, `FB-112`) and P10 (`FB-125`) |
| `WF-4` | P3 (`WF-16`), P4 (`WF-12`, `RL-5`), P7 (`FB-50`) |
| `WF-6` | P2 (the CI wait), P4 (links, manual checks, one CI run) |
| `WF-7` | P3 (`WF-11`, `WF-16`), P4 (`RL-4`), P8 (`FB-54`, `FB-61`), P10 (`FB-122`, `FB-124`) |
| `WF-9`, `WF-10`, `WF-12`, `WF-14`, `WF-15`, `WF-17`, `RL-2`, `RL-4`–`RL-6`, `GT-1`, `GT-5`, `DO-9` | P4; `WF-9`, `WF-10` and `WF-12` also P7, `RL-2` also P10 |
| `DO-4` | P4 (`DO-9`), P5 (`DO-8`) |
| `WF-1`, `WF-13`, `DO-7`, `DO-8`, `DO-10`, `DS-1`, `DS-3`, `LS-4`–`LS-6`, `EX-8` | P5; `LS-6` also P8 (`FB-77`) and P10 (`FB-119`), `WF-1` also P10 (`FB-117`) |
| `DO-11` | P6 |
| `KD-2`, `KD-3`, `DS-2`, `WF-8`, `GT-4` | P6: the release and the register; `WF-8` and `GT-4` in the lifecycle run with the gates off. `DS-2` also P11 (`FB-105`, `FB-113`) |
| `DO-14`, `WF-24`, `WF-25`, `WF-28`, `WF-29`, `LS-7`, `DS-4` | P7 |
| `WF-19` | P7 (`phase-start`), P9 (`project-init`) |
| `WF-26`, `WF-27`, `WF-30`, `WF-31`, `GT-6`, `GT-8`, `LS-8`, `CT-11` | P8 |
| `DO-16` | P8 (the rule, and a merge's date), P10 (a release's date) |
| `WF-18`, `WF-20`–`WF-23`, `DO-12`, `DO-13`, `DO-15`, `GT-7`, `RL-14` | P9; `WF-22` also P11 (`FB-134`) |
| `CT-10`, `TE-14`, `RL-7`–`RL-13`, `WF-32`, `WF-33` | P10; `WF-32`, `WF-33` and `RL-12` also P11 (`FB-128`, `FB-129`, `FB-133`) |
| `RL-3` | P11: tried with the acceptance run's project, which plans its second release (PQ-4) |
| `CT-12`, `DO-17`, `RL-15` | P11 |
| `DS-6`, `WF-34` | P12 |
| `DS-5` | No phase yet: frozen (P12 Q10). P12 prepares it: the licence, the icon, the README, and the policy's answers |
| `EX-3`–`EX-7` | No phase yet: the first stack kit, when the next Android project starts (Q3) |

### 5.4 Pending wiring

Connections between phases left for later. `phase-close` adds each phase's items and marks those it completes; `phase-docs` gives a phase the items that are for it.

| ID | From | For | What | Status |
|---|---|---|---|---|
| W-1 | P1 | P2 | P1 measured that a bare `bash` isn't Git Bash on GitHub's Windows runners, so the 2 `deliberate_bugs.py` tests that need the test command to run are marked as expected to fail on Windows (`needs_the_test_command` in `tests/test_deliberate_bugs.py`). P2 finds Git Bash (D-3) and removes the marks. | Done (P2) |
| W-2 | P2 | P6 | The specification's §4.2 and §6 describe 0.1.0's scripts and name `wait_ci.sh`, which P2 replaced with `wait_ci.py`. P6 brings them to 0.2.0 with the release, as it does the README and the CHANGELOG. | Done (P6) |
| W-3 | P7 | P8 | `phase-docs` can bring a SPEC already written up to date (D-11), but nothing asks it to. P8 has `phase-close` find the phases that need it when a phase closes (`WF-26`). | Dropped: P8 builds both parts, once it has compared the options (v0.12) |

## 6. Working method

This project follows [phase-kit](https://github.com/davamix/phase-kit), contract 2: its CONTRACT.md defines the phase documents, the phase lifecycle, the git workflow, the review gates, the pending-wiring register and releases. CLAUDE.md sets which review gates are on.

### 6.1 Project rules

- **From P3 on, sessions load the kit being built.** Once this repository follows contract 2, the installed 0.1.0 stops on it (`CT-3`). Until then, the installed kit drives the work. The way to load the kit being built in the VS Code extension is measured in P1; in the CLI it is `claude --plugin-dir ./plugins/phase-kit`. In VS Code, the `phase-kit-dev` junction serves the main checkout's kit, so P3 is built in the main checkout, on its branch (P3 Q1). P2 follows it there, since P4 waits for P2: with one phase at a time, the junction serves the branch being built.
- **CLAUDE.md's phase rules apply to every phase:** each names the feedback items it settles; contract first; a changed skill is tried with `SK-1`; specification §4.3 decides where a piece belongs.
- **Tags come from Daniel's PC:** cloud sessions can't push them (CLAUDE.md's Release).

## 7. Skills and context

CLAUDE.md, loaded in every session, holds what every session needs. The kit's skills run the process. The project's own skills, in `.claude/skills/`, hold the procedures later phases repeat and the knowledge one kind of task needs; `phase-close` proposes them after each phase.

| ID | Skill | What it does | Status |
|---|---|---|---|
| SK-1 | `try-kit` | Builds a scratch project from the kit's templates in a temporary folder, and runs the kit being built on it: the checker, a skill's steps, a deliberate-bugs run. `session.py` starts a try in a new session (P7). `copy.py` makes a local copy of a GitHub repository, at a chosen moment, whose pushes stay on the PC (P8). `starts.py` shows which skill each phrase of a list starts, in a project of the kit's or in another (P12). Every phase that changes a skill or a script uses it. | Done (P1) |
| SK-2 | `kit-bugs` | Runs deliberate bugs on this repository's own tests. Until P2, it needs a `unittest` wrapper that prints `FAILED <test id>` (`FB-26`) and, on Windows, a runner that starts Git Bash; P2 removes both. | Done (P1) |
| SK-3 | `kit-checks` | Runs CLAUDE.md's Checks at once, side by side, from any shell, with the slow test file split, and counts the tests run against those defined. | Done (P7) |

## 8. Open questions

| # | Question | Draft assumption |
|---|---|---|

### 8.1 Answered questions

| # | Question | Decision |
|---|---|---|
| PQ-1 | Whether P6 moves exam-practice-simulator to contract 2 | Yes, with Daniel's go-ahead, on a branch of that repository, merged through a pull request there: the first real use of `CT-9`. |
| PQ-2 | Whether 0.2.0 still supports Python 3.9, past its end of life | Yes: `NF-2` stays, and CI tests 3.9 and the latest. |
| PQ-3 | Whether P2 and P3 run in parallel | Yes, as the kit's first try of `WF-8`: two sessions, each in its own worktree; P2 merges `main` into its branch once P3 is merged. As it turned out, P2 started after P3 was closed (v0.7), so P6 makes that first try (P6 Q4). |
| PQ-4 | What P11's acceptance runs | One run: Shelf Life's second release, 1.1.0, in `davamix/shelf-life-off`, where the review of 1.0.0 left one change and one assumption for later. Some of its sessions have the gates on and some off. With it, a short start of a new project with no GitHub repository, up to `phase-start`'s stop. Daniel's go-ahead covers the pushes, merges, tags and releases there: Claude manages `phase-kit-try`, `shelf-life-off` and `shelf-life-on` as its own (P8 Q2). |
| PQ-5 | Whether P9 and P10 run beside P7 and P8 | No: one phase at a time, in the order of their numbers. VS Code loads the kit of one checkout, every phase but P11 changes CONTRACT.md, and 0.2.0's acceptance already tried parallel phases. |
| PQ-6 | Which faults that 0.3.0's own tries find are fixed in 0.3.0 | As in P6 (its Q6): those that stop the lifecycle, give a wrong result or break a requirement 0.3.0 adds or changes, with Daniel's go-ahead. The others go into the feedback register for a later release. |

## 9. Change log

| Version | Date | Changes |
|---|---|---|
| 0.29 | 2026-12-24 | From P12's measurement in the developer portal, based on specification v0.29: the submission to the directory is frozen (P12 Q10). `DS-5` has no phase for now, and P12 ends with 0.4.0's release. |
| 0.28 | 2026-12-24 | From the P12 spec review, based on specification v0.28: P12 also covers `DS-6` and `WF-34`, and settles `FB-145` (P12 Q1 and Q2). |
| 0.27 | 2026-12-24 | For 0.4.0, based on specification v0.27, as Daniel asked: one phase, P12, which publishes the plugin in Anthropic's plugin directory. It covers `DS-5` and settles `FB-144`. |
| 0.26 | 2026-12-22 | A correction to v0.25, found while writing P11's SPEC: CONTRACT.md §6 has held `NF-5`'s exception for a brief that the user keeps since P10's T1, so P11 changes only §11 there. For `FB-129`, only CLAUDE.md's line in a project that keeps its brief still lacks it. |
| 0.25 | 2026-12-22 | Based on specification v0.25, from the triage of what P10's tries found, with Daniel's go-ahead for 0.3.0 (PQ-6): P11 first covers `CT-12`, `DO-17`, `RL-15` and what `WF-22`, `WF-32`, `WF-33`, `RL-12` and `NF-5` still lack, with changes to `project-init`, `doc-review`, `release`, `check_docs.py` and CONTRACT.md §6 and §11. It settles `FB-128` to `FB-134`. |
| 0.24 | 2026-12-20 | P10 also settles `FB-127`, found by its own tries (P10 Q4). |
| 0.23 | 2026-12-20 | From the P10 spec review, based on specification v0.24: P10's scope says where the warning about the brief goes (P10 Q1), and what happens to a private project's brief when nobody can answer (P10 Q2). |
| 0.22 | 2026-12-20 | Based on specification v0.23: P10 also settles `FB-126`, the rule on personal data and secrets for every project (`NF-5`). |
| 0.21 | 2026-12-20 | Based on specification v0.22: P10 also covers `WF-33`, the warning about the brief before the first commit. |
| 0.20 | 2026-12-20 | Based on specification v0.21, from the triage of what P9's tries and its close found, with Daniel's go-ahead for 0.3.0 (PQ-6): P10 also covers `WF-32` and parts of `DO-5`, `WF-1`, `WF-2`, `WF-7`, `WF-16`, `LS-6` and `NF-5`, with changes to `project-init`, `doc-review`, `phase-close` and the CLAUDE.md template, so it depends on P8 and P9 too. It settles `FB-115` to `FB-117`, `FB-119` to `FB-122`, `FB-124` and `FB-125`. |
| 0.19 | 2026-12-20 | From the P9 spec review, based on specification v0.20: P9 also settles `FB-114` (P9 Q2), and changes one line of the phase SPEC template (P9-D11). |
| 0.18 | 2026-12-20 | Based on specification v0.19, from the triage of what P8's tries and its close found, with Daniel's go-ahead for 0.3.0 (PQ-6): P9 also covers what `WF-16` and `DO-6` still lack, with a change to `phase-close`, so it depends on P8 too, and P11 covers one more line of `DS-2`. They settle `FB-109` and `FB-111` to `FB-113`. |
| 0.17 | 2026-12-19 | From the P8 spec review (P8 Q2): Claude manages the three private repositories used for tries as its own, so P11's SPEC needn't ask (PQ-4). |
| 0.16 | 2026-12-19 | From the P8 spec review (P8 Q1), based on specification v0.18: D-11 says what a close does about the phases built beside it. P8's scope follows, and P8 also changes what `WF-26` needs in `handover` (§5.1, §5.2). |
| 0.15 | 2026-12-19 | Based on specification v0.17, from the triage of P7's other findings: P8 also covers `WF-30`, `WF-31`, `GT-8` and part of `CT-1`, P10 part of `TE-1`, and P11 part of `DS-2`. They settle `FB-100`, `FB-102` to `FB-105`, `FB-107` and `FB-108`. P8's comparison also covers phases that are merged but not closed. |
| 0.14 | 2026-12-19 | Based on specification v0.16: P7 also settles `FB-101`, found by its own tries. |
| 0.13 | 2026-12-19 | From the P7 spec review, based on specification v0.15: P7 also covers `DS-4`, what the README says the kit needs. |
| 0.12 | 2026-12-19 | Review of 0.3.0's phases: PQ-4 to PQ-6 answered as drafted. What a close does about phases that run in parallel is settled in P8's SPEC, which compares `WF-26` as written with Daniel's proposal, to hold back their closes. So P8 builds all of `WF-26`, P7 none of it; D-11 is its starting point, and `W-3` is dropped. The plan is agreed. |
| 0.11 | 2026-12-19 | For 0.3.0, based on specification v0.14: five phases, P7 to P11, which settle the items accepted of `FB-40` to `FB-98`; D-10 and D-11; `W-3`; the coverage of the 32 new requirements, and of the 14 that 0.2.0 meets only partly; `RL-3` tried in P11. New questions PQ-4 to PQ-6. |
| 0.10 | 2026-12-12 | From the P6 spec review (P6 Q3 to Q5), based on specification v0.11: P2 and P3 never ran in parallel, so P6 tries `WF-8`, in the lifecycle run with the gates off (§5.2, §5.3, PQ-3). exam-practice-simulator's pull request is merged after the release. §2.1 lists the kit feedback file's template. |
| 0.9 | 2026-12-12 | Based on specification v0.10: P6 also covers `DO-11` and part of `TE-6`, and settles `FB-29` and `FB-30`, found in P5, as its first tasks. |
| 0.8 | 2026-12-11 | Based on specification v0.8: P2 also covers `TE-13` and settles `FB-28`, found in P3's deliberate bugs. |
| 0.7 | 2026-12-11 | After P3's close, Daniel's decision: P2 starts now, built in the main checkout like P3, and P4 waits for P2 to be done (§5.1, §6.1). P2's branch starts from `main` on contract 2. |
| 0.6 | 2026-12-11 | From the P3 spec review (P3 Q1 to Q3): a project's move to contract 2 is one commit on a `contract-2` branch, merged through a pull request (§2.3); the contract check, in the six skills that change a project's documents, offers the move (P3's scope); P3 is built in the main checkout, which the `phase-kit-dev` junction serves, and P2 in its own worktree (§6.1). |
| 0.5 | 2026-12-11 | From the P2 spec review (P2 Q1): D-3's `PHASE_KIT_BASH` overrides the path on every system, not only on Windows. |
| 0.4 | 2026-12-11 | Based on specification v0.7: P2 also covers `TE-12` and settles `FB-26`, and simplifies `SK-2`; P4 also covers `WF-17` and settles `FB-27`. |
| 0.3 | 2026-12-10 | Based on specification v0.6: P2 also covers `TE-11` and settles `FB-25`, found in the P1 spec review. |
| 0.2 | 2026-12-10 | First review: PQ-1 to PQ-3 answered as drafted. The plan is agreed. |
| 0.1 | 2026-12-10 | First draft, based on specification v0.5: the stack and decisions D-1 to D-9, the architecture with contract 2, six phases for 0.2.0 (P2 beside P3 to P5), the coverage of every requirement, one wiring item, one project skill and three open questions. |
