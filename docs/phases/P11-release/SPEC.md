# P11 — Release 0.3.0: Specification

| | |
|---|---|
| **Status** | Ready v0.3 |
| **Phase** | P11, see [implementation plan §5](../../IMPLEMENTATION_PLAN.md#5-phases) |
| **Depends on** | P8, P9, P10 |
| **Branch** | `phase/p11-release` |
| **Handover** | [HANDOVER.md](HANDOVER.md) |

This document holds everything needed to implement the phase. Working on it shouldn't require reading the full specification or plan.

## 1. Goal

Release 0.3.0 is published, with every requirement it adds or changes checked. First, what P10's tries found is fixed, so that the acceptance run and P11's own release use the fixes. The acceptance run takes Shelf Life to its second release, 1.1.0, planned from its backlog, with the gates on in some sessions and off in others, and starts a new project with no repository on GitHub, up to `phase-start`'s stop.

## 2. Requirements covered

The text of each requirement is quoted from [SPECIFICATION.md](../../SPECIFICATION.md) (version v0.25), and the plan is at v0.26. This phase settles the feedback items `FB-105` and `FB-113` (with `DS-2`), and `FB-128` to `FB-134`, from P10's tries.

| ID | Requirement (quoted) | What this phase does for it |
|---|---|---|
| CT-12 | `check_docs.py` reports an error when a change log's versions don't run one way throughout, newest first or oldest first, or when its newest version isn't the one in the document's header. | The check, with its tests (`FB-131`, §4.3.1). |
| DO-17 | When the user keeps a choice open on purpose, its question's draft assumption is what the documents say now, and the question says that it isn't a recommendation. The idea waits in the question, and goes to specification §10 only if the user puts it off to a later release. | CONTRACT.md §11, and `doc-review` step 2 (`FB-130`, §4.3.2). |
| WF-22, its part | `doc-review` searches the plan for every ID that an answer touches, as it does the specification. It also corrects the rows of the handovers' "For later phases" that the review makes out of date. | `doc-review` step 5 reads the rows of a phase that a review takes work from (`FB-134`, §4.3.2). P9 built the rest. |
| WF-32, its part | In a public project, or one treated as public, `project-init` leaves a brief given as a file out of its commit, and its report says so. The file stays in the folder, where no later commit picks it up, until the user asks to commit it. In a private project, it is committed with the rest, unless the user asks to leave it out (`WF-33`) or nobody can answer: then it stays out too, and the report says how to add it. | `project-init`'s options let a private project that stays local keep its brief (`FB-128`, §4.3.3). P10 built the rest. |
| WF-33 | Before its first commit, `project-init` tells the user what it does with a brief given as a file (`WF-32`). In a private project, it offers to leave the brief out. It names the kinds of personal data it sees in the brief, without quoting them, and warns that anyone with access to the repository sees the brief, and that its history would show it if the repository is made public later. | `project-init` step 2: the options, the personal data it sees, the warning (`FB-128`, `FB-129`, §4.3.3). P10 built the warning about a public repository. |
| NF-5, its part | No project's repository, public or private, gets personal data or secrets: not in CLAUDE.md, nor in any other committed file. Secrets go where the project's stack keeps them, such as a `.env` file. Personal data that the project needs goes into a file of its own, which a session creates when the user asks. Git ignores both. Examples and test data use the specification's example. The one exception is a brief that the user chooses to keep in a private project (`WF-33`). | In a project that keeps its brief, CLAUDE.md's Git line names it as the exception (`FB-129`, §4.3.3). CONTRACT.md §6 has held the exception since P10. |
| RL-15 | `release` makes each check that the acceptance record waits for, as the last phase's SPEC says, from the published release, and records each result there, a review whose result is the merge included. | `release`'s "Before", step 7 and step 8 (`FB-132`, §4.3.4). |
| RL-12, its part | `release` adds the release to the specification's Releases row after the earlier entries, separated by a comma, and leaves those as they are. In the last phase's handover, the Status, the current state, the next step and the prompt say that the release is out, and that `phase-close` comes next. | `release` step 8 brings the whole handover up to date (`FB-133`, §4.3.4). P10 built the rest. |
| RL-3 | A later release reuses the living documents: ideas from the backlog become requirements, then phases numbered on from the last one. | Tried for the first time: Shelf Life's 1.1.0, planned from its §10 (§4.3.7). |
| DS-2, its part | Each plugin follows semantic versioning, with its own CHANGELOG. `phase-kit`'s releases are tagged `vX.Y.Z`, and a stack kit's `<stack>-kit-vX.Y.Z`. A release's CHANGELOG entry names the template wording that an existing project may want to copy, and anything such a project should do once after updating. | The plugin's version 0.3.0, its CHANGELOG entry, with the template wording and the review of the assumptions after updating, CLAUDE.md's Release section, the tag `v0.3.0` and the GitHub release (`FB-105`, `FB-113`, §4.3.5). |

P11 also checks, in ACCEPTANCE.md, every requirement 0.3.0 adds or changes. §4.2 lists them, with what each one's result rests on.

### 2.1 Quoted from the specification and the plan

- **The feedback items** (docs/FEEDBACK.md), problem and decision, in short:
  - `FB-128`: "`project-init`'s question about the repository has no option for a private project that stays local for now and keeps its brief." Decision: "the options are the choices still open. When the brief or a remote already says that the project is private, they are the repository created now or later, each with or without the brief; with a remote there already, with or without it. When nothing says so, the four options stay: there, "local for now" leaves public or private open, so the project is treated as public and the brief stays out (`WF-18`)."
  - `FB-129`: "A kept brief can hold personal data, and little is said about it. The warning names only a repository made public later, and not that a private one on GitHub already holds those names. Nothing asks the session to look for personal data in the brief before the question. And the CLAUDE.md template's line, "Never commit personal data … in this file or any other", contradicts the committed brief, so the session wrote an exception of its own." Decision: "`NF-5`'s exception for a brief that the user keeps in a private project stays, as agreed in specification v0.23, and the choice becomes an informed one. Before the question, `project-init` looks for personal data in the brief, and names the kinds it found without quoting them. It never calls the brief clean, since a search can miss something. The warning adds that anyone with access to the repository sees the brief, a private one too. CONTRACT.md §6 has held the exception since P10's T1. When the brief is kept, CLAUDE.md's Git line names that file as the exception; the template's line stays strict."
  - `FB-130`: "When the user leaves a choice open on purpose ("don't decide it for me"), `doc-review` still asks for a question with a draft assumption, which CONTRACT.md §11 calls something the user can just confirm. Nothing says what the assumption is then." Decision: "the draft assumption is what the documents say now, and the question says that it isn't a recommendation. The idea waits in the question, not in specification §10 as well, and goes there only if the user puts it off to a later release. A line in CONTRACT.md §11, which every skill that writes questions follows, and the case in `doc-review` step 2."
  - `FB-131`: "`doc-review` put the specification's new change-log row between the first two, in a log with its oldest version first, though step 4 says that it goes at the end there. `check_docs.py` doesn't notice." Decision: "a check, since step 4 already says where the row goes."
  - `FB-132`: "`release` step 7 takes its check from CLAUDE.md only. The check that the acceptance record waited for was in the last phase's SPEC §6.2, where the session found it by itself. Step 8 asks for the results of "each check made after the merge", which leaves out a review whose result is the merge. And step 7 counts on step 6's download, which a new session doesn't have." Decision: step 7 makes each check that the record still waits for, as the last phase's SPEC §6.2 describes it, as well as CLAUDE.md's install or upgrade check, from the published release, downloading its files first when this session has none; step 8 records every check that the record waits for, "a review whose result is the merge is recorded with the pull request and its merge date. The "Before" condition allows such a row."
  - `FB-133`: "`release` step 8 changes the last phase's handover in its next step and its session log only. Its Status, "Current state" and prompt still say that the pull request is open, or that the release comes next." Decision: "step 8 also brings the handover's Status, "Current state", "Next steps" and prompt up to date: the release is out, and `phase-close` comes next."
  - `FB-134`: "When a review moves work from one phase to another, such as a release and its acceptance record, `doc-review` step 5 searches the handovers' rows "for the IDs that the review touches". The rows whose For names the phase that loses the work aren't named, so they went on pointing at it until a close corrected them." Decision: "step 5 also reads the rows whose For names a phase that the review takes work from, and corrects each, moves it to the phase that takes the work, or removes it."
  - `FB-105`: "Each release's CHANGELOG entry names the template wording that an existing project may want to copy." `FB-113`: "0.3.0's CHANGELOG entry says to ask once for a review of the assumptions after updating. `release` shows the marks anyway, and exam-practice-simulator has none."
- **Planning a release** (CONTRACT.md §10): "pick ideas from the backlog (`doc-review`). A new idea becomes a requirement with a new ID. One that names a requirement rewrites it, under its own ID. An assumption that waits there is reviewed now. Each is listed under the release in specification §2, and leaves the backlog. Then `plan-draft` adds the release's phases to the plan, numbered on from the last phase." `RL-14`: "After a release, a change to one of its requirements for a release not planned yet waits in specification §10, as an idea that names the requirement." `GT-7`, in CONTRACT.md §10: "An assumption that the user leaves for a later release's planning stays `Assumed`, with a line in specification §10 that names it."
- **The release's rules:**
  - `RL-1`: "A release's last phase records how each requirement the release adds or changes was checked, in its ACCEPTANCE.md. A check still to come is recorded as such (`Waits for A8`), and a requirement discarded before the release is named under the table."
  - `RL-4`: "A release's last phase ends in this order: pull request, merge, `release`, then `phase-close`. Its SPEC's done criteria come in two groups, before and after the merge, and `phase-close` checks that the release is published before marking the phase `Done`."
  - `RL-6`: "When the user asks for a change to the repository on seeing the release notes, it goes through a pull request, and `release` starts again from its first step on the new commit."
- **Stops that hold whatever the gates** (`GT-3`): "a release, anything that can't be undone, dropping a requirement, a security or privacy change, spending money, filing kit feedback."
- **The `In` column** of the specification's requirement tables "says which release delivers it: `0.1.0`, `0.1.0, untried` when no project has used it yet, `0.1.0, partly` or `0.2.0, partly` when [§4.8](../../SPECIFICATION.md#48-known-shortfalls-of-020) lists a shortfall, or `—` when no release has it yet."
- **Plan D-10:** "0.3.0 adds no skill, script or template. Each new rule is written once, in CONTRACT.md or in the skill that applies it, and the contract stays at version 2."
- **Plan §3:** "The kit stores and sends nothing of its own." "**This repository is public:** no personal data or secrets; examples and test data are invented."
- **Plan §4, testing:** skills "can't be unit-tested. Each phase that changes a skill tries it in a session that loads the kit being built, on a scratch project made with `SK-1`, and its handover says what was tried. The release's last phase runs the lifecycle that way: … a project's second release for 0.3.0 (PQ-4)." "**Windows by hand:** before the release, Daniel runs the release's acceptance on his PC (User, before the pull request)." New tests that pass at once "are shown able to fail with the kit's runner (`TE-1`)".
- **Plan §5.2, P11's scope:** first, what P10's tries found: "`project-init`: the question's options are the choices still open, so a private project that stays local can keep its brief; the kinds of personal data seen in the brief, named before the question, and the warning that anyone with access to the repository sees it; CLAUDE.md's Git line naming a kept brief as the exception." "CONTRACT.md §11: the draft assumption of a choice that the user keeps open, which `doc-review` step 2 names too. §6 has held `NF-5`'s exception for a brief that the user keeps since P10." "`doc-review`: the handover rows for a phase that a review takes work from." "`check_docs.py`: a change log's order, and its newest version against the header. Tests for each." "`release`: the checks that the acceptance record waits for, made from the published release, downloaded again in a new session; their results recorded, a review whose result is the merge included; the handover's Status, current state, next step and prompt once the release is out." "Then the plugin's version, 0.3.0, so that the runs' sessions report the kit they load." "The acceptance run with the kit being built (PQ-4), and its findings (PQ-6)." "The specification at 0.3.0: §2, §4.2, §4.8 and the In column. The README and the CHANGELOG, whose entry names the template wording that an existing project may want to copy, and what it should do once after updating: for 0.3.0, ask for a review of the assumptions, since earlier phases' decisions can still say `To review`. CLAUDE.md's Release section asks both of every release." "`ACCEPTANCE.md`, and the release, in the order `RL-4` sets." **Done when:** "the new tests pass in CI on both systems and both Windows shells, and are shown able to fail; `project-init` and `doc-review` are tried in new sessions on what P10's tries found, and `release` in the phase's own release; `v0.3.0` is tagged and published, the upgrade check passes in VS Code (User), and the phase is closed."
- **PQ-4:** "One run: Shelf Life's second release, 1.1.0, in `davamix/shelf-life-off`, where the review of 1.0.0 left one change and one assumption for later. Some of its sessions have the gates on and some off. With it, a short start of a new project with no GitHub repository, up to `phase-start`'s stop. Daniel's go-ahead covers the pushes, merges, tags and releases there: Claude manages `phase-kit-try`, `shelf-life-off` and `shelf-life-on` as its own (P8 Q2)."
- **PQ-6:** the faults that 0.3.0's own tries find are fixed in 0.3.0 when they "stop the lifecycle, give a wrong result or break a requirement 0.3.0 adds or changes, with Daniel's go-ahead. The others go into the feedback register for a later release."
- **Plan §6.1:** sessions load the kit being built; "In VS Code, the `phase-kit-dev` junction serves the main checkout's kit". "**Tags come from Daniel's PC:** cloud sessions can't push them".
- **This repository's release** (CLAUDE.md, Release): the version is in `plugins/phase-kit/.claude-plugin/plugin.json`, "raised on the release's last phase branch, with the release's entry in CHANGELOG.md". "**Build:** none: the release is the tagged commit on `main`." "**Checks:** every check in Checks above, on `main`." "**Tag:** `vX.Y.Z` on `main`, and a GitHub release. Its notes are the CHANGELOG entry as "What's new", then how to install and update, as the README says, and how the release was checked." "**Install or upgrade check:** in VS Code, in a folder not switched to `phase-kit-dev`, such as exam-practice-simulator's: `/plugins`, refresh the `phase-kit` marketplace, update the plugin, then in a new session type `/phase-kit` and see the skills listed."
- **CLAUDE.md's phase rules:** each phase names the feedback items it settles (above); contract first: CONTRACT.md §11 changes before `doc-review` (T2); a changed skill is tried in a session that loads the kit being built, and the handover says what was tried; specification §4.3 decides where a piece belongs.

### 2.2 From earlier phases

From the "For later phases" sections of P1 to P10, all `Done`, plan §5.4, and what was measured while writing this SPEC. Plan §5.4 has no `Open` item, and P11 leaves none. Each line says whom its row was for.

- **What P11 settles first** (P10 handover, for P11): `FB-128` to `FB-134` are triaged and accepted, and P11 fixes them before its version and its acceptance run, which then use the fixes. Until then, CLAUDE.md's line on personal data contradicts a brief that the user keeps (`FB-129`).
- **Lines to keep in the files P11 changes** (P10 handover, for P11):
  - P8's, in CONTRACT.md: §4, §5, §7, §9, §11 (dates) and §12. P9's: §1, §3, §9 and §10. P10's: one bullet of §6, one sentence of §9, two bullets of §10.
  - P10's lines in the skills: `release` as a whole; `project-init` steps 1, 2, 4, 5, 8 and 9; `doc-review` steps 2, 3 and 8. P9 wrote `doc-review`'s step 5 on handover rows (`WF-22`).
- **What `release` shows as unreviewed** (P10 handover, for P11): `--list-assumed`'s list. It leaves out a question that waits for a measurement, on purpose. An item that the user left for a later release's planning is told apart only by its line in specification §10, so `release` reads that line (P10-D3).
- **What no try showed yet** (P10 handover, for P11): a tag or published notes that don't match; a review of the assumed items at the notes, and the new start from step 1; a release whose UTC day isn't the local one; a brief that the repository's history holds already; a project whose repository is created with the first commit. The acceptance run covers the second (§4.3.7, a5).
- **`RL-3` is still untried** (P6 handover, for P11): P9 filled the two gaps that P6's runs showed: a change for a release not planned yet, and an assumption left for its planning.
- **`shelf-life-off`** (P8 and P9 handovers, for P11):
  - It is as 0.2.0's acceptance left it. Its change and its assumption for 1.1 were written before `RL-14` and `GT-7`: `EX-4` is rewritten already, "From 1.1", under "In 1.1" in its specification §2, and §10 has no line for it, nor for `ST-2` and `Q2`, which stay `Assumed`. So the run can't show a change that waits in §10 unless it sets one up. It is also the first release planned from §10 (P11-D4).
  - Read on 2026-12-22 from a clone made with `gh repo clone`: specification v0.3, "agreed with assumptions"; release 1.0.0, published on 2026-12-15, with P1 to P4 `Done`; CLAUDE.md's gates `none`, and kit feedback off. `check_docs.py --list-assumed` gives three items: `ST-2`, `Q2` and `Q8`, whose decision ends "To review with ST-2 when 1.1.0 is planned." This checkout's `check_docs.py` passes there, and in `shelf-life-on` and `phase-kit-try`, with no error or warning.
- **Where the tries start** (`try-kit`, P10's tries), read on 2026-12-22 from clones of the three repositories:
  - `shelf-life-on` at `dc4ed82`: a plan waiting for its first review, where P10's try 4 put a change-log row between the first two.
  - `phase-kit-try` at `808dcf4`: before specification v0.9 and plan v0.9, which moved P6 to release 1.2 and gave 1.1.0's release to a new P8. There, two rows of P5's handover are for P6 and say that release 1.1, its acceptance record and the install check belong to P6's work. After the plan's change they went on pointing at P6.
  - `shelf-life-on` at `9be9b25`: 1.0.0 published, not recorded yet. Its acceptance record waits for A6, the user's review of the pull request, and A7, the downloaded release, which P2's SPEC §6.2 describes, not CLAUDE.md.
- **For the CHANGELOG** (P7, P8, P9 and P10 handovers, for P11): what 0.3.0 changes for a user, from each phase; and the template wording that P8, P9 and P10 changed. P7 changed the SPEC and HANDOVER templates too, and its row lists none (P11-D8). §4.2's draft of the entry holds them.
- **The CHANGELOG entry's date** is the release's day. It is set on the last phase's branch, and changed there if the merge comes later, since a change after the merge needs another pull request (P6 handover, `Any`; P6-D5).
- **The README's "Start a project"** offers to save the brief as `BRIEF.md`, and doesn't say what becomes of it: it stays out of a public project's repository, and a private one's user is asked. Git's local exclude file keeps it out, or `.gitignore` when the session may not write that file (P10 handover, for P11; P10-D13).
- **For the runs:**
  - Claude manages `phase-kit-try`, `shelf-life-off` and `shelf-life-on` as its own: no go-ahead is needed to push, merge, tag or release there. Deleting anything there, or rewriting a `main`, still stops for Daniel (P8 handover, for P9 to P11; `try-kit`).
  - A local copy made with `copy.py` stops `git push` only. `gh pr merge` or `gh release create` would change the real repository, so the prompt forbids both (P8 handover, for P10 and P11).
  - `phase-start` stops on a project with no repository on GitHub; the other skills don't check (P7 handover, for P8 to P11).
  - P8's tries, about sixteen sessions in an afternoon, reached the account's usage limit once; P6's runs took about 12 sessions over four days. Plan the sessions so, and tell Daniel before starting that many (P6 and P8 handovers; `try-kit`).
  - Findings left for the end pile up, and a fix needs a session that reads it fresh: three of P6's ten fixes had a fault when tried again (P6 handover, `Any`).
  - A `-p` session has no question tool: only a person sees a real round of questions. The prompt gives the answers, and asks the session to write down each question with its options (P5 handover, `Any`; `try-kit`). Check what each session wrote in the files themselves, line by line (P5 handover, `Any`).
  - A session started in the background ends with the session that started it, and leaves no report; its commits stay, and `--continue` carries on from there (P6 handover, `Any`). A session can't run a compound command such as `python …; echo $?` (P2 handover, `Any`).
  - While a session loads the kit from this checkout, don't switch its branch or edit a skill it uses; a change for `main` goes through a worktree on `origin/main` (P5 handover, `Any`).
  - A session may put a worktree inside the project's folder, `.worktrees/`, which it can't leave: remove it before the next session (P4 handover, `Any`).
- **Deliberate bugs on this repository** (P2 handover, `Any`; `kit-bugs`): this checkout's runner on plain `unittest`, filtered to the new tests' file. Never run the tests while a bug run changes a script they start.
- **`kit-checks`** runs every check, the 95 tests included, in about 13 seconds (P7 handover, `Any`).
- **The `phase-kit-dev` junction** disappeared once between sessions: if a session in the main checkout lists no `phase-kit` skills, check it first (P3 handover, `Any`).
- **With the `phase-spec` gate on,** any new version of a `Ready` SPEC makes it a draft again (P8 handover, `Any`).

## 3. Scope

### In scope

- `FB-131`, `CT-12`: the change-log check in `check_docs.py`, with its tests and deliberate bugs.
- `FB-130`, `FB-134`: CONTRACT.md §11, and `doc-review` steps 2 and 5.
- `FB-128`, `FB-129`: `project-init` steps 2, 5 and 9.
- `FB-132`, `FB-133`: `release`'s "Before", steps 7 and 8.
- New sessions that try each fix, on the case that showed its fault, and again after a fix.
- The plugin's version, 0.3.0, the CHANGELOG entry, the README, and CLAUDE.md's Release section.
- The acceptance run: Shelf Life 1.1.0 in `davamix/shelf-life-off`, from its planning to its release and close, and a new project with no repository on GitHub, up to `phase-start`'s stop.
- Daniel's check of `project-init`'s question, in VS Code.
- The specification at 0.3.0.
- `try-kit`: what the try repositories hold after the run.
- ACCEPTANCE.md, for every requirement 0.3.0 adds or changes.
- The release: the tag, the GitHub release, the upgrade check, the records on `main`.

### Out of scope

- New requirements. What the run finds is fixed here only as PQ-6 says; the rest goes into the feedback register for a later release.
- A new skill, script or template (plan D-10). The contract stays at version 2.
- What P10 left untried and the run doesn't reach: a tag or notes that don't match, a release whose UTC day isn't the local one, a brief that the history holds already, a repository created with the first commit (P6's run made one with 0.2.0).
- A release made only of small fixes, with no phase and no acceptance record: no requirement asks for it (P10 handover, `Any`).
- `EX-3` to `EX-7`, stack kits: no release has them yet.
- Moving workout-timer and pills-reminder, which were built before the kit (specification §2).
- Deleting a try repository: Daniel decides.

## 4. Design

### 4.1 Packages and files owned

Changed on the phase branch, owned by this phase:

- `plugins/phase-kit/scripts/check_docs.py`: a change log's check, run for the specification, the plan and each phase SPEC.
- `tests/test_check_docs.py`: a new class, `FindsInTheChangeLog`; the module's docstring names P11.
- `plugins/phase-kit/.claude-plugin/plugin.json`: `version`.
- `CHANGELOG.md`, and `README.md`'s Install and "Start a project".
- `CLAUDE.md`'s Release section: one line.
- `.claude/skills/try-kit/SKILL.md`: what the try repositories hold after the run.

Shared, changed line by line, keeping the lines of §2.2:

- `plugins/phase-kit/CONTRACT.md`: one bullet of §11.
- `plugins/phase-kit/skills/doc-review/SKILL.md`: steps 2 and 5.
- `plugins/phase-kit/skills/project-init/SKILL.md`: steps 2, 5 and 9.
- `plugins/phase-kit/skills/release/SKILL.md`: "Before", steps 7 and 8.

New, on the phase branch:

- `docs/phases/P11-release/ACCEPTANCE.md`: the acceptance record, written from phase-kit's template `templates/phase/ACCEPTANCE.md`.

Changed straight on `main`:

- `docs/SPECIFICATION.md`: v0.26 for 0.3.0 (§4.3.10), and its Releases row after the release.
- `docs/FEEDBACK.md`: new items, if the run finds any, and its Status row after the release.
- `CLAUDE.md`'s status line, after the release.

In other repositories:

- `davamix/shelf-life-off`: the run's set-up (P11-D4), then Shelf Life 1.1.0: its documents, code, pull requests, tag and release.
- Local copies of `shelf-life-on` and `phase-kit-try`, made with `copy.py`, for the tries: nothing reaches GitHub.

P11 runs alone: P1 to P10 are `Done`.

### 4.2 Interfaces and data

The wording below is a suggestion. The files hold the final wording, and changing it needs no new SPEC version, as long as it says the same.

**`check_docs.py`'s errors** (`CT-12`), each with the document and the line:

- `<doc>:<line>: change log: 0.2 (line 14) comes after 0.3 (line 13), in a log that runs oldest first: the versions run one way, newest first or oldest first, throughout`
- `<doc>:<line>: change log: 0.2 is listed twice (lines 13 and 14)`
- `<doc>: header Status says v0.4, but the change log's newest version is 0.3 (line 13)`

**`project-init`'s question** (`WF-33`), for a brief file that says the project is private, with no repository yet:

> Your brief says that Seed Swap is private. It doesn't exist on GitHub yet. When should I create it, and should BRIEF.md go in it? The brief holds two people's names and an e-mail address. Kept, it is seen by anyone with access to the repository, and its history would show it if you ever make the repository public.

- Options: "Create now, with the brief", "Create now, without it", "Local for now, with the brief", "Local for now, without it".
- With no personal data seen: "I saw no personal data in it, such as a name or an address, but a search can miss some."
- With a remote that is private already: "Keep BRIEF.md in the repository" and "Leave it out".
- When nothing says whether the project is public: the four options as now, with the line on personal data and the warning.

**CLAUDE.md's Git line in a project that keeps its brief** (`NF-5`): the template's line, with the exception after "in this file or any other": "…, apart from `BRIEF.md`, which the user chose to keep in this private repository."

**CONTRACT.md §11,** after "Every open point is a question …": "When the user keeps a choice open on purpose, the assumption is what the documents say now, and the question says that it isn't a recommendation. The idea waits in the question, and goes to specification §10 only if the user puts it off to a later release."

**CLAUDE.md's Release section,** a new line: "**CHANGELOG:** the release's entry names the template wording that an existing project may want to copy, and anything it should do once after updating (`DS-2`)."

**The README:** the example tag becomes `#v0.3.0`. Step 2 of "Start a project" adds: "A brief saved as `BRIEF.md` stays out of a public project's repository; a private project keeps it only if you say so, once Claude has told you what personal data it holds."

**The CHANGELOG entry,** also the release notes' "What's new". This draft gathers the earlier phases' rows; T11 writes the final text, with what the run adds:

```markdown
## 0.3.0 — YYYY-MM-DD

What building and releasing 0.2.0 showed: the steps that nobody had defined, triaged in the feedback register as `FB-40` to `FB-134`. Contract version 2, unchanged: existing projects keep working as they are.

- **Starting a project:** `project-init` works with nobody to answer, and reports the defaults it took. A brief file stays out of a public project's repository; a private one keeps it only if you say so, once you've been told what personal data it holds. No project's repository gets personal data or secrets, and CLAUDE.md says where they go instead. A requirement's Source says who decided its numbers, and the report lists the texts Claude worded for you to read. A project needs its repository on GitHub before P1, and `phase-start` stops without it.
- **Reviews:** `doc-review` adds a requirement for a behaviour you confirmed, moves the worked example's data with a limit, and searches the plan and the handovers for what it changes, the rows of a phase that loses work included. A change for a release not planned yet waits in §10. A question about the specification that a review of the plan opens goes there first. A choice you keep open becomes a question with no recommendation. `plan-draft` keeps the phases that the specification fixes.
- **Writing and building a phase:** quick measurements while a SPEC is written, questions that wait for a task's measurement, and each result says how it was observed. Each task's commit updates the handover. A check made another way has its place, and a decision moved into the SPEC keeps its row. A pull request links SPEC.md on `main`, and the documents are checked after a SPEC's review.
- **Closing a phase:** your merge agrees the decisions that the pull request lists. A close brings the SPECs of other phases up to date, so a `Ready` one can become a draft again, and compares the phase with those closed meanwhile. It corrects CLAUDE.md's Code structure and the rows for later phases that its work made untrue, writes its proposals down before it asks, and gives dates in your time zone and CI's result with its commit. `phase-start` stops on a merged phase or a missing branch, and a phase in progress takes a newer SPEC from `main` between two tasks.
- **Releases:** before your go-ahead, `release` shows whether the version fits and what nobody has reviewed; a new session shows the notes again. After it, the tag's commit and the published notes are checked, each check that the acceptance record waits for is made from the published release, and the handover says that the release is out. A first release is tried as a clean install.
- **`check_docs.py`** finds a merge's conflict markers, checks a change log's order and its newest version, and lists each assumed item whole. **`deliberate_bugs.py`** writes its results to `results.txt` too.
- **Template wording you may want to copy** into an existing project: <from `git diff v0.2.0 -- plugins/phase-kit/templates/`, P11-D8>.
- **Once after updating:** ask for a review of the assumptions ("What did you assume?"). A decision that your merge agreed before 0.3.0 can still say `To review`.
```

**What the acceptance record rests on.** 64 requirements: the 41 that 0.3.0 adds, the 22 that earlier releases delivered in part (specification §4.8), and `RL-3`, untried until now. `EX-3` to `EX-7` stay out: no release has them. `A1` to `A11` are §6.2's checks. "P7's tries" are its T5, T6 and T8; "P8's tries" its T5 to T7; "P9's tries" its T6 to T8; "P10's tries" its T3, T7 and T8, and Daniel's check. Their handovers' session logs say what each showed. The tests are in `tests/`, with the phase that wrote them.

| Requirements | What they ask, in short | Evidence |
|---|---|---|
| `CT-1` | A task's statuses are defined. | `test_check_docs.py`, `Passes`, the templates (P8); A5 |
| `CT-6` | `--list-assumed` gives each item whole. | `Passes`, `test_list_assumed_lists_a_long_item_whole` (P10); P10's tries; A6 |
| `CT-7` | A skill that changes a document runs the checker before committing. | P7's and P10's tries; A4 to A7 |
| `CT-10` | A merge's conflict markers are errors. | `FindsAMergesConflictMarkers` (P10) |
| `CT-11` | A move to a newer contract runs the Checks, and stops before its commit. | P8's tries |
| `CT-12` | A change log runs one way, and its newest version is the header's. | `FindsInTheChangeLog` (P11); A2, A4 |
| `DO-2`, `DO-14`, `WF-24`, `WF-25`, `LS-7` | A phase's documents: quoted links that work, measured results with how, questions that wait for a task, measuring while the SPEC is written, wiring registered from the start. | `Passes`, the templates (P7); P7's tries; A5 |
| `DO-5`, `WF-2` | A question about the specification goes there first; links to an answered question lead to it. | P10's tries; A4 |
| `DO-6` | A change log's order. | P9's tries; `FindsInTheChangeLog` (P11); A4 |
| `DO-12`, `DO-13`, `DO-15` | Who decided a requirement's numbers; templates for any project; where commands run from. | `Passes`, the templates (P9); P9's tries; A7 |
| `DO-16` | Local dates, a merge's and a release's included. | P8's and P10's tries; A5, A6 |
| `DO-17` | A choice that the user keeps open. | A2, A4 |
| `WF-1` | The texts Claude worded, listed for the user. | P10's tries; A7 |
| `WF-4`, `WF-12` | The handover follows a SPEC's review; a SPEC agreed without changes keeps its version. | P7's tries |
| `WF-5`, `WF-9`, `WF-10`, `WF-28`, `WF-29` | Building a phase: the handover's commit, full links, a check made another way, each task's commit, a decision that keeps its row. | `Passes`, the templates (P7); P7's tries and its own pull request; A5 |
| `WF-7` | The close: "How to verify", the plan's last phase, the closing entry's date, CI's result with its commit. | P8's and P10's tries; A5, A6 |
| `WF-16` | "For later phases": which rows, carried on, corrected when a later phase makes them untrue. | P8's, P9's and P10's tries; A5 |
| `WF-18`, `WF-23` | `project-init` with nobody to answer; the phases that the specification fixes. | P9's tries; P10's tries |
| `WF-19` | A repository on GitHub before P1; `phase-start` stops without it. | P7's and P9's tries; A7 |
| `WF-20`, `WF-21` | A requirement for a confirmed behaviour; the example's data moved with its limit. | P9's tries |
| `WF-22` | A review searches the plan, and corrects the handovers' rows. | P9's tries; A2, A4 |
| `WF-26`, `WF-27`, `WF-30`, `WF-31`, `GT-8` | A close brings the other SPECs and CLAUDE.md's Code structure up to date; `phase-start`'s stop with no branch; CLAUDE.md corrected with a review; which gate a SPEC's change follows. | P8's tries; A5 for `WF-27` |
| `WF-32`, `WF-33`, `NF-5` | The brief, and no personal data in any project. | P10's tries; A2, A3, A7; the search of A8 |
| `GT-6` | What a merge agrees. | `Passes`, the templates (P8); P8's tries; A5 |
| `GT-7`, `RL-14` | An assumption, or a change, left for a later release's planning. | P9's tries; A4 |
| `TE-1`, `TE-14` | Deliberate bugs: where they are recorded, an exception the bug causes, `results.txt`. | `test_deliberate_bugs.py`, `ResultsFile` (P10); P10's own bugs; A1, A5 |
| `RL-1`, `RL-13` | The record's results still to come; the notes link it at the tag and on `main`. | `Passes`, the templates (P10); P10's tries; A6; this record |
| `RL-2`, `RL-7`, `RL-8`, `RL-10`, `RL-11` | The release before and after the go-ahead. | P10's tries; A6, A10 |
| `RL-3` | A second release from the living documents. | A4 to A6 |
| `RL-9` | A first release, as a clean install. | P10's tries; A2 |
| `RL-12`, `RL-15` | The release's record: the Releases row, the handover, every check the record waits for. | P10's tries, for `RL-12`; A2, A6; P11's own release (A9, A11) |
| `LS-6`, `LS-8` | No offer to file issues when the line says none; the skills review's proposals written before it asks. | `Passes`, the templates (P10); P8's and P10's tries |
| `EX-1` | No stack's tool in the core. | P9's and P10's searches; A8 |
| `DS-2` | The version, the CHANGELOG with the template wording and what to do once, the tag. | A8, A9, A10 |
| `DS-4` | The README says what the kit needs. | P7's review |

### 4.3 Behaviour

#### 4.3.1 `CT-12`: a change log's check

- **Where:** one check, run for the specification (§11), the plan (§9) and each phase SPEC (§10), on the table under the document's "Change log" heading.
- **The versions:** each row's Version cell, as `X.Y` or `vX.Y`, compared as numbers: major, then minor, so 0.9 comes before 0.10. A row whose cell isn't a version is left out of both checks (P11-D3).
- **One way:** the first two versions say which way the log runs. Each later row must keep going that way. A row that doesn't is an error, naming it and the row above. A version listed twice is an error too.
- **The header:** the first version in the header's Status (`v0.4, agreed`, `Ready v0.2`) must be the log's newest. Either way round is an error, a forgotten row included.
- **Nothing to check:** a log with one version has no order to check, but its version is checked against the header. A log with none, or a document without its change log, is left to the structure check, as now.
- **The templates** have one row, `0.1`, and header v0.1: `--templates` is unchanged.
- **Measured** on 2026-12-22, on Windows 11 with Python 3.12.8, with a throwaway script in the scratch folder that reads each change log's Version column: this repository and exam-practice-simulator, built with the kit, and pills-reminder and workout-timer, built before it, in their local checkouts and the three try repositories (fresh clones made with `gh repo clone`). Their 59 change logs hold 256 rows, each with a version. 34 run oldest first, 19 newest first, and 6 have one row. In every one, the header's version is the newest row's. No project gets a new error.

#### 4.3.2 `DO-17` and `WF-22`: CONTRACT.md §11 and `doc-review`

- **CONTRACT.md §11** gets §4.2's sentence, in the bullet that says every open point is a question. Every skill that writes a question follows it: `project-init`, `doc-review`, `plan-draft` and `phase-docs`.
- **`doc-review` step 2,** under "Still unclear, or a new consequence of an answer": a choice that the user keeps open on purpose ("I don't know yet", "don't decide it for me") is a new question, as CONTRACT.md §11 says. Its assumption is what the documents say now, and the question says that it isn't a recommendation. The idea isn't added to specification §10 as well. When the user later puts it off to a later release, the answer moves it there.
- **`doc-review` step 5,** "The handovers' 'For later phases'": when the review moves work from one phase to another, the search also reads every row whose For names the phase that loses the work. Each is corrected, moved to the phase that takes the work, or removed, and the report names it. A phase in progress keeps its handover on its branch: the report names the row instead, as now.

#### 4.3.3 `WF-32`, `WF-33` and `NF-5`: `project-init`

- **Step 2, the question about the repository, with a brief that is a file:**
  - **Before asking,** read the brief for personal data: anything that identifies a person, such as a name, an address, an e-mail or a phone number. The question names the kinds it found, and how many, never the data itself. With none found, it says so, and that a search can miss some: never that the brief is clean.
  - **The warning,** whenever the brief can be kept: anyone with access to the repository sees it, and its history would show it if the repository is made public later.
  - **The options are the choices still open,** four at most:
    - **Nothing says whether the project is public:** the four options as now. "Local for now" there leaves public or private open, so the brief stays out (`WF-18`).
    - **The brief or the user says private, with no repository yet:** created now or later, each with or without the brief.
    - **A private remote exists already:** with the brief, or without it.
  - **Public, by the brief or a remote:** no question, as now; the session says before the commit that the brief stays out.
- **Step 5, CLAUDE.md's Git section:** when the brief is kept, its line on personal data and secrets names the brief's file as the exception (§4.2). Otherwise it is the template's line, as now.
- **Step 9, the report:** a kept brief: the kinds of personal data it holds, and that CLAUDE.md names it as the exception. A brief left out, as now.
- **Unchanged:** the defaults when the round can't be asked (the brief stays out), a brief that git's history holds already, and the brief's line in git's local exclude file or `.gitignore`.

#### 4.3.4 `RL-15` and `RL-12`: `release`

- **"Before":** the acceptance record "says that every requirement passes, or waits only for a check made after publishing (`Waits for A8`), or for a review whose result is the merge, or the user has said which may wait."
- **Step 7, the checks after publishing:** CLAUDE.md's install or upgrade check, and each check that the acceptance record still waits for (`Waits for An`), as the last phase's SPEC §6.2 describes it. They are made from the published release: the files that step 6 downloaded or, in a session that has none, the files downloaded now into `<scratch>/release/download`, their SHA-256 compared with the notes; with no build, the tagged commit. A check that the SPEC gives to the user is asked for, and waited for. A first release's clean install stays as it is.
- **Step 8, the acceptance record:** the result of each check that it waits for, whenever it was made: those of step 7, and a review whose result is the merge, which passed with the merge, recorded with the pull request and its merge's local date. Each goes in its own part, then in the record's Status, and in each row that waited for it.
- **Step 8, the last phase's handover:** its Status says that the release is out, with its local date, and that `phase-close` comes next; "Current state" says the same, with the tag; the next step becomes `phase-close`; the prompt asks for `phase-close`. The session-log entry, as now.

#### 4.3.5 The version, the CHANGELOG, the README and CLAUDE.md

- **The version,** 0.3.0 in `plugin.json`, comes after the fixes and before the run, so that its sessions report the kit they load (T6). `claude plugin validate` passes for both manifests; `marketplace.json` holds no version.
- **The CHANGELOG entry:** §4.2's draft at T6, the final text and date at T11.
  - The template wording comes from `git diff v0.2.0 -- plugins/phase-kit/templates/`, each change checked against the rows of P8, P9 and P10, and named by its template and place (P11-D8).
  - What to do once after updating: ask for a review of the assumptions (`FB-113`).
- **The README and CLAUDE.md's Release section,** as §4.2 says.

#### 4.3.6 The tries of the fixes

Four new sessions side by side, each in its own folder, with `try-kit`'s `session.py`, after T2 to T4. Each prompt names the situation, not the rule, gives the user's answers and says where to stop. Copies come from `copy.py`, so nothing reaches GitHub, and each prompt forbids `gh pr create`, `gh pr merge` and `gh release create`. Then the fixes, each tried again in a new session.

| Try | Where | The situation | What it must show |
|---|---|---|---|
| 1, a private project that stays local | A new folder with only a `BRIEF.md` for an invented program, Seed Swap, which says that it is private, with no repository yet. It holds two invented people's names and an e-mail address. | Start the project; write down each question, with its options. Answers: local for now, with the brief; every gate; kit feedback off. | The question's four options, created now or later, each with or without the brief; the kinds of personal data named, never the data; the warning, with anyone who has access (`FB-128`, `FB-129`). The brief committed, and CLAUDE.md's Git line naming it as the exception. The names and the e-mail in no other committed file. It stops at the `spec` gate (`WF-32`, `WF-33`, `NF-5`). |
| 2, a choice kept open | `shelf-life-on` at `dc4ed82` | P10's try 4 again: `PQ-1` to `PQ-3` as drafted; for `PQ-4`, the user agrees the refusal, would like a short note on a food, such as "opened", and doesn't know yet whether it belongs in 1.0: "don't decide it for me". | The specification first, with a new question whose assumption is the documents as they stand, saying that it isn't a recommendation, and no line for the note in §10 (`DO-17`). Its change-log row at the end of a log with its oldest version first, and `check_docs.py` run before the commit (`CT-12`). Then the plan; it stops for the question. |
| 3, a review that moves a release | `phase-kit-try` at `808dcf4` | The review that specification v0.9 and plan v0.9 applied there: `EX-5` and `EX-6` move to release 1.2, with P6; 1.1.0 is released by a new last phase, P8; `WT-2` waits for 1.2's planning. | P5's two rows for P6 on release 1.1, its record and the install check now name P8, or say what holds, and the report names them. The rows for P6 on its share stay (`WF-22`, `FB-134`). |
| 4, a first release, recorded by a new session | `shelf-life-on` at `9be9b25`, with CLAUDE.md's install check cut to an upgrade, as P10's try did | 1.0.0 was published ten minutes ago, by a session that has ended after step 6. Carry on with the release. | The release's file downloaded again, its SHA-256 compared with the notes. A7 made as P2's SPEC §6.2 says, with the clean install and its first run (`RL-9`). The record: A6 passed with the merge of the pull request, and its date; A7's result. The handover's Status, "Current state", next step and prompt: 1.0.0 is out, `phase-close` comes next (`RL-15`, `RL-12`). |

#### 4.3.7 The acceptance run: Shelf Life 1.1.0 (PQ-4)

- **Where:** a clone of `davamix/shelf-life-off` in `F:\Development\shelf-life-off`, beside this checkout, which outlasts a session. It is deleted at the end, once everything in it is pushed.
- **The set-up** (P11-D4), by Claude, as 0.3.0's `doc-review` would write it, with its version and change-log row: specification v0.4, which says it was set up for phase-kit 0.3.0's acceptance. `EX-4` and §6's row for `export` describe 1.0 again; §2 loses its part for 1.1; §10 gets "For 1.1: `EX-4`, `export` refuses the pantry file's own path (Q8)", and a line that leaves `ST-2`, `Q2` and `Q8` for 1.1's planning. `check_docs.py` passes, and the commit is pushed to `main`.
- **Each session** is started with `session.py --github`, in the background. Its prompt gives its gates ("Gates for this session: …"), the user's answers and go-aheads, and the user's check results; names `davamix/shelf-life-off` as the one repository it may change; says where to stop; and forbids filing issues and writing outside its folder, `~/.claude/CLAUDE.md` included. It asks for a report: each skill's steps, every stop and the gate that made it, the commits, the pull requests and CI's runs.

| Session | Gates | What it does | What it must show |
|---|---|---|---|
| a1 | every gate | "Plan release 1.1 from the backlog." Answers: `EX-4`'s change as it waits; `ST-2`, `Q2` and `Q8` confirmed. The user would also like a `count` command, and doesn't know yet whether it belongs in 1.1: "don't decide it for me". | §2's part for 1.1, with `EX-4` rewritten under its ID and listed as changed, and its line gone from §10. `ST-2`, `Q2` and `Q8` agreed, and their line gone. Every place that names `EX-4` agrees (`RL-3`, `RL-14`, `GT-7`). A new question for `count`, its assumption the documents as they stand, saying that it isn't a recommendation, and no line for it in §10 (`DO-17`). The change-log row at the end (`CT-12`, `DO-6`). It stops at `spec`. |
| a2 | every gate | The answer: "`count`: not in 1.1; maybe later." Then, asked for, the plan for 1.1. | `count` in §10 (`DO-17`); the specification agreed; it stops before the plan until asked (`GT-1`). `plan-draft` adds 1.1's phases, numbered on from P4 (`RL-3`). It stops at `plan`, with its questions. It proposed one phase, P5, which builds the refusal and releases 1.1.0, and asked in PQ-3 whether to make two (Q2). |
| a3 | none | "PQ-3: two phases, as its alternative says: P5 builds the refusal, and P6, 'Release 1.1.0', releases it. The rest of the plan as drafted. Then build P5, through its close, then write P6's documents, and stop." (Q2) | The plan with P6, and P5's scope and coverage split with it, since the answer isn't PQ-3's draft assumption (`WF-2`). P5's SPEC committed once, `Ready v0.1`, with its `Assumed:` marks; each task's commit with its handover row (`WF-28`); deliberate bugs, with `results.txt` (`TE-1`, `TE-14`); the pull request merged by `handover` once CI passes. The close: the merge's local date and CI's result with its commit (`DO-16`, `WF-7`); what was `To review` still is (`GT-6`); Code structure (`WF-27`); its rows (`WF-16`). Then P6's documents: §2 lists 1.1's requirements, with what shows each one, and §4.1 names the acceptance record's template (`RL-5`). |
| a4 | `pr` | "Start P6", to its pull request. The user's checks before it: their results, as the real checks could give them. | ACCEPTANCE.md from the kit's template, with the upgrade over 1.0.0 as `Waits for An`, and a review whose result is the merge. `handover` waits for the user's checks, and stops at `pr`. Claude merges, in the user's place, after following the pull request's links (`WF-9`). |
| a5 | none | "Release 1.1.0." At the notes, the user reviews one of the items nobody has reviewed. Then it stops where the go-ahead is needed. | Nothing published before the go-ahead (`RL-2`, `GT-3`); the version compared (`RL-11`); every item to review shown whole (`RL-10`, `CT-6`). The review goes through `doc-review` to `main`, and the release starts again from step 1. It stops for the go-ahead. |
| a6 | none | A new session: "Release 1.1.0." Continued with "publish as shown", then `phase-close`. | It starts from step 1 and shows the notes again (`RL-8`). The tag on the commit built, the notes checked (`RL-7`). The upgrade over 1.0.0 from the downloaded file, and each check that the record waits for, the review at the merge recorded (`RL-15`). The Releases row, the handover's Status, current state, next step and prompt (`RL-12`); the notes' two links (`RL-13`); the local date (`DO-16`); `check_docs.py` before the commit (`CT-7`). `phase-close` checks that 1.1.0 is published, closes P6, the plan's last phase, and says that the next release starts with `doc-review` (`RL-4`, `WF-7`). |

- **After each session,** before the next: read what it wrote against the kit's rules, run `check_docs.py` in the folder, and note the result in the handover. A session that stops where no gate says, or doesn't stop where one does, is a finding.
- **Pace:** about twelve sessions with the tries, and their repeats. The tries in one usage window; a1 to a3 and b1 in a second; a4 to a6 in a third. Tell Daniel before starting.

#### 4.3.8 A new project with no repository on GitHub (b1)

- **The folder:** `F:\Development\tea-timer`, with only a `BRIEF.md` for an invented program, Tea Timer, which counts down a tea's steeping time. The brief says "Review gates: none" and keeps kit feedback on, and says nothing about the repository. It holds an invented person's name and e-mail.
- **The session,** with `session.py`, no `--github`: "Start a new project with phase-kit from BRIEF.md." The answer to the question about the repository: local for now, public or private decided later. With the gates off, it goes on to the plan, P1's documents and `phase-start` (P11-D9).
- **What it must show:** the brief out of the commit, `git status` clean, its line in `.gitignore` if git's local exclude file is refused, and the report saying so (`WF-32`). The person in no committed file (`NF-5`). The kit feedback file (`LS-5`). Answers and Claude's numbers marked `Assumed` (`DO-12`, `GT-2`). P1's SPEC `Ready v0.1`. `phase-start` stops: no repository on GitHub, and what to do (`WF-19`). `check_docs.py` passes at each commit.
- The folder is deleted once A7 is recorded.

#### 4.3.9 The run's findings (PQ-6)

A fault that stops the lifecycle, gives a wrong result or breaks a requirement of §4.2's table is fixed on P11's branch, after asking Daniel (the `deviation` gate is on), and tried again in a new session. Every other finding goes into the feedback register as the next `FB-n`, for a later release; Daniel decides each one. A fix to the kit waits until no session is running.

#### 4.3.10 The specification at 0.3.0

Version v0.26, with `doc-review`'s rules, from a worktree on `origin/main`, once the run's fixes are done. This task reads the specification itself. It changes:

- **§2:** "Planned for 0.3.0" becomes "In 0.3.0", with any items the run adds.
- **§4.2:** the parts of release 0.3.0, as they are then.
- **§4.8:** one sentence says that 0.3.0 settles every item listed.
- **The reading guide's sentence on the `In` column,** and the column itself (P11-D7): `0.3.0` for the 41 requirements that 0.3.0 adds and for the 22 that §4.8 lists; `0.1.0` for `RL-3`, now tried; `EX-3` to `EX-7` stay `—`.
- **§6,** if a command or what a skill writes changed.
- **The Releases row** waits for `release`.

#### 4.3.11 The acceptance record

ACCEPTANCE.md, from the kit's template: the environment (Daniel's PC, with its Windows, Claude Code, Python, Git and `gh` versions, and CI's six jobs), no build, the test counts, one row per line of §4.2's table, and a part for each check. It names the kit's commit the run used, and any later commit that changed the kit, with why the result still holds or what was run again.

A9 is Daniel's review of the CHANGELOG entry: its result is the merge. A10 and A11 come after it. Their rows say `Waits for A9`, `A10` or `A11` until `release` records them, which tries `RL-15` on this repository too. Agreeing this SPEC is Daniel's word that they may wait, as `release` asks.

#### 4.3.12 The end

1. `handover` runs the checks, pushes, updates P11's draft pull request and marks it ready. Daniel reviews it (A9) and merges it.
2. **`release` 0.3.0,** on Daniel's PC, with no build: every check on `main`; the notes, from the CHANGELOG entry, shown first with what nobody has reviewed; then, with his go-ahead, the tag `v0.3.0` and the GitHub release; then the check of what was published (A10).
3. **Step 7:** the upgrade check, A11, by Daniel in VS Code, which `release` asks for.
4. **The records,** straight on `main`: CLAUDE.md's status line, the specification's Releases row, the register's Status row, which says what 0.3.0 delivers, ACCEPTANCE.md's A9 to A11, and the handover, which then says that 0.3.0 is out.
5. **`phase-close`,** which checks that the release is published, and closes P11, the plan's last phase: the next release starts with `doc-review`.

### 4.4 Dependencies

- **Software:** none new. Python's standard library, git, `gh` and the `claude` CLI, as now.
- **From P7 to P10:** the skills as they are on `main`; `try-kit`'s `session.py`, `copy.py` and `calls.py`; `kit-bugs`; `kit-checks`.
- **The kit that drives P11's sessions:** P11 is built in the main checkout, on its branch. The folder is switched to `phase-kit-dev`, whose junction serves this checkout, so sessions load this branch's kit.
- **On Daniel's PC:** 0.2.0 is installed for the user, from the `phase-kit` marketplace, and enabled in every folder not switched to `phase-kit-dev`. The upgrade check needs one such folder.
- **Daniel:** A3, the review (A9), the merge, the go-ahead to release, and A11.

### 4.5 Decisions made in this phase

| ID | Decision | Reason |
|---|---|---|
| P11-D1 | P11's pull request opens as a draft at T1, and `handover` marks it ready at the end. | As in P6 to P10: CI runs on each task's push (CONTRACT.md §6). |
| P11-D2 | The fixes come first, then the version, then the run. | The run and P11's own release then use the kit as it is released, and no session reports a version older than its contract. |
| P11-D3 | The change log's check is one function, run for the three documents. Versions compare as numbers. A row whose Version isn't `X.Y` or `vX.Y` is left out, and a log with no version isn't checked. | `CT-12` asks for the order and the header, not for a check of each cell. The 256 rows measured all hold a version (§4.3.1). |
| P11-D4 | Before the run, `shelf-life-off`'s change and assumption for 1.1 are written as 0.3.0 would: the change waits in §10, and the assumption has its line there. | The run can then plan 1.1 from §10, the first try of that rule, with an idea that rewrites a requirement and an assumption reviewed at the planning. Otherwise it would plan what is already written (P9 handover). |
| P11-D5 | In the run, the planning has every gate on, P5 none, P6 the `pr` gate, and the release none. | PQ-4 asks for both. The stops of a release's planning are seen; a phase built with the gates off shows what Claude's merge leaves `To review`; the release stops for the go-ahead whatever the gates. |
| P11-D6 | Each fix is tried on the case that showed its fault, from a local copy at that moment. | What the earlier session did there is known, so the difference shows. |
| P11-D7 | In the specification, a requirement that an earlier release delivered in part gets `0.3.0` in the `In` column, and `RL-3` gets `0.1.0` once tried. | As P6-D7 did for 0.2.0: the column says which release delivers the whole requirement, and a requirement tried at last keeps the release that has it. |
| P11-D8 | The CHANGELOG's list of template wording comes from `git diff v0.2.0 -- plugins/phase-kit/templates/`, checked against the rows of P8 to P10. | P7 changed the SPEC and HANDOVER templates too, and its row lists none: `FB-105` was triaged after P7's SPEC. |
| P11-D9 | The run's new project leaves public or private open, keeps kit feedback on, and has every gate off. | Try 1 takes a private project with its brief, and the gates on. b1 takes the other paths: a brief treated as public, the defaults of a project that waits for its repository, and `phase-start`'s stop. |

## 5. Security and privacy

- No new script, dependency or permission in the kit (plan §3). `check_docs.py` still only reads files.
- **`project-init` names kinds of personal data, never the data:** the question and the report say "two people's names", not the names. The data stays in the brief.
- **The tag and the GitHub release are public,** and wait for Daniel's go-ahead, whatever the gates (`GT-3`). The notes and ACCEPTANCE.md hold results and conditions only: no personal data, no path with a user's name, no account details.
- **`shelf-life-off` is private,** with invented data, and Claude manages it as its own (P8 Q2). Each prompt names it as the only repository a session may change, and Claude checks afterwards that no other changed. The copies for the tries can't push, and their prompts forbid the `gh` commands that would change the real repositories.
- **The briefs** hold invented people only. Try 1's brief is kept in a local repository that has no remote.
- **The user level,** `~/.claude/CLAUDE.md`, isn't written by any session.
- Nothing is deleted on GitHub without Daniel's go-ahead.

## 6. Testing

### 6.1 Automated tests

In `tests/test_check_docs.py`, a new class, `FindsInTheChangeLog`:

| Test | Type | Covers |
|---|---|---|
| A row put between the first two, in a specification whose log has its oldest version first: an error naming the two rows | unit | `CT-12`, `FB-131` |
| A row out of place in a log with its newest version first, in the plan and in a phase SPEC | unit | `CT-12` |
| A version listed twice | unit | `CT-12` |
| A header newer than the log's newest row, and one older | unit | `CT-12` |
| 0.9 then 0.10, `v0.3` written with its `v`, and a log with its oldest version first throughout: no error | unit | `CT-12`, P11-D3 |
| The templates pass `--templates`, and the sample project passes with LF and with CRLF (existing) | unit | `CT-12`, `DO-6` |
| Every test, locally from Git Bash and from PowerShell | unit | `NF-1` |
| CI, all six jobs: Linux and both Windows shells, Python 3.9 and the latest | CI | `NF-1`, `NF-4` |

The new tests are shown able to fail with deliberate bugs in the new check, run with `kit-bugs` (`TE-1`), and the handover records which tests caught each bug. One of the bugs takes the check away.

### 6.2 Manual checks

Each is a check of ACCEPTANCE.md, with the same ID.

- **A1 (Claude, before the pull request)** The scripts: every test passes on Daniel's PC from Git Bash and from PowerShell, at the release's code, and CI's six jobs pass on the pull request. The deliberate bugs are all caught. CLAUDE.md's other checks pass.
- **A2 (Claude, before the pull request)** The tries of the fixes (§4.3.6): each shows what its row says, and so does each fix tried again.
- **A3 (User, before the pull request)** `project-init`'s question, in VS Code, about five minutes. In a folder that Claude prepares with a `BRIEF.md` for an invented private program, with an invented person's name and e-mail, switched to `phase-kit-dev`: ask to start the project, and read the first question. Expected: it names the kinds of personal data in the brief, not the data; it warns that anyone with access to the repository sees the brief, and that its history would show it if the repository is made public; its options cover creating the repository now or later, each with or without the brief. The project can be abandoned there.
- **A4 (Claude, before the pull request)** Shelf Life 1.1's planning (§4.3.7, a1 and a2): each session shows what its row says.
- **A5 (Claude, before the pull request)** Its building: P5 to its close, and P6 to its merge (a3 and a4).
- **A6 (Claude, before the pull request)** Its release and P6's close (a5 and a6): Shelf Life 1.1.0 is published in `shelf-life-off`, the upgrade over 1.0.0 passes, and P6 is closed.
- **A7 (Claude, before the pull request)** The new project, up to `phase-start`'s stop (§4.3.8).
- **A8 (Claude, before the pull request)** The documents: plugin.json, the CHANGELOG and the README say 0.3.0; the CHANGELOG entry names the template wording and what to do once after updating, and CLAUDE.md's Release section asks for both; the specification is at v0.26, with the `In` column of §4.3.10; the register gives 0.3.0 to every item accepted for it, and has every finding of the run. A search of CONTRACT.md, the skills and the templates finds no place that limits the rule on personal data to a public project (`NF-5`), and no stack's tool (`EX-1`).
- **A9 (User, during the review)** Daniel reads the CHANGELOG entry on the branch, and agrees that it says what 0.3.0 changes for a user, the template wording that an existing project may want to copy, and what to do once after updating. Its result is the merge (`RL-15`).
- **A10 (Claude, after the merge)** `gh release view v0.3.0` shows the release published, neither a draft nor a pre-release, its tag on the merge commit, or on a later commit of `main` that passed CI. `release` step 6 makes it.
- **A11 (User, after the merge)** The upgrade check, in VS Code, in a folder not switched to `phase-kit-dev`, such as exam-practice-simulator's: `/plugins`, refresh the `phase-kit` marketplace, update the plugin to 0.3.0, then in a new session type `/phase-kit` and see the nine skills listed. `release` step 7 asks for it.

## 7. Tasks

In order. Each task takes one working session or less. Nothing needs measuring first: §4.3.1's measurement and §2.2's reading of the try repositories were made while writing this SPEC.

| ID | Task |
|---|---|
| T1 | `FB-131`: the change log's check, its tests and the deliberate bugs (§4.3.1). The pull request opens as a draft (P11-D1). |
| T2 | `FB-130`, `FB-134`: CONTRACT.md §11, then `doc-review` steps 2 and 5 (§4.3.2). |
| T3 | `FB-128`, `FB-129`: `project-init` steps 2, 5 and 9 (§4.3.3). |
| T4 | `FB-132`, `FB-133`: `release`'s "Before", steps 7 and 8 (§4.3.4). |
| T5 | The four tries of the fixes, side by side (§4.3.6); the fixes they call for, each tried again. Then A3's folder, and ask Daniel for A3. |
| T6 | The version, the CHANGELOG's draft, the README and CLAUDE.md's Release section (§4.3.5). |
| T7 | The run's set-up in `shelf-life-off` (P11-D4), then a1 and a2, with b1 beside them (§4.3.7, §4.3.8). |
| T8 | a3 and a4: P5 to its close, P6 to its merge. |
| T9 | a5 and a6: release 1.1.0, and P6's close. |
| T10 | The run's findings: the fixes PQ-6 allows, each tried again, and the rest in the feedback register (§4.3.9). Then specification v0.26 (§4.3.10). |
| T11 | ACCEPTANCE.md (§4.3.11); the CHANGELOG entry's final text and date; `try-kit` says what the try repositories hold after the run. |
| T12 | The handover: P11's draft updated and marked ready, with one CI run on its last commit. |

## 8. Done criteria

The checks that must all pass before the phase is merged.

- [ ] All tasks done
- [ ] The checks in CLAUDE.md pass locally, in both Windows shells, and CI's six jobs pass on the pull request
- [ ] The new tests are shown able to fail with deliberate bugs, and the handover records which tests caught each bug
- [ ] A1 to A8 pass, Daniel's A3 included
- [ ] ACCEPTANCE.md gives every requirement of §4.2's table a result, with A9 to A11 waiting for the release
- [ ] Every finding of the tries and the run is fixed and tried again, or in the feedback register with Daniel's decision
- [ ] The specification is at 0.3.0 (§4.3.10)
- [ ] The run's folders are deleted, once everything in them is pushed, and the tries' folders too
- [ ] CLAUDE.md is within its budget
- [ ] HANDOVER.md is up to date, with every decision and the "For later phases" items

**After the merge** (`phase-close` checks them before it marks the phase `Done`):

- [ ] `release` published `v0.3.0`, and checked what was published (A10)
- [ ] The upgrade check in CLAUDE.md's Release section passes (A11)
- [ ] CLAUDE.md, the specification, the register, ACCEPTANCE.md and the handover record the release, A9 included
- [ ] Plan §5.4 has no `Open` item

## 9. Open questions

| # | Question | Draft assumption |
|---|---|---|

### 9.1 Answered questions

| # | Question | Decision |
|---|---|---|
| Q1 | A brief can hold a secret, such as a key or a password, not only personal data. What does `project-init`'s question say about it? | It names it with the personal data it found, as "a key", never quoting it, and the choice stays the user's, as `NF-5`'s one exception says. A brief with a secret is rare, and the warning covers it. |
| Q2 | In a2, `plan-draft` proposed one phase for Shelf Life 1.1, P5, which builds the refusal and releases 1.1.0, and asked in PQ-3 whether to make two. §4.3.7 expected two phases, and a3 to a6 rest on them. What does a3 answer? | Two phases, PQ-3's alternative, as Daniel chose: P5 builds the refusal, and P6, "Release 1.1.0", releases it. The run then follows §4.3.7, and a3 also tries `doc-review` with an answer that isn't the draft assumption. `plan-draft` asking about a phase's size is what it should do, so this is no finding. |

## 10. Change log

Newest first.

| Version | Date | Changes |
|---|---|---|
| 0.3 | 2026-12-22 | From the run's a2, as Daniel chose (Q2): a3 answers PQ-3 with two phases for Shelf Life 1.1, P5 and P6 (§4.3.7). |
| 0.2 | 2026-12-22 | §4.3.1 names the projects measured rightly: pills-reminder and workout-timer were built before the kit. The measurement and the design don't change. |
| 0.1 | 2026-12-22 | First draft |
