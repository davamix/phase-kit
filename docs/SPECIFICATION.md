# phase-kit — Specification

| | |
|---|---|
| **Status** | v0.31, agreed |
| **Last updated** | 2026-12-24 |
| **Releases** | 0.1.0 (2026-12-07, tag `v0.1.0`, commit `deb130c`), 0.2.0 (2026-12-15, tag `v0.2.0`, commit `955df78`), 0.3.0 (2026-12-23, tag `v0.3.0`, commit `921377c`), 0.4.0 (2026-12-24, tag `v0.4.0`, commit `8f833da`) |

This document describes *what* phase-kit is and does: its current state, its parts and their purpose, and the line between what belongs in the kit and what belongs in a stack kit, a project or one machine. Once it is agreed, it is the base for how the kit changes from one release to the next ([§4.6](#46-lifecycle-of-a-kit-change)).

It is a living document, like the specifications the kit produces: one specification for every release. [§2](#2-scope) says what each release holds, and [§10](#10-future-ideas) holds the ideas no release has taken yet.

How to read it:

- Every requirement has an ID (`CT-1`, `NF-3`, …). IDs are never reused. Discarded proposals keep their ID and are listed in [§9.2](#92-discarded-proposals).
- The **Source** column says where a requirement comes from:
  - **Requested**: asked for by Daniel, in a conversation or in a review.
  - **Agreed**: a proposal accepted, in review or by building and testing it.
  - **Proposed**: a suggestion waiting for review.
- The **In** column says which release delivers all of it, or `—` when no release has it yet. For a requirement that an earlier release met only partly, it is the release that settled the shortfall ([§4.7](#47-known-shortfalls-of-010), [§4.8](#48-known-shortfalls-of-020)).
- Unresolved points are listed in [§8](#8-open-questions), each with the assumption this version makes for now.
- The kit's own terms are defined in [§4.1](#41-glossary).

---

## Contents

1. [Purpose](#1-purpose)
2. [Scope](#2-scope)
3. [Target platform](#3-target-platform)
4. [Concepts](#4-concepts)
5. [Functional requirements](#5-functional-requirements)
6. [User interface](#6-user-interface)
7. [Non-functional requirements](#7-non-functional-requirements)
8. [Open questions](#8-open-questions)
9. [Decisions](#9-decisions)
10. [Future ideas](#10-future-ideas)
11. [Change log](#11-change-log)

---

## 1. Purpose

phase-kit is a Claude Code plugin that standardises how Daniel starts and builds projects implemented with Claude. A project goes from a short brief to a specification, then to an implementation plan cut into phases. Each phase gets a self-contained SPEC and a HANDOVER that any new session can continue from. The kit's skills run each step, and review gates decide where Claude stops for the user: at every step, or only where the user chooses. The same structure supports three ways of working: one phase at a time with a review after each, several phases in parallel, or a whole release end to end.

It comes from two Android apps built this way before the kit existed, [workout-timer](https://github.com/davamix/workout-timer) and [pills-reminder](https://github.com/davamix/pills-reminder). Their documents, skills and lessons were generalised into the kit. The first project built with it, [exam-practice-simulator](https://github.com/davamix/exam-practice-simulator), a TypeScript web app, went from its brief to release 1.0.0 in four phases with kit 0.1.0, and recorded 24 problems for the kit to fix ([§4.7](#47-known-shortfalls-of-010)).

The kit is the process, not the technology: it knows nothing about a language, a framework, a build tool, a test runner or a device. What a stack needs comes from the project or from a stack kit, a separate plugin for that stack ([§4.3](#43-rules)). It isn't a code generator, a project template for one stack, or an issue tracker.

## 2. Scope

### In 0.1.0

- One contract, CONTRACT.md, for every project's documents, IDs, statuses, review gates, git rules, lifecycle, pending wiring, lessons and releases, checked by `check_docs.py`.
- Templates for the brief, CLAUDE.md, the specification, the plan, and each phase's SPEC, HANDOVER and acceptance record.
- Nine skills for the whole lifecycle, from the brief to the release ([§6](#6-user-interface)).
- Six review gates, set in one line of the project's CLAUDE.md.
- A CLAUDE.md budget, and a review after each phase that sorts lessons by who needs them.
- A single register for pending wiring between phases.
- A runner for deliberate bugs that works with any test command, and a script that waits for a commit's CI.
- Distribution as a plugin marketplace on GitHub.

### In 0.2.0

- **The first feedback round,** triaged in the [feedback register](FEEDBACK.md) as `FB-1` to `FB-24`, with `FB-25` to `FB-39` and `FB-83` found while 0.2.0 was built ([§4.7](#47-known-shortfalls-of-010)): the deliberate-bugs runner (`TE-3` to `TE-13`), the workflow's gaps (`WF-9` to `WF-17`), the checker (`CT-8`, `CT-9`), the templates (`DO-7` to `DO-11`), the gates' description (`GT-5`) and what they leave to review (`GT-4`), releases (`RL-4` to `RL-6`), installing (`DS-3`), and Windows (`NF-1`).
- **An optional kit feedback file** in each project, on by default (`LS-5`, `LS-6`), and notes for the user level (`EX-8`).
- **The kit's repository on its own contract** (`KD-1` to `KD-3`), with tests for its scripts on Windows and Linux (`NF-4`) and LF line endings (`NF-8`).
- **Contract version 2,** for one new required section, "For later phases", in each handover (Q7, `WF-16`). A project on contract 1 moves to it as `CT-9` says.

### In 0.3.0

- **What P6 found by running the whole lifecycle,** triaged in the [feedback register](FEEDBACK.md) as `FB-40` to `FB-98`. Most are steps that nobody had defined:
  - **Starting a project and reviewing its documents:** `WF-18` to `WF-23`, `DO-12`, `DO-13`.
  - **Phase SPECs, and what they measure:** `WF-24`, `WF-25`, `DO-14`.
  - **Building and closing a phase:** `WF-26` to `WF-29`, `DO-15`, `DO-16`, `LS-7`, `LS-8`.
  - **Review gates:** `GT-6`, `GT-7`.
  - **Releases, and changes after one:** `RL-7` to `RL-14`.
  - **The contract, the checker and the bug runner:** `CT-10`, `CT-11`, `TE-14`.
- **What P7's tries found,** triaged as `FB-99` to `FB-108`: a branch that is missing and an answer that contradicts CLAUDE.md (`WF-30`, `WF-31`), and which gate a SPEC's change follows (`GT-8`).
- **What P8's tries and its close found,** triaged as `FB-109` to `FB-113`: which rows "For later phases" holds, and which a close carries on (`WF-16`), the order of a change log (`DO-6`), and what a project does once after updating (`DS-2`).
- **What P9's tries and its close found,** triaged as `FB-115` to `FB-125`: what happens to a brief given as a file (`WF-32`, `WF-33`), the interface texts that Claude words (`WF-1`), and the rows for later phases that a phase's work makes untrue (`WF-16`).
- **Personal data and secrets,** from Daniel's review of `WF-32`, as `FB-126`: the rule against them holds for private projects too, and says where they go instead (`NF-5`).
- **What P10's tries found,** triaged as `FB-128` to `FB-134`: the personal data in a brief that a private project keeps (`WF-33`), a choice that the user keeps open (`DO-17`), the order of a change log, checked (`CT-12`), what a release checks and records once it is published (`RL-12`, `RL-15`), and the handover rows of a phase that a review takes work from (`WF-22`).
- **What P11's acceptance run found in 0.3.0 itself,** triaged as `FB-139` and `FB-140`, two faults: a last phase's done criteria let a row of the acceptance record wait for a check made after the merge (`RL-1`), and `release` gives each item taken without review in full (`RL-10`). What else P11 found waits in [§10](#10-future-ideas).
- **What the kit needs,** said in the README before its install steps (`DS-4`).
- **0.2.0's shortfalls,** against requirements it already has ([§4.8](#48-known-shortfalls-of-020)).
- **The contract stays at version 2:** no section, column or ID that existing projects would have to add.

### In 0.4.0

- **A licence** (`DS-6`), and what else the plugin lacked by the checks and the policy of Anthropic's plugin directory: an icon, a README in its own folder, a privacy statement and a security contact. Triaged in the [feedback register](FEEDBACK.md) as `FB-144`. The plugin installs from this marketplace (`DS-1`): publishing it in the directory (`DS-5`) waits ([§10](#10-future-ideas)).
- **A project that isn't built with the kit** (`WF-34`), triaged as `FB-145`: a plugin installed for the user, or on their Claude account, loads in every project.
- **The contract stays at version 2,** and no template changes.

### Out of scope

Until a release plans it here:

- Publishing in Anthropic's plugin directory (`DS-5`), frozen on 2026-12-24 ([§10](#10-future-ideas)).
- Anything that names a stack in the core: it goes to a stack kit, the project or the user level (`EX-1`).
- Version control systems other than git, code hosts other than GitHub, projects with no repository there (`WF-19`), and coding agents other than Claude Code.
- Migrating the projects built before the kit (workout-timer, pills-reminder): they keep their own skills.
- Writing a stack kit before a project on that stack needs it (`EX-7`).

## 3. Target platform

- **Claude Code** with plugin support. Used so far from the **VS Code extension** on Windows; the CLI and the desktop app load the same plugins. A cloud session on claude.ai has the plugin only when it is added to the account; not tried.
- **Windows 11 first,** from Git Bash and from PowerShell 7, as on Daniel's PC. macOS and Linux are supported too. Kit 0.1.0's scripts were tested on Linux when they were written, and used on Windows by exam-practice-simulator (2026-12-07 to 2026-12-09), which found where they fail there (`KF-1`, `KF-10`). Since 0.2.0, their tests run in CI on Linux, and on Windows from Git Bash and from PowerShell, with Python 3.9 and the latest (`NF-1`, `NF-4`).
- **Python 3.9 or later,** standard library only, for the scripts. On Windows the command is `python`; `python3` can be a Store shortcut there.
- **git,** and the **GitHub CLI** (`gh`) signed in, for pull requests, CI and releases. CI runs on **GitHub Actions**.
- **Projects** of any stack. So far: two Android apps in Kotlin and Compose (before the kit) and one web app in TypeScript with Vite, Vitest and Playwright (with 0.1.0).

## 4. Concepts

### 4.1 Glossary

| Term | Meaning |
|---|---|
| **Kit** or **core kit** | The `phase-kit` plugin: the process, with no knowledge of any stack. |
| **Contract** | CONTRACT.md: the one definition of a project's documents, IDs, statuses, gates and rules. It has its own version number. |
| **Project** | A repository built with the kit. It records the contract version it follows. |
| **Phase** | One part of a project's plan, with its own folder, SPEC.md, HANDOVER.md, branch and pull request. |
| **Release** | A version of a project, made of one or more phases. |
| **Review gate** | A point where Claude stops until the user has reviewed. Each of the six can be on or off. |
| **Assumed** | An answer, proposal or decision Claude took without review because a gate was off. The user can review it later. |
| **Pending wiring** | A connection between phases left for later, registered in the plan as `W-n`. |
| **Lesson** | Something a phase taught that a later session needs. |
| **Stack** | The language, framework, build tool, test runners, target devices and their tools that a project uses. |
| **Stack kit** | A separate plugin with what projects on one stack need: `android-compose-kit`, `dotnet-winui-kit`. None exists yet. |
| **Project skill** | A skill in one project's `.claude/skills/`. |
| **User level** | What Claude Code loads for every project on one machine: the user's `~/.claude/CLAUDE.md`. |
| **Kit feedback file** | A project's `docs/PHASE_KIT_FEEDBACK.md`, where its sessions record what is wrong with the kit, if the project keeps one (`LS-6`). |
| **Feedback round** | The problems one project found in the kit, recorded while it was built. The first is exam-practice-simulator's kit feedback file, with items `KF-1` to `KF-24`. |
| **Feedback register** | The kit's `docs/FEEDBACK.md`, where every item of every feedback round is triaged (`KD-2`). |

### 4.2 Structure

Four layers, from the most general to the most specific. Each piece of knowledge lives in exactly one of them ([§4.3](#43-rules)).

```
Marketplace: davamix/phase-kit (this repository)
├── phase-kit                       the core kit: the process
│   ├── CONTRACT.md                 the rules every project follows
│   ├── templates/                  the documents a project gets
│   ├── skills/                     the lifecycle, as nine skills
│   └── scripts/                    checks and helpers the skills run
└── <stack>-kit (none yet)          one plugin per stack, depending on phase-kit

Project: one repository built with the kit
├── CLAUDE.md                       what every session needs, within its budget
├── docs/                           specification, plan, phases/PN-<name>/
└── .claude/skills/                 the project's own skills

User level: one machine
└── ~/.claude/CLAUDE.md             notes about that machine, for every project on it
```

The parts of release 0.4.0:

| Part | Files | Purpose |
|---|---|---|
| Marketplace manifest | `.claude-plugin/marketplace.json` | Makes this repository a marketplace that Claude Code can add and install from. |
| Plugin manifest | `plugins/phase-kit/.claude-plugin/plugin.json` | The plugin's name, version, licence and repository, and the addresses of its documentation, support and privacy statement. `phase-close` reads the repository to file kit feedback. |
| The plugin's own files | `plugins/phase-kit/README.md`, `LICENSE`, `.claude-plugin/icon.png` | What an install carries of them: what the kit is and needs, what it runs, writes and sends, the licence (`DS-6`), and the icon. |
| Contract | `CONTRACT.md` | The single definition of the documents, their required sections (as blocks the checker reads), IDs, statuses, review gates, git rules, lifecycle, pending wiring, lessons and releases, how to tell a phase-kit project from any other (`WF-34`), and how a project on an older contract moves to the current one (its §12). |
| Brief template | `templates/BRIEF.md` | What a good brief says, for `project-init`. |
| CLAUDE.md template | `templates/PROJECT_CLAUDE.md` | A project's CLAUDE.md, with the sections the skills read: Process (contract version, gates, kit feedback, budget), Commands, Checks, Phase rules, Release, Environment. Not named CLAUDE.md, so Claude Code doesn't load it as instructions in this repository. |
| Document templates | `templates/SPECIFICATION.md`, `IMPLEMENTATION_PLAN.md` | The living specification and plan. |
| Phase templates | `templates/phase/SPEC.md`, `HANDOVER.md`, `ACCEPTANCE.md` | One phase's specification, its progress with the prompt that continues it, and a release's acceptance record. |
| Kit feedback template | `templates/PHASE_KIT_FEEDBACK.md` | A project's kit feedback file, when it keeps one (`LS-5`). |
| Skills | `skills/<name>/SKILL.md` | The lifecycle: [§6](#6-user-interface) lists them. |
| Document checker | `scripts/check_docs.py` | Checks a project, or the kit's templates, against the contract, its change logs' order and a merge's leftover conflict markers included, and lists what was assumed. |
| Deliberate-bugs runner | `scripts/deliberate_bugs.py` | Applies one bug at a time, runs the tests, restores the file, and names the tests that caught it, with the first line of each failure. Writes the results to a file too. |
| CI wait | `scripts/wait_ci.py` | Waits for every GitHub Actions run of one commit. |
| Repository files | `README.md`, `CHANGELOG.md`, `LICENSE`, `PRIVACY.md`, `SECURITY.md`, `CLAUDE.md`, `.gitignore`, `.gitattributes` | Install and use; release notes; the licence, the same as the plugin's; the privacy statement; how to report a vulnerability; the guide for working on the kit; LF line endings in every checkout (`NF-8`). |
| The kit's documents | `docs/` | This specification, the plan, the feedback register and one folder per phase (`KD-1`, `KD-2`). |
| Tests | `tests/` | The scripts' tests, run as users run the scripts, and the sample project they check. The tests of the plugin's own files, and of what its skills say of other projects. Outside the plugin, so installs don't carry them. |
| CI | `.github/workflows/ci.yml` | The tests on Linux, and on Windows from Git Bash and from PowerShell, with Python 3.9 and the latest (`NF-1`, `NF-4`). |

### 4.3 Rules

Where a piece of knowledge, a procedure or a fix belongs:

1. **The core test.** A piece belongs in the core kit only if it would read the same in a project on any stack, on any machine. It names no language, framework, build tool, test runner, device or vendor tool. Open formats and the platform the kit is built on are fine: Markdown, git, GitHub, Python for the kit's own scripts, JUnit XML and TRX as test report formats, and the common console formats from which the deliberate-bugs runner reads failing tests (`TE-2`, `TE-12`).
2. **The stack test.** A piece that is the same for every project on one stack, but not for other stacks, belongs in that stack's kit. Until the stack kit exists, it is a project skill, marked `Stack candidate` in the project's plan §7.
3. **The machine test.** A piece that is true for every project on one machine, whatever the stack (its shell, its paths, how a tool behaves there), belongs at the user level, in `~/.claude/CLAUDE.md`. It doesn't go into the kit or into each project.
4. **The project test.** Everything else is the project's: CLAUDE.md if every session needs it and it fits the budget, otherwise a project skill or the phase documents (contract §9).
5. **The seams.** The core reaches stack- and project-specific work only through named places: CLAUDE.md's Commands, Checks, Phase rules, Release and Environment sections, and skills that the project or a stack kit provides. A core skill may say "the project's device skill, if there is one", but never names one.
6. **A stack kit adds, it doesn't change.** It adds skills and the content of those seams. It never changes the contract, replaces a core skill or adds a required section.
7. **A fault in the core is fixed in the core,** even when only one environment or stack shows it. If the core's own code assumed something about a stack or a machine, removing the assumption is a core fix. Only the stack's or machine's knowledge stays outside.

### 4.4 Example

Five lessons from exam-practice-simulator, sorted by the rules above:

| Lesson | Same on any stack? | Same on any machine? | Goes to |
|---|---|---|---|
| `deliberate_bugs.py` starts a bare `bash`, which is WSL's launcher on Windows (`KF-1`) | Yes | No, but the fault is the kit's own code (rule 7) | Core: find Git Bash explicitly |
| Vitest writes test names only with `--reporter=junit --outputFile.junit=<file>` | No | Yes | Project's Commands, then a web stack kit |
| Claude's Bash tool turns `\\` into `\` in heredocs | Yes | No | User level |
| App checks count only on the built file, opened in Edge | No | Yes | Project's Phase rules |
| Pull request descriptions need full addresses, not relative links (`KF-5`) | Yes | Yes | Core: the `handover` template |

### 4.5 Candidates for stack kits

What the three projects have that a stack kit could hold. A stack kit is written from these when the next project on that stack starts (`EX-7`).

| Piece | Found in | Stack kit | Why it isn't core |
|---|---|---|---|
| Device driver: build, install, launch, read the screen, screenshots, logs, Doze | pills-reminder `phone`, workout-timer `tablet` | `android-compose-kit`, its generic part; each device's quirks stay in the project | adb, Gradle, Android |
| Screen gallery: every state of a screen as screenshots, at two font scales | pills-reminder `screen-gallery` | `android-compose-kit` | Compose's test harness |
| Release build: signed APK, its signature and manifest checks | pills-reminder `release`, `compare-manifests.sh` | `android-compose-kit`, for CLAUDE.md's Release section; the core `release` skill keeps the generic steps | APK signing tools |
| Compose and instrumented-test pitfalls | pills-reminder's CLAUDE.md | `android-compose-kit`, as a knowledge skill | Compose, the Android test runner |
| Deliberate bugs: report folder, the instrumented runner's exit code | pills-reminder | `android-compose-kit` | Gradle, `am instrument` |
| Foundation: project skeleton, version catalog, CI with the SDK | workout-timer and pills-reminder P1 | `android-compose-kit`, as a `foundation` skill | Gradle |
| Vitest and Playwright report options, waits on a busy PC, single-file build | exam-practice-simulator's CLAUDE.md | A web kit, if a second web project comes (Q3) | Vitest, Playwright, Vite |
| Test reports, packaging and signing, launching and capturing a window | No project yet | `dotnet-winui-kit`, after its first project | `dotnet test`, MSIX, WinUI |

At the user level, from the same projects: the Bash tool and backslashes, VS Code starting a shell in `f:\` instead of `F:\`, Python's command on Windows.

### 4.6 Lifecycle of a kit change

How a problem found in a project becomes a release of the kit (Q1, `KD-1` to `KD-3`):

1. A project that keeps a kit feedback file records the problem when it is found, with the next `KF-n`: what happened, the cause, a suggested change (`LS-5`). A project that doesn't keep one records nothing (`LS-6`).
2. The kit triages each feedback round in its feedback register, `docs/FEEDBACK.md`: each item's group (core fault, process gap, environment, stack, wording), the decision (accept, reject, defer, not the kit), and the requirements it becomes.
3. Accepted items become requirements in this specification, through `doc-review`.
4. `plan-draft` adds the next release's phases to the kit's plan, and they are built like any project's.
5. The release raises the plugin's version, and the contract's when existing projects' documents would have to change.

### 4.7 Known shortfalls of 0.1.0

From exam-practice-simulator's [feedback round](https://github.com/davamix/exam-practice-simulator/blob/main/docs/PHASE_KIT_FEEDBACK.md), grouped by what causes them. The [feedback register](FEEDBACK.md) triages each item, as `FB-1` to `FB-24`, and names the requirements it becomes.

| Group | Items | Requirements affected |
|---|---|---|
| Core faults: wrong on any stack and machine | KF-2, KF-3, KF-4, KF-5, KF-14, KF-21, KF-22 | `TE-2`, `WF-6`, `DO-4`, `GT-1` |
| Process gaps: no step defined | KF-6, KF-7, KF-8, KF-9, KF-13, KF-16, KF-19, KF-23, KF-24 | `DO-2`, `WF-1`, `WF-4`, `WF-6`, `WF-7`, `RL-2`, `LS-4`, `LS-5`, `LS-6`, `GT-1` |
| Core assumptions a Windows machine exposed | KF-1, KF-10 | `TE-2`, `NF-1` |
| Core assumptions a stack exposed | KF-11, KF-12, KF-20 | `TE-2` |
| Onboarding and wording | KF-15, KF-17 | `WF-1`, `DS-1` |
| Process weight, an idea | KF-18 | — |

Three more came from P1, the first phase of the kit built with itself:

- `FB-25`, found while its SPEC was reviewed, an assumption that Python exposed: after a bug, Python's bytecode cache can go on serving the bug's code once the file is restored, since it checks only the file's size and its modification time in whole seconds (`TE-1`).
- `FB-26`, from its deliberate bugs, another assumption Python exposed: the runner takes `unittest`'s summary line, `FAILED (failures=1)`, for a failing test's name, and has no way to name `unittest`'s tests (`TE-2`).
- `FB-27`, from its close, a process gap: `handover` always creates the pull request, even when the phase opened it early as a draft so that CI runs while it is built (`WF-6`).

One more came from P3's deliberate bugs:

- `FB-28`, a core fault: the runner keeps a blank line that ends a bugs file's `new` block as part of the bug's text. A bug that changes part of a line then splits it, and the syntax error that follows counts as a catch (`TE-1`).

Two more came from P5:

- `FB-29`, from its deliberate bugs, an assumption `unittest` exposed: when a test has a docstring, the runner shows "(no message)" instead of the first line of its failure (`TE-6`).
- `FB-30`, from its tries, a process gap: CLAUDE.md's status line says "plan draft" until the first release, since no skill changes it in between (`DO-11`).

Nine more came from P6, which ran the whole lifecycle on two invented projects before the release: `FB-31` to `FB-39`. The checker misread a table row with a backslash in code, and couldn't find every item taken with a gate off (`GT-4`); a release's last SPEC didn't list the release's requirements with their tests (`RL-1`); phases in parallel had no rule for a refused push to `main` (`WF-8`); the runner misread Windows output (`TE-6`); and four smaller ones, about releases, a template and the move to contract 2. Trying those fixes gave one more, `FB-83`, a process gap: after a project's move to a newer contract, the branch of a phase in progress stays on the older one, and the skills stop there (`CT-9`).

Release 0.2.0 settles every item listed here.

### 4.8 Known shortfalls of 0.2.0

From P6, which ran the whole lifecycle on invented projects before the release. The [feedback register](FEEDBACK.md) triages each item, as `FB-40` to `FB-98`; `FB-99` to `FB-108` came later, from P7's tries, `FB-109` to `FB-113` from P8's tries and its close, `FB-114` from P9's SPEC, `FB-115` to `FB-125` from P9's tries and its close, and `FB-126` from Daniel's review of `WF-32`. Most become new requirements, listed in [§2](#2-scope). These fall short of a requirement 0.2.0 already has:

| Requirement | Shortfall | Item |
|---|---|---|
| `CT-1` | The contract doesn't define a task's statuses. | `FB-108` |
| `CT-6` | `--list-assumed` cuts each item at 200 characters. | `FB-74` |
| `CT-7` | `release` doesn't run `check_docs.py` on what it records, nor `phase-docs` after a SPEC's review. | `FB-98`, `FB-101` |
| `DO-2` | A link in quoted text breaks in the phase's folder. | `FB-49` |
| `DO-5` | A review of the plan can open a question about the specification, and nothing says which document gets it, or that it comes before the next phase's documents. | `FB-121` |
| `DO-6` | Nothing says in which order a change log goes. | `FB-111` |
| `WF-1` | `project-init`'s report doesn't ask the user to read the interface texts that Claude worded, though they are fixed once agreed. | `FB-117` |
| `WF-2` | When `doc-review` answers a question, links to it can still lead to the open questions, and text can still say "proposed". | `FB-120` |
| `WF-4` | After a SPEC's review, its handover still says that the SPEC waits for it. | `FB-50` |
| `WF-5` | `phase-start` gives no commit message for the handover's status. | `FB-89` |
| `WF-7` | A closed phase's "How to verify" can still name its branch, and the plan's last phase has no case. Nothing says whether the closing session-log entry has the merge's date or the close's, and the command for CI's result doesn't give its commit. | `FB-54`, `FB-61`, `FB-122`, `FB-124` |
| `WF-9` | The plan and the specification link to `main`, even in a pull request that changes them. | `FB-80` |
| `WF-10` | A check made another way than the SPEC says, and accepted, has no place. | `FB-53` |
| `WF-12` | An assumption is marked answered before it is measured, and nothing says whether the change log mentions the assumptions of a SPEC taken as ready. | `FB-47`, `FB-87` |
| `WF-16` | Two steps of `phase-close` add rows to "For later phases", and it isn't clear which owns them. `phase-docs` skips a phase that is merged but not closed without a word. A row for one phase is never read again once that phase is `Done`, though it can still hold, and many rows for `Any` repeat what the code says. Nobody corrects a row that a later phase's work makes untrue. | `FB-90`, `FB-100`, `FB-109`, `FB-112`, `FB-125` |
| `TE-1` | `deliberate-bugs` records the bugs in a log entry per task, which the handover doesn't have, and doesn't say whether an unexpected exception that the bug causes is a catch. | `FB-107` |
| `RL-1` | The acceptance record has no result for a check still to come, and no place for a discarded requirement. | `FB-58` |
| `RL-2` | `release` doesn't say that its steps before the tag may run before the go-ahead. | `FB-66` |
| `LS-6` | `phase-close` offers to file issues even when CLAUDE.md's line says to file none. With kit feedback off, the CLAUDE.md template's Git section still names the file. | `FB-77`, `FB-119` |
| `EX-1` | The plan template's and `plan-draft`'s examples of shared files are an app's, and two more examples name one stack's tools: `adb` in `project-init`, and Gradle in the CLAUDE.md template. | `FB-45`, `FB-114` |
| `DS-2` | The CHANGELOG doesn't say which template wording an existing project may want to copy, or what it should do once after updating. | `FB-105`, `FB-113` |
| `NF-5` | `project-init` commits the brief as it is, and can write a tool's path that holds the user's name into CLAUDE.md, in a public project too. Only a public project gets the rule against personal data and secrets, and nothing says where they go instead. | `FB-115`, `FB-116`, `FB-126` |

Release 0.3.0 settles every item listed here.

## 5. Functional requirements

Requirements are grouped by area. Each area has its own ID prefix:

| Prefix | Area |
|---|---|
| `CT` | §5.1 Contract and checks |
| `DO` | §5.2 Documents and templates |
| `WF` | §5.3 Workflow skills |
| `GT` | §5.4 Review gates |
| `TE` | §5.5 Test evidence |
| `RL` | §5.6 Releases |
| `LS` | §5.7 Lessons and context |
| `EX` | §5.8 Layers and stack kits |
| `DS` | §5.9 Distribution and versions |
| `KD` | §5.10 Developing the kit |

### 5.1 Contract and checks

| ID | Requirement | Source | In |
|---|---|---|---|
| CT-1 | One file, CONTRACT.md, defines a project's documents and their required sections, the IDs, the statuses, the review gates, the git rules, the lifecycle, the pending-wiring register, where lessons go and how releases work. | Requested | 0.3.0 |
| CT-2 | The contract has a version of its own, separate from the plugin's. It changes only when existing projects' documents would have to change to keep working with the skills. | Agreed | 0.1.0 |
| CT-3 | A project records the contract version it follows in CLAUDE.md and in the plan's header. A skill stops when it differs from the installed kit's. | Agreed | 0.1.0 |
| CT-4 | The required headings, header rows and table columns are written once, as blocks in CONTRACT.md, and the checker reads them from there. | Agreed | 0.1.0 |
| CT-5 | `check_docs.py` checks a project's structure, IDs, phase folders and statuses, dependencies, requirement coverage, pending-wiring register, contract version, review gates and CLAUDE.md budget. It exits 1 on an error. | Agreed | 0.1.0 |
| CT-6 | `check_docs.py --templates` checks the kit's own templates against the contract, and `--list-assumed` lists what was taken without review, each item whole. | Agreed | 0.3.0 |
| CT-7 | Every skill that changes a document runs `check_docs.py` and fixes every error before committing. | Agreed | 0.3.0 |
| CT-8 | `check_docs.py` warns about a question still open in the SPEC of a `Done` phase. | Agreed | 0.2.0 |
| CT-9 | When a project follows an older contract than the installed kit's, the skills stop and offer to move it to the current one, and do so only with the user's go-ahead. CONTRACT.md lists what each contract version changed and how a project moves to it. For contract 2, each HANDOVER.md gets its "For later phases" section, filled for `Done` phases from what their documents leave for later. | Agreed | 0.2.0 |
| CT-10 | `check_docs.py` reports an error for each line that starts with a merge's conflict marker, `<<<<<<<` or `>>>>>>>`. | Agreed | 0.3.0 |
| CT-11 | A project's move to any newer contract runs CLAUDE.md's Checks before its pull request opens, and is merged only once the newer kit is installed where the project is worked on. Its stop before the commit shows the user what the move writes, so it holds even when a go-ahead given before included the commit. | Agreed | 0.3.0 |
| CT-12 | `check_docs.py` reports an error when a change log's versions don't run one way throughout, newest first or oldest first, or when its newest version isn't the one in the document's header. | Agreed | 0.3.0 |

### 5.2 Documents and templates

| ID | Requirement | Source | In |
|---|---|---|---|
| DO-1 | A project has one living specification and one living plan for every release, and one folder per phase with its SPEC.md and HANDOVER.md. | Requested | 0.1.0 |
| DO-2 | A phase's SPEC.md quotes the requirement text, plan decisions and earlier phases' lessons it needs, so a session reads only CLAUDE.md and that phase's two documents. A link in quoted text leads to the right place from the phase's folder. | Requested | 0.3.0 |
| DO-3 | Each HANDOVER.md starts with a prompt that starts or continues its phase in a new session. | Requested | 0.1.0 |
| DO-4 | The templates live in the kit, and projects don't copy them. | Agreed | 0.2.0 |
| DO-5 | The specification comes before the plan, and the plan before a phase SPEC. A change is made in the highest document it touches, then flows down. | Requested | 0.3.0 |
| DO-6 | Each document counts its own versions, v0.1, v0.2, …, across releases. Status changes, ticked criteria and register updates need no new version. A change log has its newest version first; a document that already has another order keeps it. | Agreed | 0.3.0 |
| DO-7 | A project's README has no status of its own. It links to plan §5.1, so no skill has to keep it current. | Agreed | 0.2.0 |
| DO-8 | The specification template names the plan as plain text; `plan-draft` turns it into a link once the plan exists. | Agreed | 0.2.0 |
| DO-9 | The handover's prompt describes each gate it mentions as a condition ("if the `deviation` gate is on"), never as if it were on. | Agreed | 0.2.0 |
| DO-10 | `project-init` writes a `.gitattributes` that keeps line endings stable without choosing them for a stack: `* text=auto` and `*.sh text eol=lf`. P1, or a stack kit, adds the stack's rules. | Agreed | 0.2.0 |
| DO-11 | The status line of a project's CLAUDE.md says which releases are out, and names the one being built when `project-init` or `release` knows it. It points to plan §5.1 for the phases' status, and for a next release planned later. It gives no document's status or version, so only `project-init` and `release` write it. | Agreed | 0.2.0 |
| DO-12 | A requirement's Source says who decided what it says, its numbers included. A number that Claude adds to a quality the user asked for in words makes the requirement `Proposed` until the user reviews it. An answer that leaves a choice to Claude's recommendation gives `Agreed`. | Agreed | 0.3.0 |
| DO-13 | The templates fit a project of any kind. The specification template says to rename the first column of §6's table in a project without screens, such as to Command or File. The shared files that the plan template and `plan-draft` give as examples are ones any project can have. | Agreed | 0.3.0 |
| DO-14 | A measured result in a phase SPEC says how it was observed: the command or the steps, the environment and the date. | Agreed | 0.3.0 |
| DO-15 | The commands in a project's CLAUDE.md run from the repository's root, unless their row names another folder. The template says so. | Agreed | 0.3.0 |
| DO-16 | A date in a project's documents is the user's local date, a merge's and a release's included, though GitHub gives those in UTC. | Agreed | 0.3.0 |
| DO-17 | When the user keeps a choice open on purpose, its question's draft assumption is what the documents say now, and the question says that it isn't a recommendation. The idea waits in the question, and goes to specification §10 only if the user puts it off to a later release. | Agreed | 0.3.0 |

### 5.3 Workflow skills

| ID | Requirement | Source | In |
|---|---|---|---|
| WF-1 | `project-init` turns a brief into specification v0.1, CLAUDE.md and a README. It asks, in one round, only what the brief leaves open, and whether to keep a kit feedback file (`LS-6`). It lists the remaining open points as questions with draft assumptions. Its report lists the interface texts that Claude worded in specification §6, for the user to read: they are fixed wording once the specification is agreed. | Agreed | 0.3.0 |
| WF-2 | `doc-review` applies a review round to the specification or the plan: answers, accepted, changed and discarded proposals, new requirements, a new version and change-log row, committed to `main`. | Requested | 0.3.0 |
| WF-3 | `plan-draft` writes the plan from the agreed specification, and adds a later release's phases to it. | Agreed | 0.1.0 |
| WF-4 | `phase-docs` writes a phase's SPEC.md and HANDOVER.md, applies their review, and changes a SPEC during implementation. | Requested | 0.3.0 |
| WF-5 | `phase-start` loads one phase, checks its dependencies and sets up its branch or worktree. | Requested | 0.3.0 |
| WF-6 | `handover` ends a session: the checks from CLAUDE.md, the handover, commit and push. When the done criteria pass, it opens the pull request and waits for CI on its commit. | Requested | 0.2.0 |
| WF-7 | `phase-close` closes a merged phase on `main`, updates the pending-wiring register, and reviews what the phase taught. When every phase in the plan is `Done`, it says so, and that the next release starts with `doc-review`. | Requested | 0.3.0 |
| WF-8 | Phases can run in parallel: package ownership, fakes, pending wiring and worktrees keep them apart, and status changes go straight to `main`. | Agreed | 0.1.0 |
| WF-9 | Links in a pull request's description are full addresses on the code host, never relative paths. A file that the pull request changes links to its branch, and any other to `main`. | Agreed | 0.3.0 |
| WF-10 | Each manual check in a phase SPEC says who makes it, Claude or the user, and when: before the pull request, or during its review. `handover` asks for the user's checks that come before the pull request, and waits for them (Q6). A check made another way than the SPEC says, and accepted by the user, is recorded with how it was made and that they accepted it. | Agreed | 0.3.0 |
| WF-11 | `phase-close` moves every answered question of the phase's SPEC to its answered table, without a new version. | Agreed | 0.2.0 |
| WF-12 | A phase SPEC agreed without changes keeps its version: its status changes to `Ready`, and its questions answered as their draft assumptions move to its answered table, apart from those that a measurement will answer (`WF-24`). Any other change raises the version. A SPEC taken as `Ready` with its assumptions, the `phase-spec` gate off, gets no change-log row either: its `Assumed:` marks show them. | Agreed | 0.3.0 |
| WF-13 | The brief template shows what its "Repository" section means with an example. `project-init` asks once whether the repository is public, and never takes the kit's own repository as the project's. | Agreed | 0.2.0 |
| WF-14 | When the user agrees a phase SPEC and asks to start the phase in the same answer, `Ready` and `In progress` go into one commit. | Agreed | 0.2.0 |
| WF-15 | CI runs once for a phase's pull request: `handover` commits before opening it, and `phase-close` records the pull request's link on `main`. | Agreed | 0.2.0 |
| WF-16 | Each HANDOVER.md has a "For later phases" section: what the phase leaves for a later one, such as a decision, a limit, something left out of scope or a pitfall, each with the phase it is for and a link to the exact place that says more. An item holds what a later phase couldn't learn from the code, the tests, CLAUDE.md or a project skill, and it names the phases when the plan has them, or `Any`. `handover` adds items as they come up, and `phase-close` completes the section before closing the phase. It also carries on what the phase took from earlier ones, in its SPEC §2.2, and still holds for a later phase. In the sections of the other `Done` phases, it corrects or removes each item that the closed phase's work makes untrue, and its report names them. `phase-docs` takes a new phase's items from this section of every `Done` phase, instead of searching their other sections (Q7). It names each phase that is merged but not closed yet and, with the `phase-spec` gate on, offers to close it first. While that phase stays open, it takes the items that its section already has on `main`, and says in the SPEC that they may be incomplete. | Requested | 0.3.0 |
| WF-17 | `handover` uses the phase's pull request when one is already open, such as a draft opened early so that CI runs while the phase is built. It updates the pull request's title and description and marks it ready for review, instead of opening another. The contract says a phase may open its pull request that way. | Agreed | 0.2.0 |
| WF-18 | When `project-init` can't ask its round of questions, it takes the defaults: every review gate on, kit feedback on, and a local repository, treated as public. The other open points become questions in specification §8. Its report says what it took. | Agreed | 0.3.0 |
| WF-19 | When a project has no repository on GitHub yet, `project-init` says that it needs one before P1 starts. `phase-start` stops when the repository has no GitHub remote, and says what to do. | Agreed | 0.3.0 |
| WF-20 | When the user confirms a draft assumption that holds a behaviour no requirement has, `doc-review` adds that requirement, as `Agreed`, and its report says so. | Agreed | 0.3.0 |
| WF-21 | When an answer moves a limit that the worked example shows, `doc-review` may change the example's data, which is invented, and works its numbers out again. | Agreed | 0.3.0 |
| WF-22 | `doc-review` searches the plan for every ID that an answer touches, as it does the specification. It also corrects the rows of the handovers' "For later phases" that the review makes out of date. | Agreed | 0.3.0 |
| WF-23 | When the specification fixes the phases, `plan-draft` keeps them, and asks a question (`PQ-n`) about each one that breaks a rule for phases, such as their size. | Agreed | 0.3.0 |
| WF-24 | A phase SPEC's question that a measurement will answer names the task that measures it. It stays open until then, even once its draft assumption is agreed or taken, so the answered table holds what was measured. | Agreed | 0.3.0 |
| WF-25 | What can be measured in minutes can be measured while the phase SPEC is written, instead of in the phase's first tasks. | Agreed | 0.3.0 |
| WF-26 | When a phase closes, `phase-close` finds each phase that isn't merged yet, has its documents written, and either depends on the closed phase or is named by a row of its "For later phases", `Any` included. `phase-docs` then brings that phase's SPEC up to date, and follows the gate that `GT-8` gives. A phase in progress takes the new version from `main` in its own session: when a session starts on it, after each task's commit, and before its pull request, never in the middle of a task. `phase-close` also compares what the closed phase learnt with each phase that closed while it was being built, and reports any contradiction. | Agreed | 0.3.0 |
| WF-27 | `phase-close` checks CLAUDE.md's Code structure against what the phase built, and corrects it on `main`, so it stays right when phases are built in parallel. | Agreed | 0.3.0 |
| WF-28 | Each task's commit also updates the handover: the task's row and "Next steps". A session cut short then leaves it up to date. | Agreed | 0.3.0 |
| WF-29 | A handover decision that moves into SPEC §4.5 keeps its row in the handover, from which the pull request lists the decisions to review. The row names the SPEC version that holds the decision, and is written once that version exists. | Agreed | 0.3.0 |
| WF-30 | When plan §5.1 says that a phase is `In progress` and its branch exists neither locally nor on GitHub, `phase-start` stops, whatever the gates, and looks for the phase's pull request. If that is merged, it says that the phase is to be closed. Otherwise it asks the user where the branch is. It never starts the phase again on its own. | Agreed | 0.3.0 |
| WF-31 | When an agreed answer about a phase SPEC contradicts a line of CLAUDE.md, `phase-docs` corrects that line on `main`, with the review. | Agreed | 0.3.0 |
| WF-32 | In a public project, or one treated as public, `project-init` leaves a brief given as a file out of its commit, and its report says so. The file stays in the folder, where no later commit picks it up, until the user asks to commit it. In a private project, it is committed with the rest, unless the user asks to leave it out (`WF-33`) or nobody can answer: then it stays out too, and the report says how to add it. | Agreed | 0.3.0 |
| WF-33 | Before its first commit, `project-init` tells the user what it does with a brief given as a file (`WF-32`). In a private project, it offers to leave the brief out. It names the kinds of personal data it sees in the brief, without quoting them, and warns that anyone with access to the repository sees the brief, and that its history would show it if the repository is made public later. | Requested | 0.3.0 |
| WF-34 | A skill that needs a phase-kit project stops in any other, one whose CLAUDE.md has no Kit line, says so, and changes nothing. | Agreed | 0.4.0 |

### 5.4 Review gates

| ID | Requirement | Source | In |
|---|---|---|---|
| GT-1 | Six review gates (`spec`, `plan`, `phase-spec`, `deviation`, `pr`, `skills`) are set in one line of CLAUDE.md, as `all`, `none` or a list. A session's prompt can change them for that session. | Requested | 0.2.0 |
| GT-2 | With a gate off, Claude takes its draft assumption or the smallest change, marks it `Assumed` or `To review`, and goes on. | Requested | 0.1.0 |
| GT-3 | Some stops hold whatever the gates: a release, anything that can't be undone, dropping a requirement, a security or privacy change, spending money, filing kit feedback. | Agreed | 0.1.0 |
| GT-4 | `doc-review` lists everything assumed, and applies the user's review of it like any round. | Agreed | 0.1.0 |
| GT-5 | The README and the contract describe every stop a gate makes. `phase-spec` also stops before the next phase's documents are written. | Agreed | 0.2.0 |
| GT-6 | When the user merges a phase's pull request, the decisions it lists as `To review` become `Agreed`: `phase-close` sets them, and names them in its report. When Claude merges it, the `pr` gate off, they stay `To review`. A decision whose Review is `—` keeps it after any review. | Agreed | 0.3.0 |
| GT-7 | An assumption that the user leaves for a later release's planning stays `Assumed`, with a line in specification §10 that names it. | Agreed | 0.3.0 |
| GT-8 | The phase's status decides which gate a change to its SPEC follows: `phase-spec` until the phase starts, and `deviation` once it is `In progress`. | Agreed | 0.3.0 |

### 5.5 Test evidence

| ID | Requirement | Source | In |
|---|---|---|---|
| TE-1 | A new test that passes on its first run is shown able to fail with deliberate bugs, one at a time, each file restored byte for byte, and the handover records which tests caught each bug. | Requested | 0.3.0 |
| TE-2 | The runner works with any test command that exits non-zero when a test fails. It names the failing tests from JUnit XML or TRX reports, or from common console formats. | Agreed | 0.2.0 |
| TE-3 | The runner first runs the command without any bug, and stops if it fails. | Agreed | 0.2.0 |
| TE-4 | A bug is credited only with test reports written or changed during its own run. | Agreed | 0.2.0 |
| TE-5 | The runner exits non-zero unless every bug was applied and caught. | Agreed | 0.2.0 |
| TE-6 | Next to each test that caught a bug, the runner shows the first line of its failure, so a timeout stands out from a failed check. | Agreed | 0.2.0 |
| TE-7 | A failed report case whose name is its class name, or a file path, is a file that didn't load, not a test: the bug counts as "failed with no failing test found". | Agreed | 0.2.0 |
| TE-8 | When a report's class name is a file path, the test's name keeps the file's name. | Agreed | 0.2.0 |
| TE-9 | A mode for commands that check without tests, such as a type check, where a failing command alone counts as a caught bug. It needs the first run of `TE-3`. | Agreed | 0.2.0 |
| TE-10 | The `deliberate-bugs` skill says to check that each catching test fits its bug, to build a test's state inside the test, and to record in CLAUDE.md's Commands the test command that writes a report. | Agreed | 0.2.0 |
| TE-11 | Each write of a bug's file, the bug and the restore, lands in a later whole second than the file's previous write, the runner waiting if needed. So a cache that checks a file's modification time, such as Python's `__pycache__`, never serves the bug's code once the file is restored. The file's original modification time isn't put back: tools that rebuild only what is newer than its output, such as `make`, would then keep the bug's build. | Agreed | 0.2.0 |
| TE-12 | The runner reads a console line as a failing test only when the line names one: a summary line such as `FAILED (failures=1)` never does. Its common console formats (`TE-2`) include Python's `unittest`, whose `FAIL:` and `ERROR:` lines name each failing test. A test module that didn't load counts as a file, as `TE-7` says. | Agreed | 0.2.0 |
| TE-13 | A blank line at the end of a bugs file's `old` or `new` block isn't part of its text: a block's text ends at its last line that isn't blank. Blank lines inside a block are kept. | Agreed | 0.2.0 |
| TE-14 | The runner also writes its results to a file in its output folder, beside the logs, so a long run's aren't lost when the console cuts them off. | Agreed | 0.3.0 |

### 5.6 Releases

| ID | Requirement | Source | In |
|---|---|---|---|
| RL-1 | A release's last phase records how each requirement the release adds or changes was checked, in its ACCEPTANCE.md. A check still to come is recorded as such (`Waits for A8`), and a requirement discarded before the release is named under the table. | Requested | 0.3.0 |
| RL-2 | `release` builds and checks the artifact as CLAUDE.md's Release section says, takes its hashes, shows the notes before publishing, tags and publishes only with the user's go-ahead, then checks what was published. | Agreed | 0.3.0 |
| RL-3 | A later release reuses the living documents: ideas from the backlog become requirements, then phases numbered on from the last one. | Agreed | 0.1.0 |
| RL-4 | A release's last phase ends in this order: pull request, merge, `release`, then `phase-close`. Its SPEC's done criteria come in two groups, before and after the merge, and `phase-close` checks that the release is published before marking the phase `Done`. | Agreed | 0.2.0 |
| RL-5 | `phase-docs` names the acceptance record's template in the SPEC of a release's last phase. | Agreed | 0.2.0 |
| RL-6 | When the user asks for a change to the repository on seeing the release notes, it goes through a pull request, and `release` starts again from its first step on the new commit. The user's agreement to the notes still counts if the notes and the artifact's hash are unchanged. | Agreed | 0.2.0 |
| RL-7 | After publishing, `release` checks that the tag on GitHub is on the commit it built, and that the published notes are the agreed ones. | Agreed | 0.3.0 |
| RL-8 | When a session ends between the release notes and the user's go-ahead, the next one starts `release` from its first step, and shows the notes again. | Agreed | 0.3.0 |
| RL-9 | A project's first release, with no earlier one to install it over, is tried as a clean install, its first run included. | Agreed | 0.3.0 |
| RL-10 | Before the go-ahead, `release` shows the user, with the notes, every item taken without review, as `--list-assumed` gives them. | Agreed | 0.3.0 |
| RL-11 | `release` compares the version asked for with what the notes say is new: a minor version for new features, a patch for fixes only. It says when they don't fit, and the user decides. | Agreed | 0.3.0 |
| RL-12 | `release` adds the release to the specification's Releases row after the earlier entries, separated by a comma, and leaves those as they are. In the last phase's handover, the Status, the current state, the next step and the prompt say that the release is out, and that `phase-close` comes next. | Agreed | 0.3.0 |
| RL-13 | The release notes link the acceptance record at the release's tag, and on `main` too, where the results of the checks made after publishing are. | Agreed | 0.3.0 |
| RL-14 | After a release, a change to one of its requirements for a release not planned yet waits in specification §10, as an idea that names the requirement. The requirement is rewritten when that release is planned. The SPECs of `Done` phases keep their versions. | Agreed | 0.3.0 |
| RL-15 | `release` makes each check that the acceptance record waits for, as the last phase's SPEC says, from the published release, and records each result there, a review whose result is the merge included. | Agreed | 0.3.0 |

### 5.7 Lessons and context

| ID | Requirement | Source | In |
|---|---|---|---|
| LS-1 | CLAUDE.md holds only what every session needs, within a 12 KB budget, and `check_docs.py` warns above it. | Requested | 0.1.0 |
| LS-2 | After each phase, `phase-close` sorts each lesson by who needs it: CLAUDE.md, a project skill, the phase rules, one phase, a later phase (its handover's "For later phases"), a stack candidate, or the kit. | Requested | 0.2.0 |
| LS-3 | Plan §5.4 is the one register of pending wiring: `phase-close` keeps it, and `phase-docs` reads it instead of every handover. | Requested | 0.1.0 |
| LS-4 | Kit feedback is filed as an issue on the kit's repository only with the user's go-ahead. | Agreed | 0.2.0 |
| LS-5 | A project can keep a kit feedback file, `docs/PHASE_KIT_FEEDBACK.md`. Any skill adds an item to it as soon as it finds the kit wrong, unclear or missing something, with the next `KF-n`: what happened, the cause and a suggested change. `phase-close` reviews the file, and offers to file its new items as issues. | Requested | 0.2.0 |
| LS-6 | The kit feedback file is optional, and on by default. `project-init` asks whether to keep it, and CLAUDE.md's Process section records the answer, `Kit feedback: on` or `off`. The user can change it at any time. With it off, no skill writes the file or proposes kit feedback. Words after `on` count too: with "on, no issues", or the like, `phase-close` reviews the file and offers to file nothing. In a project whose CLAUDE.md doesn't say, such as one started with 0.1.0, the first skill that would add an item asks, and records the answer; until then, nothing is written. | Requested | 0.3.0 |
| LS-7 | A wiring item that the plan registered from the start, with a phase as its source, is listed in that phase's handover with its `W-n`, and `phase-close` doesn't register it again. | Agreed | 0.3.0 |
| LS-8 | `phase-close` writes what its skills review proposes in the closing session-log entry before it asks, so a later session can make the changes. | Agreed | 0.3.0 |

### 5.8 Layers and stack kits

| ID | Requirement | Source | In |
|---|---|---|---|
| EX-1 | The core kit names no language, framework, build tool, test runner or device. Anything that does belongs to a stack kit, a project or the user level, as [§4.3](#43-rules) decides. | Requested | 0.3.0 |
| EX-2 | The core reaches stack- and project-specific work only through CLAUDE.md's Commands, Checks, Phase rules, Release and Environment sections, and through skills it doesn't name. | Agreed | 0.1.0 |
| EX-3 | A stack kit is a separate plugin in this marketplace, in `plugins/<stack>-kit/`, named `<stack>-kit`. It depends on `phase-kit` with a version range, and says which contract version it supports. | Agreed | — |
| EX-4 | A stack kit only adds: skills, and the content of the seams in `EX-2`. It never changes the contract, replaces a core skill or adds a required section. | Agreed | — |
| EX-5 | A stack kit can offer a `foundation` skill for P1 (the skeleton, CI, ignore and line-ending rules, and CLAUDE.md's Commands, Checks and Conventions), knowledge skills (a test framework's pitfalls, the report options for deliberate bugs), procedure skills (a device or environment driver, screen capture, the release build and signing), and default phase rules. | Agreed | — |
| EX-6 | Each stack kit has a `foundation` skill. `plan-draft` uses the one whose description matches the project's stack, `phase-docs` uses the stack kit's other skills where they apply, and both work as they do now without one. CLAUDE.md's Process section records the stack kits, with their versions, that the project uses. | Agreed | — |
| EX-7 | A stack kit is written from a real project's skills, when the next project on that stack starts. It is never written ahead of one. | Agreed | — |
| EX-8 | Notes about one machine go to the user level, `~/.claude/CLAUDE.md`. `project-init` and `phase-close` say so when they meet one. | Agreed | 0.2.0 |

### 5.9 Distribution and versions

| ID | Requirement | Source | In |
|---|---|---|---|
| DS-1 | This repository is a Claude Code plugin marketplace. `phase-kit` installs from it in the VS Code extension or the CLI, for one user or for one project. | Agreed | 0.2.0 |
| DS-2 | Each plugin follows semantic versioning, with its own CHANGELOG. `phase-kit`'s releases are tagged `vX.Y.Z`, and a stack kit's `<stack>-kit-vX.Y.Z`. A release's CHANGELOG entry names the template wording that an existing project may want to copy, and anything such a project should do once after updating. | Agreed | 0.3.0 |
| DS-3 | The README's install section ends with a check: in a new session, type `/phase-kit` and see the skills listed. | Agreed | 0.2.0 |
| DS-4 | The README says what the kit needs, before how to install it: git on the machine, a GitHub account with the GitHub CLI signed in, and Python. It also says that each project needs its own repository on GitHub before its first phase starts. | Requested | 0.3.0 |
| DS-5 | `phase-kit` is published in Anthropic's plugin directory, from which a user adds it to their Claude account. It meets what the directory asks of a plugin: its submission checks and its Software Directory Policy. | Requested | — |
| DS-6 | The kit has the MIT licence. The documents it writes in a project belong to that project, and need no notice; the README says so. | Agreed | 0.4.0 |

### 5.10 Developing the kit

| ID | Requirement | Source | In |
|---|---|---|---|
| KD-1 | The kit's repository follows its own contract: this specification, a plan, phase folders in `docs/phases/`, and a CLAUDE.md in the template's form, all checked by `check_docs.py`. | Agreed | 0.2.0 |
| KD-2 | One feedback register, `docs/FEEDBACK.md`, takes every item of every feedback round, with its source project and ID, its group as in [§4.7](#47-known-shortfalls-of-010), the decision (accept, reject, defer, not the kit) and the requirements it becomes. | Agreed | 0.2.0 |
| KD-3 | Each feedback round becomes a release of the kit. Its accepted items become requirements in this specification, through `doc-review`, and `plan-draft` adds the release's phases to the plan. | Agreed | 0.2.0 |

## 6. User interface

The kit has no screens. The user works with it through skills, invoked by asking in plain words or as `/phase-kit:<name>`, and through a few files.

| Skill | Purpose | Used when |
|---|---|---|
| `project-init` | A brief becomes specification v0.1, CLAUDE.md, a README, a `.gitattributes`, and the kit feedback file if the project keeps one. | A new, empty repository. |
| `doc-review` | Applies a review round to the specification or the plan; lists what was assumed. | The user answers questions or asks for a change. |
| `plan-draft` | Writes the plan, or a later release's phases. | The specification is agreed. |
| `phase-docs` | Writes a phase's SPEC.md and HANDOVER.md, applies their review, changes a SPEC during implementation. | A phase can start, or its SPEC is wrong. |
| `phase-start` | Loads one phase, checks its dependencies, sets up its branch. | A session starts on a phase. |
| `handover` | Checks, handover, commit and push; the pull request when the phase is done. | A session ends. |
| `phase-close` | Marks the phase done on `main`, updates the register, reviews the lessons. | A phase's pull request is merged. |
| `deliberate-bugs` | Shows that new tests can fail. | New tests passed on their first run. |
| `release` | Builds, checks, tags and publishes a release, with the user's go-ahead. | A release's changes are merged. |

| Command | Purpose |
|---|---|
| `python -I <kit>/scripts/check_docs.py` | Check a project's documents, from its root. |
| `python -I <kit>/scripts/check_docs.py --list-assumed` | List what was taken without review. |
| `python -I <kit>/scripts/check_docs.py --templates` | Check the kit's templates. |
| `python -I <kit>/scripts/deliberate_bugs.py run <bugs> <out> '<command>'` | Run deliberate bugs. The results also go to `<out>/results.txt`. With `--by-exit-code`, for a check without tests, a failing command counts as a caught bug. |
| `python -I <kit>/scripts/wait_ci.py [<commit>]` | Wait for a commit's CI. |

The files the user writes: the brief, the review answers ("Q1: yes. XX-7: discard."), and CLAUDE.md's `Review gates` and `Kit feedback` lines.

## 7. Non-functional requirements

| ID | Requirement | Source | In |
|---|---|---|---|
| NF-1 | Windows first: every script and skill works on Windows 11 from Git Bash and from PowerShell, as well as on macOS and Linux. A script that runs a project's command finds its shell explicitly, never by a bare name the system may resolve to another program. | Requested | 0.2.0 |
| NF-2 | The scripts need only Python 3.9 or later with its standard library, git, and the GitHub CLI for pull requests, CI and releases. | Agreed | 0.1.0 |
| NF-3 | GitHub is the code host: pull requests, GitHub Actions, releases and issues, through `gh`. | Agreed | 0.1.0 |
| NF-4 | The kit's scripts have automated tests, run in CI on Windows and on Linux before each release. | Agreed | 0.2.0 |
| NF-5 | No project's repository, public or private, gets personal data or secrets: not in CLAUDE.md, nor in any other committed file. Secrets go where the project's stack keeps them, such as a `.env` file. Personal data that the project needs goes into a file of its own, which a session creates when the user asks. Git ignores both. Examples and test data use the specification's example. The one exception is a brief that the user chooses to keep in a private project (`WF-33`). | Requested | 0.3.0 |
| NF-6 | The kit's documents, and the documents it produces, use plain, short sentences in British English. | Agreed | 0.1.0 |
| NF-7 | Skills cite the kit's files through `${CLAUDE_PLUGIN_ROOT}`, keep shell code in scripts, and contain no positional parameter such as a dollar sign followed by a digit. | Agreed | 0.1.0 |
| NF-8 | The kit's own scripts and text files keep LF line endings in every checkout, Windows included. | Agreed | 0.2.0 |

## 8. Open questions

Each question lists the assumption this version uses until it is answered.

| # | Question | Draft assumption |
|---|---|---|

## 9. Decisions

### 9.1 Answered questions

| # | Question | Decision |
|---|---|---|
| Q1 | How the kit's own changes are organised | The kit's repository follows its own contract, with a feedback register, and each feedback round becomes a release with its phases (`KD-1` to `KD-3`). |
| Q2 | Where stack kits live | In this repository and marketplace, as `plugins/<stack>-kit/`, tagged `<stack>-kit-vX.Y.Z` (`EX-3`, `DS-2`). |
| Q3 | Which stack kit comes first | `android-compose-kit`, when the next Android project starts; a web kit when a second web project starts; `dotnet-winui-kit` after its first project (§4.5, `EX-7`). |
| Q4 | How the core finds a stack kit | Through each stack kit's `foundation` skill; CLAUDE.md records the stack kits a project uses (`EX-6`). |
| Q5 | A project whose CLAUDE.md doesn't say whether it keeps a kit feedback file | The first skill that would add an item asks, and records the answer; until then, nothing is written (`LS-6`). |
| Q6 | How a manual check says who makes it and when | As text at the start of each check in SPEC §6.2, such as "(User, before the pull request)" (`WF-10`). |
| Q7 | How `phase-docs` finds what earlier phases left for a new one | A "For later phases" section in each handover, which `handover` adds to and `phase-close` completes; `phase-docs` reads it from every `Done` phase. It is a new required section, so the contract goes to version 2 (`WF-16`, `CT-9`). |
| Q8 | Whether 0.2.0 adds a lighter path for small projects | No. 0.2.0 takes `WF-14` and `WF-15`; a lighter path waits until a second small project shows what to cut (§10). |

### 9.2 Discarded proposals

| ID | Proposal | Reason |
|---|---|---|

## 10. Future ideas

The backlog: ideas no release plans yet.

- **Publishing in Anthropic's plugin directory** (`DS-5`), frozen by Daniel on 2026-12-24. The directory takes scripts only from a Verified organization, and the kit has three. It needs either that status, which Anthropic grants on request, to an account with a paid plan and a proven domain, or a kit that works without its scripts, which would change `CT-5` to `CT-7` and eight of the nine skills. P12's documents hold what the directory asks for and what its portal said.
- End-to-end runs with one subagent per phase, in parallel worktrees, each started from its handover's prompt. With the gates off, nothing writes the documents of every phase that can start at the same time yet (`FB-62`).
- A lighter path for small projects (`KF-18`): fewer documents, or a shorter phase SPEC.
- A skill that moves a project built before the kit onto the contract.
- Code hosts other than GitHub, and version control systems other than git.
- A project that stays local, with no repository on GitHub, from its brief to its release (`FB-82`): most skills need pull requests and `gh`.
- A check for a template's guidance left in a document (`FB-99`): each template would first mark which of its sentences are guidance to replace. The three projects checked on 2026-12-19, written with the skills, have none.
- `phase-docs` reading what a phase in progress has already measured or decided, from its SPEC on `main`, when it writes the documents of a phase that doesn't depend on it (`FB-110`). Until a real case shows the need, the other phase's close puts the SPEC right (`WF-26`).
- `doc-review` saying which status a plan takes when its own questions are answered but one that it relies on is still open in the specification (`FB-135`): the plan is `agreed`, and its status names that question.
- `phase-docs` reading the SPEC of a phase that loses work in a review, for the design it holds, when it writes the documents of the phase that takes that work (`FB-136`).
- `check_docs.py` reading a table as GitHub does (`FB-137`): a pipe that isn't escaped splits its cell, inside a code span too, and there it is an error.
- `deliberate-bugs` saying how to run a test that is skipped on this machine, and how to record a bug that only such a test catches (`FB-138`).
- `release` step 8 giving an example of the last phase's Status once the release is out, which still starts with one of the handover's status words (`FB-141`).
- `phase-close` correcting any row for later phases that it finds untrue, whichever phase made it so (`FB-142`).
- `plan-draft`, for a release after the first, giving its own commit message and files, naming that release's first phase as the next, and saying that the rules for phases apply (`FB-143`).
- CONTRACT.md §10 and `doc-review` saying how to put off a requirement that a release plans and that no release has yet (`FB-146`), as `DS-5` was by hand: it keeps its ID, its text and its row, with `—` in the In column, moves from that release's part of §2 to this section, and has no phase in the plan. The phase that loses it is brought up to date.
- `release` checking the contract's version first, as the other six skills that need a phase-kit project do (`FB-147`): a fault against `CT-3`.

## 11. Change log

| Version | Date | Changes |
|---|---|---|
| 0.31 | 2026-12-24 | From the triage of what building P12 found, agreed: `FB-146` and `FB-147` accepted, for the release after 0.4.0. Both wait in §10. No requirement changes. |
| 0.30 | 2026-12-24 | Release 0.4.0's specification (P12): §2's "Planned for 0.4.0" becomes "In 0.4.0", §4.2 lists 0.4.0's parts, and the In column gives `0.4.0` to `DS-6` and `WF-34`. |
| 0.29 | 2026-12-24 | For 0.4.0, from P12's measurement in the developer portal (P12 Q10), requested by Daniel: publishing in the directory is frozen. `DS-5` keeps its text, and moves from "Planned for 0.4.0" to §10. `DS-6` and `WF-34` stay in 0.4.0. |
| 0.28 | 2026-12-24 | For 0.4.0, from the P12 spec review (P12 Q1, Q2 and Q7), agreed: added `DS-6`, the licence, and `WF-34`, a skill in a project that isn't built with the kit, from `FB-145`, accepted. The seven items of §10 that waited for the release after 0.3.0 wait for the one after 0.4.0. |
| 0.27 | 2026-12-24 | For 0.4.0, requested by Daniel: added `DS-5`: `phase-kit` is published in Anthropic's plugin directory. `FB-144` accepted, for it. §2 gets "Planned for 0.4.0". |
| 0.26 | 2026-12-23 | Release 0.3.0's specification (P11): §2's "Planned for 0.3.0" becomes "In 0.3.0", with `FB-139` and `FB-140` from P11's acceptance run, faults against `RL-1` and `RL-10` with no change to them; §4.2 lists 0.3.0's parts; §4.8 says that 0.3.0 settles every item there; §6 gives the runner's `results.txt`. The In column gives `0.3.0` to the 41 requirements that 0.3.0 adds and to the 22 that earlier releases met partly, and `0.1.0` to `RL-3`, which P11 tried (P11-D7); the reading guide follows. `FB-135` to `FB-138` and `FB-141` to `FB-143` join §10, for the release after 0.3.0. |
| 0.25 | 2026-12-22 | For 0.3.0, from the triage of what P10's tries found, agreed: `FB-128` to `FB-134` accepted, each but `FB-133` changed. Added `CT-12`, `DO-17` and `RL-15`. Changed `WF-33` and `RL-12`. `FB-128` and `FB-134` are faults against `WF-32`, `WF-33` and `WF-22`, and `FB-129` against `NF-5` too, with no change to them. |
| 0.24 | 2026-12-20 | For 0.3.0, from the P10 spec review (P10 Q2): `WF-32` changed: a private project's brief stays out of the commit when nobody can answer. |
| 0.23 | 2026-12-20 | For 0.3.0, from Daniel's review of `WF-32`: `FB-126` accepted. `NF-5` rewritten, requested: no personal data or secrets in any project's repository, private ones included, and where they go instead. §4.8 adds what 0.2.0 lacks of it. |
| 0.22 | 2026-12-20 | For 0.3.0, from Daniel's review of `WF-32`: added `WF-33`, requested: `project-init` warns the user about the brief before its first commit, in a private project above all. `WF-32` changed to match. |
| 0.21 | 2026-12-20 | For 0.3.0, from the triage of what P9's tries and its close found, agreed: `FB-115` to `FB-117`, `FB-119` to `FB-122`, `FB-124` and `FB-125` accepted, `FB-118` and `FB-123` rejected. Added `WF-32`. Changed `WF-1` and `WF-16`. §4.8 adds what 0.2.0 lacks of them, and of `DO-5`, `WF-2`, `WF-7`, `LS-6` and `NF-5`. |
| 0.20 | 2026-12-20 | For 0.3.0, from the P9 spec review (P9 Q2): `FB-114` accepted, with no new requirement: it is a fault against `EX-1` (§4.8). |
| 0.19 | 2026-12-20 | For 0.3.0, from the triage of what P8's tries and its close found, agreed: `FB-109` and `FB-111` to `FB-113` accepted, each changed, and `FB-110` deferred to §10. Changed `WF-16`, `DO-6` and `DS-2`. §4.8 adds what 0.2.0 lacks of them. |
| 0.18 | 2026-12-19 | For 0.3.0, from the P8 spec review (P8 Q1): each phase closes once it is merged, the SPECs it affects are brought up to date then, and what it learnt is compared with the phases that closed meanwhile. `WF-26` changed: which phases it finds, when a phase in progress takes the new version, and the comparison. `WF-16` changed: `phase-docs` offers to close a phase that is merged but not closed. |
| 0.17 | 2026-12-19 | For 0.3.0, from the triage of the other nine items of P7's tries, agreed: `FB-100`, `FB-102` to `FB-105`, `FB-107` and `FB-108` accepted, `FB-99` deferred to §10 and `FB-106` rejected. Added `WF-30`, `WF-31` and `GT-8`. Changed `WF-16`, `WF-26` and `DS-2`. §4.8 adds what 0.2.0 lacks of `CT-1`, `TE-1`, `WF-16` and `DS-2`. |
| 0.16 | 2026-12-19 | For 0.3.0, from P7's tries, with Daniel's go-ahead: `FB-101` accepted, with no new requirement: it is a fault against `CT-7` (§4.8). |
| 0.15 | 2026-12-19 | For 0.3.0, from the P7 spec review: added `DS-4`, requested: the README says that the kit needs git, GitHub and Python, and each project a repository on GitHub. Other version control systems join §10, and §2's "Out of scope". |
| 0.14 | 2026-12-19 | For 0.3.0, from the triage of `FB-40` to `FB-98`, agreed: 51 of the 57 open items accepted, 1 deferred to §10 (`FB-62`) and 5 rejected (`FB-51`, `FB-75`, `FB-78`, `FB-79`, `FB-92`). Added `CT-10`, `CT-11`, `DO-12` to `DO-16`, `WF-18` to `WF-29`, `GT-6`, `GT-7`, `TE-14`, `RL-7` to `RL-14`, `LS-7` and `LS-8`. Changed `CT-6`, `DO-2`, `WF-7`, `WF-9`, `WF-10`, `WF-12`, `RL-1` and `LS-6`. §2 lists what 0.3.0 holds, and the new §4.8 the 14 requirements that 0.2.0 meets only partly. A project that stays local joins §10 (`FB-82`). |
| 0.13 | 2026-12-15 | From P6's tries, with Daniel's go-ahead: `FB-83` accepted for 0.2.0, against `CT-9`, with no new requirement. §2 and §4.7 name it. |
| 0.12 | 2026-12-15 | Release 0.2.0's specification (P6, `W-2`): §2's "Planned for 0.2.0" becomes "In 0.2.0", with `FB-31` to `FB-39` from P6's runs, which §4.7 adds; §3 says the scripts' tests run in CI on Linux and Windows; §4.2 lists 0.2.0's parts, with no line counts; §6 gives `wait_ci.py` and `--by-exit-code`, and all that `project-init` writes. The In column gives `0.2.0` to what 0.2.0 adds and to what 0.1.0 delivered partly, and `0.1.0` to `WF-8` and `GT-4`, which P6 tried (P6-D7). The glossary's Assumed covers decisions too (`FB-32`). |
| 0.11 | 2026-12-12 | From the P6 spec review (P6 Q3): `DO-11` says how CLAUDE.md's status line treats a release planned after `release` last wrote it. The line points to plan §5.1 for it, so it stays true and no other skill has to write it. |
| 0.10 | 2026-12-12 | From the work on P5, agreed, for 0.2.0: `FB-30` accepted, as `DO-11`: CLAUDE.md's status line gives no document's status, so it can't go out of date between releases. `FB-29` accepted too, with no new requirement: it is a fault against `TE-6`. |
| 0.9 | 2026-12-11 | From the P4 spec review (P4 Q1): `WF-12` says what "agreed without changes" means. Questions answered as their draft assumptions move to the SPEC's answered table, and the version stays; any other change raises it. |
| 0.8 | 2026-12-11 | From the work on P3, agreed, for 0.2.0: `FB-28` accepted, as `TE-13`: a blank line that ends a bugs file's block isn't part of the bug's text. |
| 0.7 | 2026-12-11 | From the work on P1, both agreed, for 0.2.0: `FB-26` accepted, as `TE-12`: the runner never takes a summary line for a failing test, and it reads `unittest`'s failure lines. `FB-27` accepted, as `WF-17`: `handover` uses a pull request that the phase opened early as a draft. §4.3's rule 1 names the runner's console formats among what the core may know. |
| 0.6 | 2026-12-10 | From the P1 spec review: `FB-25` accepted, as `TE-11`, agreed, for 0.2.0: each write of a bug's file lands in a later whole second than the one before, so no cache serves the bug's code after the restore. |
| 0.5 | 2026-12-10 | Third review: the remaining 23 proposals agreed, with the feedback register's decisions. `LS-2` marked as partly met by 0.1.0, since v0.4 added a destination to it. The specification is agreed: the base for the plan of 0.2.0. |
| 0.4 | 2026-12-10 | Second review: Q6 and Q8 answered as drafted, so `WF-10`, `WF-14` and `WF-15` are agreed. Q7 answered with the alternative: a "For later phases" section in each handover (`WF-16` rewritten, `LS-2` changed to match), so 0.2.0 raises the contract to version 2. Added `CT-9`, proposed: how a project on contract 1 moves to contract 2. |
| 0.3 | 2026-12-10 | Q5 answered as drafted, in `LS-6`. For 0.2.0, from the first feedback round, triaged in the new feedback register (`FB-1` to `FB-24`): added `TE-3` to `TE-10`, `WF-9` to `WF-16`, `CT-8`, `DO-7` to `DO-10`, `GT-5`, `RL-4` to `RL-6` and `DS-3`, all proposed. §2 lists what 0.2.0 holds. New questions Q6 to Q8. |
| 0.2 | 2026-12-10 | First review: Q1–Q4 answered as drafted. EX-3 to EX-8, NF-4 and NF-8 agreed, with EX-3, EX-6 and DS-2 changed to match Q2 and Q4. Added KD-1 to KD-3, from Q1, and LS-5 and LS-6: an optional kit feedback file, on by default, asked about by `project-init`. Changed WF-1 and LS-4 to match. New question Q5. |
| 0.1 | 2026-12-10 | First draft: the kit as of release 0.1.0 (commit `deb130c`), its parts and their purpose, the four layers and the rules that decide where a piece belongs, candidates for stack kits, the known shortfalls from the first feedback round, and four open questions. |
