# P6 — Release 0.2.0: Specification

| | |
|---|---|
| **Status** | Ready v0.2 |
| **Phase** | P6, see [implementation plan §5](../../IMPLEMENTATION_PLAN.md#5-phases) |
| **Depends on** | P2, P5 |
| **Branch** | `phase/p6-release` |
| **Handover** | [HANDOVER.md](HANDOVER.md) |

This document holds everything needed to implement the phase. Working on it shouldn't require reading the full specification or plan.

## 1. Goal

Release 0.2.0 is published, with every requirement it adds or changes checked. Before that, the kit has taken an invented project from its brief to its release twice on Daniel's PC: once with every review gate on, once with every gate off and two phases in parallel. exam-practice-simulator, the first project built with the kit, has a pull request that moves it to contract 2. The two faults P5 found are fixed first, so the runs use the kit as it will be released.

## 2. Requirements covered

The text of each requirement is quoted from [SPECIFICATION.md](../../SPECIFICATION.md) (version v0.11). This phase settles the feedback items `FB-29` (against `TE-6`) and `FB-30` (with `DO-11`).

| ID | Requirement (quoted) | What this phase does for it |
|---|---|---|
| TE-6, its part | Next to each test that caught a bug, the runner shows the first line of its failure, so a timeout stands out from a failed check. | `deliberate_bugs.py` shows it for a `unittest` test with a docstring too (`FB-29`, §4.3.1). P2 did the rest. |
| DO-11 | The status line of a project's CLAUDE.md says which releases are out, and names the one being built when `project-init` or `release` knows it. It points to plan §5.1 for the phases' status, and for a next release planned later. It gives no document's status or version, so only `project-init` and `release` write it. | The CLAUDE.md template, `project-init`, `plan-draft` and `release` (§4.3.2, Q3). |
| WF-8 | Phases can run in parallel: package ownership, fakes, pending wiring and worktrees keep them apart, and status changes go straight to `main`. | Tried for the first time: the gates-off run builds two phases at once, in two worktrees (§4.3.6, Q4). |
| GT-4 | `doc-review` lists everything assumed, and applies the user's review of it like any round. | Tried for the first time, at the end of the gates-off run (§4.3.6). |
| DS-2 | Each plugin follows semantic versioning, with its own CHANGELOG. `phase-kit`'s releases are tagged `vX.Y.Z`, and a stack kit's `<stack>-kit-vX.Y.Z`. | The plugin's version 0.2.0, its CHANGELOG entry, the tag `v0.2.0` and the GitHub release. |
| KD-2 | One feedback register, `docs/FEEDBACK.md`, takes every item of every feedback round, with its source project and ID, its group as in §4.7, the decision (accept, reject, defer, not the kit) and the requirements it becomes. | What the runs find goes into it (Q6). It records that 0.2.0 delivers `FB-1` to `FB-30`. |
| KD-3 | Each feedback round becomes a release of the kit. Its accepted items become requirements in this specification, through `doc-review`, and `plan-draft` adds the release's phases to the plan. | 0.2.0 is round R1's release. |

P6 also checks, in ACCEPTANCE.md, every requirement 0.2.0 adds or changes. §4.2 lists them, with what each one's result rests on.

### 2.1 Quoted from the specification and the plan

- **The feedback items** (docs/FEEDBACK.md):
  - `FB-29`: "`deliberate_bugs.py` shows "(no message)" instead of the first line of a `unittest` failure when the test has a docstring. `unittest` then prints the docstring's first line between the `FAIL:` line and the dashed line that starts the traceback, and `unittest_exception` stops at that dashed line before it reaches the traceback. The bug still counts as caught, but `TE-6`'s first line, which tells a failed check from a timeout, is missing." Decision: "the runner skips the description that `unittest` prints before the traceback's dashed line, and shows the failure's first line."
  - `FB-30`: "CLAUDE.md's status line goes out of date. `project-init` writes "specification draft", `plan-draft` "plan draft", and `release` the release; no skill changes it when the specification or the plan is agreed, or while the phases are built." Decision: "the line gives no document's status. It says which releases are out and which is being built, and points to plan §5.1. `project-init` and `release` write it, and `plan-draft` no longer does."
- **The release's rules:**
  - `RL-1`: "A release's last phase records how each requirement the release adds or changes was checked, in its ACCEPTANCE.md."
  - `RL-2`: "`release` builds and checks the artifact as CLAUDE.md's Release section says, takes its hashes, shows the notes before publishing, tags and publishes only with the user's go-ahead, then checks what was published."
  - `RL-4`: "A release's last phase ends in this order: pull request, merge, `release`, then `phase-close`. Its SPEC's done criteria come in two groups, before and after the merge, and `phase-close` checks that the release is published before marking the phase `Done`."
  - `RL-6`: "When the user asks for a change to the repository on seeing the release notes, it goes through a pull request, and `release` starts again from its first step on the new commit. The user's agreement to the notes still counts if the notes and the artifact's hash are unchanged."
- **Moving a project** (`CT-9`): "When a project follows an older contract than the installed kit's, the skills stop and offer to move it to the current one, and do so only with the user's go-ahead. CONTRACT.md lists what each contract version changed and how a project moves to it. For contract 2, each HANDOVER.md gets its "For later phases" section, filled for `Done` phases from what their documents leave for later."
- **PQ-1:** exam-practice-simulator moves "with Daniel's go-ahead, on a branch of that repository, merged through a pull request there: the first real use of `CT-9`."
- **Stops that hold whatever the gates** (`GT-3`): "a release, anything that can't be undone, dropping a requirement, a security or privacy change, spending money, filing kit feedback."
- **The `In` column** of the specification's requirement tables "says which release delivers it: `0.1.0`, `0.1.0, untried` when no project has used it yet, `0.1.0, partly` when §4.7 lists a shortfall, or `—` when no release has it yet."
- **Privacy** (`NF-5`): "A public project gets no personal data or secrets." Plan §3: "This repository is public: no personal data or secrets; examples and test data are invented." "**Network:** only git and `gh`, for the project's own repository, and an issue on the kit's repository with the user's go-ahead (`LS-4`)."
- **Plan §4, testing:** "The release's last phase runs the whole lifecycle that way", in sessions that load the kit being built. "**Windows by hand:** before the release, Daniel runs the release's acceptance on his PC (User, before the pull request)." New tests that pass at once "are shown able to fail with the kit's runner (`TE-1`)".
- **Plan §5.2, P6's scope:** the two fixes first; "The whole lifecycle on a scratch project with the kit being built, on Daniel's PC, with the gates on and then off, and the assumptions listed (`GT-4`)"; exam-practice-simulator moved; "`ACCEPTANCE.md`; the plugin's version 0.2.0 and CHANGELOG; the register's Release column; the README"; the release, in `RL-4`'s order. **Done when:** "`v0.2.0` is tagged and published, the upgrade check passes in VS Code (User), and the phase is closed."
- **Plan §6.1:** sessions load the kit being built. "In VS Code, the `phase-kit-dev` junction serves the main checkout's kit". "**Tags come from Daniel's PC:** cloud sessions can't push them".
- **This repository's release** (CLAUDE.md, Release): the version is in `plugins/phase-kit/.claude-plugin/plugin.json`, "raised on the release's last phase branch, with the release's entry in CHANGELOG.md". "**Build:** none: the release is the tagged commit on `main`." "**Checks:** every check in Checks above, on `main`." "**Tag:** `vX.Y.Z` on `main`, and a GitHub release whose notes are the CHANGELOG entry." "**Install or upgrade check:** in VS Code, `/plugins`, refresh the `phase-kit` marketplace, update the plugin, then in a new session type `/phase-kit` and see the skills listed."
- **CLAUDE.md's phase rules:** each phase names the feedback items it settles (above); "Contract first", which changes nothing here, since P6 changes no section, ID, status or gate; a changed skill is tried in a session that loads the kit being built, and the handover says what was tried; specification §4.3 decides where a piece belongs.

### 2.2 From earlier phases

From the "For later phases" sections of P1 to P5, all `Done`, plan §5.4, and what was measured while writing this SPEC.

- **Pending wiring this phase completes: `W-2`,** from P2. "The specification's §4.2 and §6 describe 0.1.0's scripts and name `wait_ci.sh`, which P2 replaced with `wait_ci.py`. P6 brings them to 0.2.0 with the release, as it does the README and the CHANGELOG." It is the only `Open` item. `release` may start with it open, and `phase-close` marks it `Done (P6)` afterwards (P4-D14).
- **The version comes before the runs** (P5 handover): until plugin.json says 0.2.0, nearly every session that tries the kit reports that contract 2 starts with a kit newer than the one it runs.
- **For the runs:**
  - The try repository, `davamix/phase-kit-try`, holds Plant Water at `v1.0.0`, with P1 to P3 `Done`. A whole-lifecycle run needs another private repository. Nothing in the try repository is deleted, and its `main` isn't rewritten, without Daniel's go-ahead (P4 handover).
  - Eight `claude -p` sessions reached the account's 5-hour usage limit once. A session that ends early leaves no report: read the repository's commits, pull requests and CI runs instead (P4 handover).
  - Not tried yet, so the runs cover them: `project-init` creating the repository with the first commit, pushing to one that exists, and its path with the `spec` gate off; `phase-close`'s kit feedback step right after a real close (P5 handover); with `phase-spec` off, `phase-close` going straight on to the next phase's documents, and `phase-docs` committing a SPEC once, as `Ready v0.1` with its answers `Assumed:` (P4-D5, P4-D8).
  - `release` has been tried only with no build (P4's T7). The gates-on run gives it an artifact and a hash.
- **For the release:**
  - `release` handles a release with no build, as this repository's: the release is the tagged commit, with no artifact and no hash (P4-D4).
  - It records the release straight on `main`, with no new version. The specification's Releases row takes `X.Y.Z (<date>, tag vX.Y.Z, commit <short sha>)` (P4-D15). P4-D14 and P4-D15 haven't been tried since their fix.
  - 0.1.0 has a tag and no GitHub release, so `v0.2.0` is the repository's first one.
- **What 0.2.0 changes for a user,** collected by P2, P4 and P5 for the CHANGELOG: §4.2's entry holds it.
- **For exam-practice-simulator:**
  - It moves with CONTRACT.md §12's steps, on a `contract-2` branch merged through a pull request (P3 handover).
  - Its kit feedback file has its own form, and `check_docs.py` doesn't check it (P5-D2).
  - **P5's handover is wrong on one point:** it says that project's CLAUDE.md has no `Kit feedback` line. It has one, written by hand: "- **Kit feedback:** this is the first project to test phase-kit, …". Run there on 2026-12-12, this checkout's `check_docs.py` gives 7 errors: the missing section in its four handovers, contract 1 in CLAUDE.md and in the plan, and "CLAUDE.md's Kit feedback line says 'this': use on or off". The move has to give that line its value (P6-D6).
- **Parallel phases were never tried.** Until v0.10, the plan counted `WF-8` as tried by P2 and P3, but P2 started after P3 was closed (plan v0.7, and the commits of 2026-12-11). P6 tries it (Q4).
- **Trying skills in a new session** (P2 to P5, the `try-kit` skill):
  - `claude -p "<prompt>" --plugin-dir <kit> --add-dir <kit> --permission-mode acceptEdits --allowedTools "Bash(git *)" "Bash(gh *)" "Bash(python *)" < /dev/null`, where `<kit>` is `<checkout>/plugins/phase-kit`. Run it in the background.
  - The session can't wait for an answer or leave its folder, and can't run a compound command such as `python …; echo $?`. Its prompt gives every answer and go-ahead, and says where to stop.
  - While one runs, don't switch this checkout's branch, and don't edit a skill it uses. A change for `main` goes through a worktree on `origin/main`.
  - Check what each session wrote in the files themselves, line by line. A report can quote a mistake without noticing it.
- **Deliberate bugs on this repository** (P2, the `kit-bugs` skill): this checkout's runner on plain `unittest`, filtered with `-k` to the classes that can catch each group. Never run the tests while a bug run changes a script they start. `test_deliberate_bugs.py` takes about a minute, and a new test there dates its toy files back, as `setUp` does (P2-D12).
- **The `phase-kit-dev` junction** disappeared once between sessions. If a session in the main checkout lists no `phase-kit` skills, check the junction first (P3 handover).

## 3. Scope

### In scope

- `FB-29`: `deliberate_bugs.py`'s first line for a `unittest` test with a docstring, with its tests and deliberate bugs; the line about it in the `kit-bugs` skill goes.
- `FB-30`, `DO-11`: the CLAUDE.md template, `project-init`, `plan-draft`, `release`, and the sample project's status line.
- The plugin's version, 0.2.0, the CHANGELOG entry and the README.
- The whole lifecycle twice, on an invented app, in two new private repositories: with the gates on, then with the gates off and two phases in parallel.
- Daniel's part of the gates-on run, in VS Code.
- exam-practice-simulator's move to contract 2, up to its pull request; its merge comes after the release (Q5).
- The specification brought to 0.2.0 (`W-2`).
- ACCEPTANCE.md, for every requirement 0.2.0 adds or changes.
- The release: tag, GitHub release, the upgrade check, the records on `main`.

### Out of scope

- New requirements. What the runs find is fixed here only as Q6 says; the rest goes into the feedback register for a later release.
- `RL-3`, a project's second release: it stays `0.1.0, untried`, until a project plans one (plan §5.3).
- `EX-3` to `EX-7`, stack kits: no release has them yet.
- The contract: its version, sections and gates don't change.
- A check of CLAUDE.md's status line in `check_docs.py`: `DO-11` doesn't ask for one.
- Moving workout-timer and pills-reminder, which were built before the kit (specification §2).
- Deleting the try repository or the two new ones: Daniel decides.

## 4. Design

### 4.1 Packages and files owned

Changed on the phase branch:

- `plugins/phase-kit/scripts/deliberate_bugs.py`: `unittest_exception` only.
- `tests/test_deliberate_bugs.py`: new tests in `ReadingFailures`.
- `.claude/skills/kit-bugs/SKILL.md`: the line on `FB-29` goes.
- `plugins/phase-kit/templates/PROJECT_CLAUDE.md`: the status line.
- `plugins/phase-kit/skills/project-init/SKILL.md` (step 5), `plan-draft/SKILL.md` (step 13) and `release/SKILL.md` (step 8): the status line.
- `tests/sample_project.py`: `claude_md()` fills in the status line.
- `plugins/phase-kit/.claude-plugin/plugin.json`: `version`.
- `CHANGELOG.md`, and `README.md`'s Install section.

New, on the phase branch:

- `docs/phases/P6-release/ACCEPTANCE.md`: the acceptance record, written from phase-kit's template `templates/phase/ACCEPTANCE.md`.

Changed straight on `main`:

- `docs/SPECIFICATION.md`: v0.12 (§4.3.8), and its Releases row after the release.
- `docs/FEEDBACK.md`: new items, if the runs find any, and its Status row after the release.
- `CLAUDE.md`'s status line, after the release.

In other repositories:

- `davamix/exam-practice-simulator`, on a branch `contract-2`: its four HANDOVER.md files, its CLAUDE.md's Kit and Kit feedback lines, and the two places in its plan that name the contract.
- `davamix/shelf-life-on` and `davamix/shelf-life-off`, new and private: the two runs (Q1).

P6 runs alone: P1 to P5 are `Done`.

### 4.2 Interfaces and data

The wording below is a suggestion. The files hold the final wording, and changing it needs no new SPEC version, as long as it says the same.

**A project's status line** (`DO-11`):

- The template: `**Status:** No release yet: <X.Y.Z> is being built. The phases' status is in plan §5.1.`
- `project-init` fills in the first release that specification §2 names, as `X.Y.Z`: `In 1.0` gives `1.0.0`.
- `release` rewrites the line: `**Status:** 1.0.0 (2026-03-14) is released. The next release, if one is being built, and each phase's status are in plan §5.1.` Each later release joins the list. When plan §5.1 already holds a later release's phases, the line names it: `1.1.0 is being built.` (Q3).

**The CHANGELOG entry,** which is also the release notes' "What's new":

```markdown
## 0.2.0 — YYYY-MM-DD

The first feedback round: the 24 problems that the first project built with the kit found, and 6 more found while building this release. Contract version 2.

- **Contract 2:** each HANDOVER.md has a "For later phases" section, which `handover` and `phase-close` fill and `phase-docs` reads. A project on contract 1 is offered the move, as CONTRACT.md §12 says, and moved only with your go-ahead.
- **Deliberate bugs on Windows, with results to trust:** the runner finds Git Bash (or the Bash that `PHASE_KIT_BASH` names), runs the command once before any bug, counts only the reports of each bug's own run, shows the first line of each failure, tells a file that didn't load from a failing test, reads `unittest`, and exits 0 only if every bug was caught. `--by-exit-code` is for checks without tests, such as a type check.
- **`wait_ci.py`** replaces `wait_ci.sh`: no shell needed, with `--interval` and `--timeout`.
- **`check_docs.py`** warns about a question left open in a `Done` phase, names the way to move an older project, and checks CLAUDE.md's `Kit feedback` line.
- **Phases:** each manual check says who makes it and when, and `handover` waits for yours. Pull requests have full links and one CI run, and can open early as a draft. A SPEC agreed without changes keeps its version, and "agreed, start it" is one commit.
- **Review gates:** CONTRACT.md §5 and the README list every stop of each gate, the one before the next phase's documents included.
- **Releases:** a release's last phase ends with its merge, then `release`, then `phase-close`. `release` handles a project with no build, and a change you ask for on seeing the notes.
- **Starting a project:** one question about the repository, never the kit's own; a README with no status to go out of date; a `.gitattributes`; a status line in CLAUDE.md that names releases, not documents. Notes about one machine are proposed for `~/.claude/CLAUDE.md`.
- **Kit feedback:** a project can keep a file of what it finds wrong with the kit, on by default. `phase-close` offers to file its items as issues, only with your go-ahead.
- **The kit's repository** is built with the kit: a specification, a plan, a feedback register, and tests run in CI on Linux and Windows.
```

The date is the release's. It is set in the last task. If Daniel merges on a later day, it is changed on the branch before the merge (P6-D5).

**The README's Install section:** the example tag becomes `#v0.2.0`. A new line says how to update: "**Update it:** in VS Code, `/plugins`, refresh the **phase-kit** marketplace, then update the plugin. In the terminal, `claude plugin marketplace update phase-kit`, then `claude plugin update phase-kit@phase-kit`. Then start a new session. A project on an older contract is offered the move (Versions)."

**What the acceptance record rests on.** 56 requirements: the 40 that 0.2.0 adds, the 14 that 0.1.0 delivered in part, and `WF-8` and `GT-4`, untried until now. `A1` to `A9` are §6.2's checks. "P4's tries" are its T6 and T7, on the try repository; "P5's tries" its T7 and T8, and Daniel's check; their handovers' session logs say what each showed.

| Requirements | What they ask, in short | Evidence |
|---|---|---|
| `CT-8` | The checker warns about a question open in a `Done` phase. | `test_check_docs.py`, `FindsInThePhases` |
| `CT-9` | An older project is offered the move, and moved with a go-ahead. | `FindsInThePlan`, `test_a_project_on_an_older_contract`; A6 |
| `DO-2`, `WF-4`, `WF-16`, `LS-2` | A phase's documents stand alone; "For later phases" carries the lessons; `phase-close` sorts them. | `FindsInThePhases`, the four `for_later_phases` tests; A2, A3, A4 |
| `DO-4`, `DO-8`, `DO-9` | The templates need no hand fix: the plan as plain text until it exists, gates as conditions in the prompt. | `Passes`, `test_templates_pass`; A2, A4 |
| `DO-7`, `DO-10`, `DO-11` | The README with no status, `.gitattributes`, the status line. | A2, A4 |
| `WF-1`, `WF-13` | One round of questions, the repository asked once, never the kit's. | P5's tries; A2, A4 |
| `WF-6`, `WF-9`, `WF-10`, `WF-15` | The CI wait, full links, whose check and when, one CI run. | `test_wait_ci.py`; P4's tries; A2, A4 |
| `WF-7`, `WF-11` | The close: the register, the lessons, the answered questions moved. | A2, A3, A4 |
| `WF-8` | Two phases at once. | A4 |
| `WF-12`, `WF-14` | A SPEC agreed without changes keeps its version; "agreed, start it" is one commit. | P4's tries; A3 |
| `WF-17` | A draft pull request is updated and marked ready. | P4's tries; P6's own pull request |
| `GT-1`, `GT-5` | Every stop of each gate, as described. | A2, A3 with the gates on; A4 with them off |
| `GT-4` | What was assumed is listed and reviewed. | `Passes`, `test_list_assumed…`; A5 |
| `TE-2` | Any test command, on any system's shell. | `test_deliberate_bugs.py`, `Results`, `FindingBash`; A1 |
| `TE-3`, `TE-9` | The first run; `--by-exit-code`. | `FirstRun` |
| `TE-4`, `TE-5`, `TE-11`, `TE-13` | Own reports, the exit code, write times, blank lines in a block. | `OwnReports`, `ExitCode`, `Timestamps`, `BugsFiles` |
| `TE-6`, `TE-7`, `TE-8`, `TE-12` | First lines, files that didn't load, class names, `unittest`. | `ReadingFailures`, with T1's new tests |
| `TE-10` | The `deliberate-bugs` skill's advice. | Its use by the runs' sessions: A2, A4 |
| `RL-2`, `RL-4`, `RL-5` | The release's steps and order; the acceptance template named. | A2, with an artifact; A4; A8 |
| `RL-6` | A change asked for on seeing the notes. | P4's tries |
| `LS-4`, `LS-5`, `LS-6` | The kit feedback file, on or off; issues only with a go-ahead. | `FindsInClaudeMd`, `Passes`; P5's tries; A2 with it on, A4 with it off |
| `EX-8` | Notes about one machine go to the user level. | P5's tries |
| `DS-1`, `DS-3` | The install, its two steps and its check. | P5's README; A9 |
| `DS-2` | The version, the CHANGELOG and the tag. | A7, A8 |
| `KD-1`, `KD-2`, `KD-3` | This repository follows its contract; the register; a round is a release. | A1, A7 |
| `NF-1`, `NF-4` | Windows from both shells, and Linux; tests in CI. | A1 |
| `NF-8` | LF in every checkout. | `test_line_endings.py` |

### 4.3 Behaviour

#### 4.3.1 `FB-29`: the first line for a test with a docstring

A probe on 2026-12-12, with Python 3.12, showed the fault and its extent. For a failing test with a docstring, `unittest` prints:

```text
======================================================================
FAIL: test_documented (__main__.DocTest.test_documented)
Says what it checks.
----------------------------------------------------------------------
Traceback (most recent call last):
```

`unittest_exception` skips a dashed line only when it comes first, so here it takes the description as its whole block, finds no traceback and returns nothing. All three kinds tried gave "(no message)": a failure, an error, and each failed subtest of a documented test. The test without a docstring gave its line.

- **The fix:** the block starts after the first dashed line that follows the `FAIL:` or `ERROR:` line, whatever text comes between. If a line of equals signs or the end of the log comes first, there is no message, as now.
- The rest doesn't change: the last traceback's exception line, cut at 160 characters.
- **`kit-bugs`:** the bullet "Until `FB-29` is fixed, …" goes.

#### 4.3.2 `DO-11`: the status line

- **The template** and `project-init` step 5 write §4.2's line. `project-init` says where the version comes from.
- **`plan-draft` step 13** no longer sets the status: CLAUDE.md gets only the tech stack.
- **`release` step 8** rewrites the line, as §4.2 says, whatever form it had: a project started with 0.1.0 still says "plan draft".
- **No other skill writes it.** "Adding a release" in `plan-draft` doesn't either: the line points to plan §5.1 for the release being built (Q3).
- **`tests/sample_project.py`** fills the line in: no release yet, 1.0.0 being built, as its plan says.
- **This repository's CLAUDE.md** already follows `DO-11`. `release` updates it.

#### 4.3.3 The version, the CHANGELOG and the README

As §4.2 says, before the runs, so that the sessions see a kit whose version matches its contract. `claude plugin validate` passes for both manifests. What the runs change afterwards goes into the entry too.

#### 4.3.4 The two runs: what they share

- **The app:** Shelf Life, an invented command-line program that says what is in your pantry and what expires soon. Its commands are `add <name> <date>`, `list` and `soon [<days>]`, and its data is one JSON file. The briefs ask for Python's standard library, `unittest` and GitHub Actions, so nothing has to be installed and each CI run takes seconds. The data is invented.
- **Where:** two folders beside this checkout, `../shelf-life-on` and `../shelf-life-off`, which outlast a session, and two new private repositories of the same names (Q1).
- **Who:** Claude starts each session with `claude -p`, as §2.2 says, and answers in its prompts as the user would. Daniel makes his part in VS Code (§4.3.5, Q2).
- **Each prompt** gives the answers and go-aheads for its steps, names the one repository the session may push to, merge in or release from, says where to stop, and forbids filing issues and writing outside its folder, `~/.claude/CLAUDE.md` included. It asks for a report: each skill's steps, every stop and the gate that made it, the commits, the pull requests and CI's runs.
- **After each session,** before the next: read what it wrote against the kit's rules, run `check_docs.py` in the folder, and note the result in the handover. A session that stops where no gate says, or doesn't stop where one does, is a finding.
- **Pace:** about 12 sessions in all. Run them one at a time, apart from the two parallel phases, and leave the gates-off run for another usage window if the first used most of one.
- **A finding** is handled as Q6 says. A fix to the kit waits until no session is running.

#### 4.3.5 The gates-on run

The brief leaves out the Repository, Review gates and Kit feedback sections, and asks for release 1.0.0 in two phases: the program with its tests and CI, then the release. The release has a build: one file, `shelf-life.pyz`, made with Python's `zipapp`.

| Session | What it does | What it must show |
|---|---|---|
| on-1 | `project-init`. Answers: a private repository, created now; every gate on; kit feedback on. | One round of questions. The repository created with the first commit. The status line, the README with no status, `.gitattributes`, the kit feedback file. It stops at `spec`. |
| on-2 | `doc-review`, with one question answered differently from its draft and one proposal discarded; then, asked for, `plan-draft`. | It stops before the plan until asked, and after it with its questions. The links to the plan. The status line unchanged. |
| on-3 | `doc-review` on the plan; then, asked for, `phase-docs` for P1. | It stops before P1's documents until asked, and after them. |
| on-4 | "Agreed, start P1": `phase-start`, the tasks, `deliberate-bugs`, `handover`. | `Ready` and `In progress` in one commit, with the SPEC's version kept. Full links, one CI run. It stops at `pr`. |
| Daniel | In VS Code: A3 (§6.2). | The stops at `skills` and at `phase-spec`, before and after P2's documents; "agreed, start P2" in one answer. |
| on-5 | P2, the release's last phase, to its pull request. | ACCEPTANCE.md from the kit's template. `handover` waits for the user's checks. It stops at `pr`; Claude merges, in Daniel's place. |
| on-6 | `release` 1.0.0, then `phase-close`. | The artifact built and hashed, the notes shown first, the published file's hash compared, the release recorded on `main`, the status line rewritten, and the phase closed only then. |

#### 4.3.6 The gates-off run

The brief answers everything: a private repository that exists already, empty, set as the folder's remote; `Review gates: none`; kit feedback off. It asks for release 1.0.0 in four phases: the program and its store, then `soon` and an export to CSV, which can be built at the same time, then the release.

| Session | What it does | What it must show |
|---|---|---|
| off-1 | "Start a new project with phase-kit from BRIEF.md", on to P1's close, then P2's and P3's documents. It stops before starting either. | No question, and no stop. The first commit pushed to the existing repository. Answers marked `Assumed:`, requirements `Assumed`. Each SPEC committed once, as `Ready v0.1`. P1 merged by `handover` once CI passed. `phase-close` going straight on to the next documents. No kit feedback file, and none proposed. |
| off-2 and off-3 | P2 in the project's folder and P3 in a worktree, at the same time, each to its close. The worktree is made beforehand with `phase-start`'s own command, since a session can't leave its folder: `git worktree add --detach ../shelf-life-off-p3 origin/main`. | Both phases `In progress` on `main` at once, each changing only the files its SPEC owns and the shared files it names. The second to merge takes in `main` first. Plan §5.1 and §5.4 right after both closes, with no status lost. |
| off-4 | P4, to the release. | `handover` merges, then `release` stops for the user's go-ahead, whatever the gates. |
| off-5 | With that go-ahead, `release` 1.0.0, then `phase-close`. | The same as on-6. |
| off-6 | "What did you assume?", then a review that confirms most items, changes one requirement and leaves one for later. | `doc-review` lists every `Assumed` item and every decision `To review`. Confirmed items become `Agreed`, the changed one flows down, and the specification gets a new version (`GT-4`). |

#### 4.3.7 exam-practice-simulator's move

The project follows contract 1, has four `Done` phases and release 1.0.0, and has no open pull request (2026-12-12). Its gates are spec, plan, phase-spec and pr. Its checkout is `F:\Development\exam-practice-simulator`.

1. **The offer:** a `claude -p` session there, with this branch's kit, is asked for a change to the specification, with no go-ahead to move. It must stop, name contract 1 and §12, offer the move, and write nothing.
2. **The move:** a second session, with the go-ahead, follows CONTRACT.md §12 on the branch `contract-2`, from an up-to-date `main`, and stops before the commit. Besides §12's steps, the `Kit feedback` line gets the value `on.`, followed by its own words, which say that Daniel takes the items and no issue is filed (P6-D6).
3. **Daniel sees the rows** of the four "For later phases" sections before the commit, as §12 asks.
4. **The commit, the push and the pull request,** once he agrees. `check_docs.py` passes with no error, and that project's CI passes. Only documents change.
5. **The merge is Daniel's,** after 0.2.0 is installed on his PC (Q5): until then his installed kit, 0.1.0, would stop on contract 2.

#### 4.3.8 The specification at 0.2.0 (`W-2`)

Version v0.12, with `doc-review`'s rules, from a worktree on `origin/main`, once the runs' fixes are done. This task reads the specification itself. It changes:

- **§2:** "Planned for 0.2.0" becomes "In 0.2.0".
- **§3:** the scripts' tests run on Windows and Linux in CI.
- **§4.2:** the parts of release 0.2.0: contract 2 with its §12, `templates/PHASE_KIT_FEEDBACK.md`, `wait_ci.py`, the tests, CI, `.gitattributes` and `docs/`. The line counts go: they are wrong after each change (P6-D7).
- **§4.7:** one sentence says that 0.2.0 settles every item listed.
- **§5 and §7, the `In` column** (P6-D7): `0.2.0` for what 0.2.0 adds and for what 0.1.0 delivered partly; `0.1.0` for `WF-8` and `GT-4`, now tried; `RL-3` and `EX-3` to `EX-7` stay. The introduction's sentence on the column still holds.
- **§6:** `wait_ci.py` and `--by-exit-code` in the commands; `project-init`'s row names all it writes.
- **The Releases row** waits for `release`.

#### 4.3.9 The acceptance record

ACCEPTANCE.md, from the kit's template: the environment (Daniel's PC, with its Windows, Claude Code, Python, Git and `gh` versions, and CI's six jobs), no build, the test counts, one row per line of §4.2's table, and a subsection for each check. It names the kit's commit the runs used, and any later commit that changed the kit, with why the result still holds or what was run again.

A8 and A9 come after the merge. Their subsections say so until then, and are filled in on `main` with the release's record. Agreeing this SPEC is Daniel's word that `DS-2`'s tag and the upgrade check may wait for them, as `release` asks.

#### 4.3.10 The end

1. `handover` runs the checks, pushes, updates P6's draft pull request and marks it ready. Daniel merges it.
2. **`release` 0.2.0,** on Daniel's PC, with no build: every check on `main`; the notes, from the CHANGELOG entry, shown first; then, with his go-ahead, the tag `v0.2.0` and the GitHub release; then the check that it is published.
3. **The upgrade check** (A9), by Daniel in VS Code. Then he merges exam-practice-simulator's pull request.
4. **The records,** straight on `main`: CLAUDE.md's status line, the specification's Releases row, the register's Status row, which says that 0.2.0 delivers R1 and `FB-25` to `FB-30`, and ACCEPTANCE.md's A8 and A9. The register's Release column already says 0.2.0 for all 30 items.
5. **`phase-close`,** which checks that the release is published, marks `W-2` `Done (P6)`, and closes P6.

### 4.4 Dependencies

- **Software:** none new. Python's standard library, git, `gh` and the `claude` CLI, as now.
- **From P2:** `deliberate_bugs.py` and its tests, `wait_ci.py`, the `kit-bugs` skill.
- **From P3:** CONTRACT.md §12's move.
- **From P4:** the last phase's order, `release` with no build, the draft pull request's steps.
- **From P5:** `project-init`, the kit feedback file, the `Kit feedback` line's check, `try-kit`'s advice.
- **The kit that drives P6's sessions:** P6 is built in the main checkout, on its branch. The folder is switched to `phase-kit-dev`, whose junction serves this checkout, so sessions load this branch's kit.
- **On Daniel's PC:** 0.1.0 is installed for the user, from the `phase-kit` marketplace, and enabled in every folder not switched to `phase-kit-dev`. The upgrade check needs one such folder.
- **Daniel:** his part of the gates-on run (T5), the rows of the move (T8), the merge, the go-ahead to release, and the upgrade check.

### 4.5 Decisions made in this phase

| ID | Decision | Reason |
|---|---|---|
| P6-D1 | P6's pull request opens as a draft at T1, and `handover` marks it ready at the end. | As in P2 to P5: CI runs on each task's push (CONTRACT.md §6). |
| P6-D2 | The two fixes and the version come before the runs. | The runs then try the kit as released, and no session reports a version older than its contract (P5 handover). |
| P6-D3 | Both runs use one small invented app, with nothing to install, and differ in their gates, their repository's start, kit feedback and the number of phases. | Each path is tried once, and the sessions spend their time on the process rather than on the code. |
| P6-D4 | The gates-on run's release has a build, a `zipapp` file. | `release` has been tried only with no build, and 0.2.0 has none either: its steps on an artifact and a hash would stay untried. |
| P6-D5 | The CHANGELOG entry's date is the day of the release. The last task sets it, and it is changed on the branch if the merge comes later. | After the merge, changing it would need another pull request (`RL-6`). |
| P6-D6 | exam-practice-simulator's `Kit feedback` line becomes `on.`, followed by its own words, in the move's commit. CONTRACT.md §12 gets no step for it. | `check_docs.py` refuses the line as it is, and §12 ends with that check. Only this project wrote such a line by hand: 0.1.0's template had none. |
| P6-D7 | In the specification, a requirement that 0.1.0 delivered partly gets `0.2.0` in the `In` column, and §4.2 gives no line counts. | The column says which release delivers the requirement, and 0.2.0 is the first to deliver all of it. The counts were wrong after the first phase. |

## 5. Security and privacy

- No new script, dependency or permission in the kit (plan §3).
- **The tag and the GitHub release are public,** and wait for Daniel's go-ahead, whatever the gates (`GT-3`). The notes and ACCEPTANCE.md hold results and conditions only: no personal data, no path with a user's name, no account details.
- **The two run repositories are private** and hold invented data. Claude creates one and a session creates the other, with Daniel's go-ahead (Q1). The sessions push, merge, tag and publish only there, and file no issue anywhere. `--allowedTools "Bash(gh *)"` would let a session reach any repository of the account, so each prompt names the only one it may change, and Claude checks afterwards that no other changed.
- **exam-practice-simulator is Daniel's real project,** and public. Only the `contract-2` branch is pushed there, after he has seen the rows. He merges.
- **The user level,** `~/.claude/CLAUDE.md`, isn't written by any session of the runs.
- Nothing is deleted on GitHub without Daniel's go-ahead.

## 6. Testing

### 6.1 Automated tests

| Test | Type | Covers |
|---|---|---|
| `test_deliberate_bugs.py`, `ReadingFailures`: with real `unittest`, a failing test with a docstring shows its assertion's first line; so do an error and each failed subtest of a documented test | unit | `TE-6`, `FB-29` |
| `ReadingFailures`, `test_unittest_for_real`: tests without a docstring show the same lines as before | unit | `TE-6`, `TE-12` |
| `test_check_docs.py`, `Passes`: the templates and the sample project pass, with the new status line | unit | `CT-6`, `DO-11` |
| Every test, locally from Git Bash and from PowerShell | unit | `NF-1` |
| CI, all six jobs: Linux and both Windows shells, Python 3.9 and the latest | CI | `NF-1`, `NF-4` |

The new tests are shown able to fail with deliberate bugs in `unittest_exception`, run with `kit-bugs` (`TE-1`), and the handover records which tests caught each bug. One of the bugs puts the old code back.

### 6.2 Manual checks

Each is a check of ACCEPTANCE.md, with the same ID.

- **A1 (Claude, before the pull request)** The scripts: every test passes on Daniel's PC from Git Bash and from PowerShell, at the release's code, and CI's six jobs pass on the pull request. CLAUDE.md's other checks pass.
- **A2 (Claude, before the pull request)** The gates-on run (§4.3.5): each session shows what its row says, and Shelf Life 1.0.0 is published in its repository with the hash the notes give.
- **A3 (User, before the pull request)** Daniel's part of that run, about half an hour. In VS Code, in `F:\Development\shelf-life-on`, switched to `phase-kit-dev` as `try-kit` says, in a new session:
  1. Merge P1's pull request on GitHub, after following its links, which must open the right pages.
  2. Say "PR is merged, close P1". Expected: the phase is closed; Claude proposes what to keep from it and waits for your choice; then it stops, without writing P2's documents.
  3. Ask "Write P2's documents". Expected: a summary, and open questions with their draft assumptions; then it stops.
  4. Answer "Agreed, start P2. Stop after phase-start". Expected: one commit on `main` holds both `Ready` and `In progress`, and the SPEC keeps its version.
- **A4 (Claude, before the pull request)** The gates-off run (§4.3.6), up to its release: each session shows what its row says, with P2 and P3 built at the same time.
- **A5 (Claude, before the pull request)** The assumptions of that run are listed and reviewed (off-6).
- **A6 (Claude, before the pull request)** exam-practice-simulator (§4.3.7): the offer without a go-ahead changes nothing; after the move, `check_docs.py` passes there with no error, and its CI passes on the pull request.
- **A7 (Claude, before the pull request)** The documents: plugin.json, the CHANGELOG and the README say 0.2.0; the specification is at v0.12 with no mention of `wait_ci.sh` as current; the register gives 0.2.0 to all 30 items, and has every finding of the runs.
- **A8 (Claude, after the merge)** `gh release view v0.2.0` shows the release published, neither a draft nor a pre-release, its tag on the merge commit, or on a later commit of `main` that passed CI.
- **A9 (User, after the merge)** The upgrade check, in VS Code, in a folder not switched to `phase-kit-dev`: `/plugins`, refresh the `phase-kit` marketplace, update the plugin to 0.2.0, then in a new session type `/phase-kit` and see the nine skills listed. Then merge exam-practice-simulator's pull request and, in a new session there, ask "Which phases can start?" with `/phase-kit:phase-start`. Expected: no stop about the contract.

## 7. Tasks

In order. Each task takes one working session or less. Nothing needs measuring first: §4.3.1's probe and §2.2's check of exam-practice-simulator were made while writing this SPEC.

| ID | Task |
|---|---|
| T1 | `FB-29`: the fix, its tests, the deliberate bugs, and `kit-bugs` without its line (§4.3.1). The pull request opens as a draft (P6-D1). |
| T2 | `FB-30`: the status line in the template, the three skills and the sample project (§4.3.2). |
| T3 | The version, the CHANGELOG entry and the README (§4.3.3). |
| T4 | The gates-on run, on-1 to on-4 (§4.3.5). Then ask Daniel for A3. |
| T5 | After A3: on-5 and on-6. |
| T6 | The gates-off run, off-1 to off-3, the two parallel phases included (§4.3.6). |
| T7 | off-4 to off-6: its release, and the review of the assumptions. |
| T8 | exam-practice-simulator's move, up to its pull request (§4.3.7). |
| T9 | The findings of the runs: the fixes Q6 allows, each tried again, and the rest in the feedback register. Then specification v0.12 (§4.3.8). |
| T10 | ACCEPTANCE.md (§4.3.9), and the CHANGELOG entry's final text and date. |
| T11 | The handover: P6's draft updated and marked ready, with one CI run on its last commit. |

## 8. Done criteria

The checks that must all pass before the phase is merged.

- [ ] All tasks done
- [ ] The checks in CLAUDE.md pass locally, in both Windows shells, and CI's six jobs pass on the pull request
- [ ] The new tests are shown able to fail with deliberate bugs, and the handover records which tests caught each bug
- [ ] A1 to A7 pass, Daniel's A3 included
- [ ] ACCEPTANCE.md gives every requirement of §4.2's table a result, with A8 and A9 waiting for the release
- [ ] Every finding of the runs is fixed and tried again, or in the feedback register with Daniel's decision
- [ ] exam-practice-simulator's pull request is open, with its CI green and its rows seen by Daniel
- [ ] The specification is at 0.2.0 (`W-2`)
- [ ] The two run folders are deleted, once everything in them is pushed, with any memory notes their sessions saved
- [ ] CLAUDE.md is within its budget
- [ ] HANDOVER.md is up to date, with every decision and the "For later phases" items

**After the merge** (`phase-close` checks them before it marks the phase `Done`):

- [ ] `release` published `v0.2.0`, and checked what was published (A8)
- [ ] The upgrade check in CLAUDE.md's Release section passes (A9)
- [ ] exam-practice-simulator's pull request is merged, and 0.2.0 works there (A9)
- [ ] CLAUDE.md, the specification, the register and ACCEPTANCE.md record the release
- [ ] Plan §5.4 has no `Open` item

## 9. Open questions

| # | Question | Draft assumption |
|---|---|---|

### 9.1 Answered questions

| # | Question | Decision |
|---|---|---|
| Q1 | Where do the two runs live? The try repository already holds Plant Water, and `project-init` has to be tried creating a repository and pushing to an empty one. | In two new private repositories on Daniel's account, `davamix/shelf-life-on`, which `project-init` creates, and `davamix/shelf-life-off`, which Claude creates empty. Daniel gave the go-ahead in this review to create them, and to push, merge, tag and publish in them. They stay until Daniel deletes them. |
| Q2 | How much of the gates-on run does Daniel drive himself? The plan says he runs the acceptance on his PC, and only a person sees the real questions and stops. | One part, A3: from P1's merge to P2's start, in VS Code, about half an hour. It has the stops no session can show: `pr`, `skills`, and `phase-spec` before and after the documents. P5's check already showed him `project-init`'s round. The other way, the whole run by hand, would take him several hours. |
| Q3 | `DO-11` says the status line names the release being built, and that only `project-init` and `release` write it. Once 1.0.0 is out, `plan-draft` plans the next release later, so neither of those two skills can name it. What does the line say then? | It lists the releases that are out, and says that the next one, if one is being built, is in plan §5.1 (§4.2). It is never wrong, and no skill has to keep it current. Specification v0.11 says so in `DO-11`. |
| Q4 | Plan §5.3 counts `WF-8`, parallel phases, as tried by P2 and P3, but they ran one after the other. Does P6 try it? | Yes, in the gates-off run, where two small phases are built at once in two worktrees (§4.3.6). Plan v0.10 says so: §5.2, §5.3's row on `WF-8` and PQ-3; its §2.1 now lists the kit feedback file's template. |
| Q5 | When is exam-practice-simulator's pull request merged? After it, that project needs kit 0.2.0: the installed 0.1.0 would stop there. | After the release, once Daniel has updated his installed kit, as part of A9. P6's own pull request needs it only open and green. P6 is closed once it is merged. |
| Q6 | Which of the faults the runs find are fixed in 0.2.0? | Those that stop the lifecycle, give a wrong result or break a requirement of §4.2's table: fixed on P6's branch, after asking Daniel (the `deviation` gate is on), and tried again. Every other finding goes into the feedback register as the next `FB-n`, for a later release. Daniel decides each one. |

## 10. Change log

| Version | Date | Changes |
|---|---|---|
| 0.2 | 2026-12-12 | Review: agreed, Ready. Q1 to Q6 answered as drafted, with Daniel's go-ahead for the two private repositories (Q1). Quotes specification v0.11, whose `DO-11` records Q3; plan v0.10 records Q4 and Q5. `W-2`'s specification version becomes v0.12. |
| 0.1 | 2026-12-12 | First draft |
