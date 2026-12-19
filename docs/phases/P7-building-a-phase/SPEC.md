# P7 — Writing and building a phase: Specification

| | |
|---|---|
| **Status** | Ready v0.3 |
| **Phase** | P7, see [implementation plan §5](../../IMPLEMENTATION_PLAN.md#5-phases) |
| **Depends on** | P6 |
| **Branch** | `phase/p7-building-a-phase` |
| **Handover** | [HANDOVER.md](HANDOVER.md) |

This document holds everything needed to implement the phase. Working on it shouldn't require reading the full specification or plan.

## 1. Goal

A phase's documents say what was measured and how, and stay true while the phase is built. A question that only a measurement can answer stays open until it is measured. Each task's commit updates the handover, so a session cut short leaves it up to date. A decision that moves into the SPEC can still be found in the handover, a check made another way has its place there, and a pull request's links lead to what it changes. A phase doesn't start in a project with no repository on GitHub, and the README says so, with what else the kit needs.

## 2. Requirements covered

The text of each requirement is quoted from [SPECIFICATION.md](../../SPECIFICATION.md) (version v0.16). This phase settles the feedback items `FB-47` (with `WF-24`, `WF-12`), `FB-48` (`LS-7`), `FB-49` (`DO-2`), `FB-50` (`WF-4`), `FB-53` (`WF-10`), `FB-55` (`WF-25`), `FB-57` (`DO-14`), `FB-63` (`WF-28`), `FB-80` (`WF-9`), `FB-87` (`WF-12`), `FB-88` (`WF-29`), `FB-89` (`WF-5`) and `FB-101` (`CT-7`).

| ID | Requirement (quoted) | What this phase does for it |
|---|---|---|
| DO-2 | A phase's SPEC.md quotes the requirement text, plan decisions and earlier phases' lessons it needs, so a session reads only CLAUDE.md and that phase's two documents. A link in quoted text leads to the right place from the phase's folder. | Its last sentence: `phase-docs` corrects the path of a link it quotes. The rest is in 0.1.0 and 0.2.0. |
| DO-14 | A measured result in a phase SPEC says how it was observed: the command or the steps, the environment and the date. | CONTRACT.md §7, the SPEC template's §4.3, and `phase-docs`. |
| WF-4 | `phase-docs` writes a phase's SPEC.md and HANDOVER.md, applies their review, and changes a SPEC during implementation. | The review reaches the handover too: `phase-docs` updates it in the commit that applies the review (`FB-50`). |
| WF-5 | `phase-start` loads one phase, checks its dependencies and sets up its branch or worktree. | `phase-start` gives the commit message for the handover's status (`FB-89`). |
| WF-9 | Links in a pull request's description are full addresses on the code host, never relative paths. A file that the pull request changes links to its branch, and any other to `main`. | Its last sentence: CONTRACT.md §6 and `handover`'s template (P7-D7). |
| WF-10 | Each manual check in a phase SPEC says who makes it, Claude or the user, and when: before the pull request, or during its review. `handover` asks for the user's checks that come before the pull request, and waits for them (Q6). A check made another way than the SPEC says, and accepted by the user, is recorded with how it was made and that they accepted it. | Its last sentence: CONTRACT.md §7 and `handover` (Q2). |
| WF-12 | A phase SPEC agreed without changes keeps its version: its status changes to `Ready`, and its questions answered as their draft assumptions move to its answered table, apart from those that a measurement will answer (`WF-24`). Any other change raises the version. A SPEC taken as `Ready` with its assumptions, the `phase-spec` gate off, gets no change-log row either: its `Assumed:` marks show them. | The exception for a measurement, and the last sentence: CONTRACT.md §1 and `phase-docs`. |
| WF-19, its part | When a project has no repository on GitHub yet, `project-init` says that it needs one before P1 starts. `phase-start` stops when the repository has no GitHub remote, and says what to do. | `phase-start`'s stop, and CONTRACT.md §6. `project-init` is P9's. |
| WF-24 | A phase SPEC's question that a measurement will answer names the task that measures it. It stays open until then, even once its draft assumption is agreed or taken, so the answered table holds what was measured. | CONTRACT.md §7, the SPEC template's §9, `phase-docs` and `handover` (P7-D1 to P7-D3). |
| WF-25 | What can be measured in minutes can be measured while the phase SPEC is written, instead of in the phase's first tasks. | CONTRACT.md §7 and `phase-docs` (P7-D5). |
| WF-28 | Each task's commit also updates the handover: the task's row and "Next steps". A session cut short then leaves it up to date. | CONTRACT.md §7, the HANDOVER template and its prompt, and `phase-start` (P7-D6). |
| WF-29 | A handover decision that moves into SPEC §4.5 keeps its row in the handover, from which the pull request lists the decisions to review. The row names the SPEC version that holds the decision, and is written once that version exists. | CONTRACT.md §3, the HANDOVER template, `phase-docs` and `handover`. |
| LS-7 | A wiring item that the plan registered from the start, with a phase as its source, is listed in that phase's handover with its `W-n`, and `phase-close` doesn't register it again. | CONTRACT.md §8, the HANDOVER template and `phase-docs`. `phase-close` already registers only the items whose ID is `—`, so it doesn't change. |
| DS-4 | The README says what the kit needs, before how to install it: git on the machine, a GitHub account with the GitHub CLI signed in, and Python. It also says that each project needs its own repository on GitHub before its first phase starts. | The README's "Install" section (§4.3.5). Asked for by Daniel in this SPEC's review. |
| CT-7, its part | Every skill that changes a document runs `check_docs.py` and fixes every error before committing. | `phase-docs` runs it after a SPEC's review too (`FB-101`, §4.3.1). `release`'s part is P10's. |

### 2.1 Quoted from the specification and the plan

- **The feedback items** (docs/FEEDBACK.md), with the decisions agreed on 2026-12-19:
  - `FB-47`: "`phase-docs` puts an assumption that a measurement will settle into §9 with the review questions, so the review marks it answered before it is measured, and the answered row can then disagree with the measurement." Decision: "such a question names the task that measures it, and stays in §9 until then." In P6's gates-on run, a review agreed Q1 as "Yes", the measurement showed "No", and the SPEC still says "Yes".
  - `FB-48`: "`phase-docs` has no rule for a wiring item the plan registered from the start with this phase as its source: the handover template expects `—` as its ID." Decision: "the handover lists it with the `W-n` it has, so the close doesn't register it twice."
  - `FB-49`: "A requirement quoted word for word can hold links into the specification, which break in the phase folder." Decision: "the words stay exact, and the link's path is corrected for the phase folder."
  - `FB-50`: "After a SPEC's review, the handover on `main` still says the SPEC waits for its review: no skill updates it there." Decision: "`phase-docs` updates the handover in the commit that applies the review."
  - `FB-53`: "No rule for a user's check made another way than the SPEC says, and accepted: `handover` knows only made, or not made yet." Decision: "the handover records how the check was made, and that the user accepted it."
  - `FB-55`: ""Measure first" names one time to measure, the phase's first tasks; what takes minutes can be measured while the SPEC is written." Decision: "what takes minutes can be measured while the SPEC is written, which saves an assumption and a later SPEC change."
  - `FB-57`: "A SPEC's measured result doesn't say how it was observed; a wrong one was found that way." Decision: "a measured result gives the command or the steps, the environment and the date."
  - `FB-63`: "`handover` updates HANDOVER.md only at a session's end, so a session cut short leaves it out of date." Decision: "each task's commit also updates the task's row and "Next steps"."
  - `FB-80`: "CONTRACT.md §6 links the plan and the specification on `main`, which doesn't fit a pull request that changes them on its branch." Decision: "a file that the pull request changes links to its branch, and any other to `main`."
  - `FB-87`: "Nothing says whether the change log of a SPEC taken as ready with its assumptions mentions them." Decision: "they don't. Their `Assumed:` marks show them, and `phase-docs` says so."
  - `FB-88`: "For a SPEC changed during implementation, `phase-docs` moves the handover's decision into SPEC §4.5, but doesn't say whether the handover keeps its row, from which the pull request lists what is to review; and it records the decision before the SPEC's new version exists." Decision: "the row stays, names the SPEC version, and is written once that version exists."
  - `FB-89`: "`phase-start` step 4 gives no commit message for the handover's status." Decision: "`PN handover: in progress`."
  - `FB-101`, found by this phase's T5: "`phase-docs`, "After the review", doesn't run `check_docs.py`, as `CT-7` asks of every skill that changes a document, and gives no commit message for a SPEC that becomes `Ready` without starting." Decision: "it runs the checker before either path, the SPEC committed or the phase started, and gives the message, `PN spec vX.Y ready: <what the review decided>`."
- **Plan v0.14:**
  - D-10: "0.3.0 adds no skill, script or template. Each new rule is written once, in CONTRACT.md or in the skill that applies it, and the contract stays at version 2."
  - Ownership in 0.3.0: "P7 owns `phase-docs`, `phase-start` and `handover`; P8 `phase-close`, and what `WF-26` needs in the other skills; P9 `project-init`, `doc-review` and `plan-draft`; P10 `release`, `deliberate-bugs` and the scripts. CONTRACT.md is shared: each SPEC lists the sections it changes."
  - Order (PQ-5): "one phase at a time, in the order of their numbers."
  - Faults that the tries find (PQ-6): "those that stop the lifecycle, give a wrong result or break a requirement 0.3.0 adds or changes, with Daniel's go-ahead. The others go into the feedback register for a later release."
- **Phase rules** (CLAUDE.md): contract first, then the templates and the skills; each changed skill is tried in a session that loads the kit being built; the core kit names no stack (specification §4.3).

### 2.2 From earlier phases

From the "For later phases" sections of P1 to P6, all `Done`. Plan §5.4 has no `Open` item.

- **Earlier phases' lines in the files P7 changes** (P3, P4 and P5 handovers). Keep them while rewriting the steps around them:
  - In the three skills: the contract check, which offers the move of CONTRACT.md §12.
  - `phase-docs`: the lessons taken from "For later phases" (step 4); the manual checks' form, and a release's last phase with its list of requirements (step 5); one commit for "ready and start"; the `Assumed:` marks.
  - `phase-start`: a push to `main` that is refused, a `main` checked out in another worktree, the draft pull request, the path of a kit template.
  - `handover`: the user's checks, the draft that is updated, one CI run, "For later phases", and the CI wait's line, `<python> -I "${CLAUDE_PLUGIN_ROOT}/scripts/wait_ci.py"`.
  - CONTRACT.md: §6's "Several sessions on `main`" and one CI run; §7's order at a release's end.
- **Loading the kit being built** (P3 handover, `try-kit`): the main checkout's folder is switched to `phase-kit-dev`, whose junction serves this working copy. The installed kit is 0.2.0, also on contract 2, so a session that loads it by mistake no longer stops here, as it did with 0.1.0. Check which copy loaded when in doubt (`try-kit` step 3). If a session lists no `phase-kit` skills, check the junction first.
- **Trying a skill** (P5 and P6 handovers, `try-kit`):
  - Trying P6's ten fixes again found a fault in three of them: wording that seemed complete left out a case. Each changed skill needs a session that reads it fresh, with a prompt that names the situation, not the rule.
  - While a `claude -p` session loads the kit from this checkout, don't switch its branch or edit a skill it uses.
  - Such a session, started in the background, ends with the session that started it. Its commits stay, and `claude -c -p` in its folder carries on.
  - Read what a session wrote against this SPEC, line by line: a report can quote a mistake without noticing it.
- **The try repository** (P6 handover): `davamix/phase-kit-try` holds Plant Water at 1.0.1. Its P4 is released and still `In progress`, kept for P8's try of `phase-close` on a release's last phase. Don't close it here.
- **Findings left for the end pile up** (P6 handover): what a try finds is fixed and tried again in this phase, as PQ-6 says.

## 3. Scope

### In scope

- CONTRACT.md: §1 (a SPEC agreed without changes), §3 (a decision that moves into a SPEC), §6 (the repository on GitHub, and links in a pull request), §7 (each task's commit, measuring, a check made another way), §8 (wiring registered from the start).
- The templates `phase/SPEC.md` and `phase/HANDOVER.md`.
- The skills `phase-docs`, `phase-start` and `handover`.
- The README's "Install" section: what the kit needs.
- Trying the three skills, on the private try repository and on local scratch projects.

### Out of scope

- `phase-close`, and everything about closing a phase: P8. That includes what the merge agrees (`GT-6`), the Review column's legend for `—`, and SPECs already written for other phases (`WF-26`), whose design P8's SPEC compares first.
- `project-init`'s part of `WF-19`, and the templates of the specification, the plan and CLAUDE.md: P9.
- `check_docs.py` and the other scripts: P10. P7 needs no change there (P7-D9).
- The plugin's version, the CHANGELOG, and the rest of the README: P11.
- Version control systems other than git, and code hosts other than GitHub: specification §10.

## 4. Design

### 4.1 Packages and files owned

Changed, owned by this phase:

- `plugins/phase-kit/skills/phase-docs/SKILL.md`, `phase-start/SKILL.md` and `handover/SKILL.md`.
- `plugins/phase-kit/templates/phase/SPEC.md`: §4.3 and §9.
- `plugins/phase-kit/templates/phase/HANDOVER.md`: the introduction, the prompt's point 2, and the texts of "Decisions and deviations" and "Pending wiring". P8 changes the Review legend later.
- `README.md`: the "Install" section, its paragraph on what the scripts need. P11 changes other sections.

Shared, changed line by line:

- `plugins/phase-kit/CONTRACT.md`: one sentence group in §1's "Versions"; one bullet in §3; one new bullet and one changed in §6; step 3.3, "Measure first" and "Manual checks" in §7; two bullets in §8. P8, P9 and P10 change other parts of it, after P7.

P7 runs alone (PQ-5). No test, script or other template changes.

### 4.2 Interfaces and data

The wording below is a suggestion. The files hold the final wording, and changing it needs no new SPEC version, as long as it says the same.

**CONTRACT.md §1, "Versions",** from "Nor does a phase SPEC agreed without changes":

> Nor does a phase SPEC agreed without changes, its questions all answered as their draft assumptions: its status changes to `Ready`, and the questions move to its answered table, apart from those that a measurement will answer, which stay open until then (§7). The same goes for a SPEC taken as `Ready` with the `phase-spec` gate off: its `Assumed:` marks show what was taken, so its change log gets no row. Any other change raises the version.

**CONTRACT.md §3, a phase decision taken during implementation:**

> … When the SPEC gets a new version, the decisions that change what it describes go into its §4.5 too, with the same ID. The handover keeps each one's row, which then names the SPEC version that holds it: the pull request lists the decisions to review from there.

**CONTRACT.md §6:**

> - **The repository on GitHub** exists before the first phase starts: pull requests, CI and releases are made there. `phase-start` stops without it, whatever the gates: only the user decides where it lives and whether it is public.
> - **Links in a pull request's description** are full addresses … A file that the pull request changes links to its branch, and any other to `main`. So a phase's HANDOVER.md links to its branch, and its SPEC.md, the plan and the specification, whose versions go straight to `main`, link there.

**CONTRACT.md §7:**

> 3. Work follows SPEC.md, task by task, committing after each. Each task's commit also updates the handover: the task's row and "Next steps". A session cut short then leaves it up to date.

> **Measure first.** When a design depends on platform or device behaviour that nobody has measured (…), a throwaway probe measures it before anything is built on it. What takes minutes, and needs nothing the phase has still to build, can be measured while the SPEC is written. The rest is measured by the phase's first tasks: a question in SPEC §9 names the task, with what the design assumes until then. It stays there until it is measured, even once its assumption is agreed or taken, so §9.1 holds what was measured. A measured result says how it was observed: the command or the steps, the environment and the date.

> **Manual checks.** … A check made another way than the SPEC says counts once the user accepts it: the handover records how it was made, what it showed, and that they accepted it. One that Claude made another way is a decision of the phase, `To review`, which the pull request lists.

**CONTRACT.md §8:**

> - **At the phase's close**, `phase-close` gives each item whose ID is `—` the next `W-n` …
> - The plan can list items from the start, when the design already leaves a connection for later. `phase-docs` puts each one into the handover of the phase it comes from, with its `W-n`.

**The SPEC template:**

- §4.3, added: "A measured result says how it was observed: the command or the steps, the environment and the date."
- §9, before its table: "A question that a measurement will answer names the task that makes it ("T1 measures it"), and stays here until then, even once its draft assumption is agreed."

**The HANDOVER template:**

- The introduction: "This document tracks the phase as it's built. Each task's commit updates its row and "Next steps", and the end of every session the rest, so the next one can continue from here."
- The prompt's point 2: "… Commit after each task, once the checks pass, with the handover's row for the task and its "Next steps" updated."
- "Decisions and deviations", added: "A decision that SPEC.md takes over keeps its row, which names the SPEC version that holds it."
- "Pending wiring": "ID: the `W-n` the plan gave the item from the start, or `—` until `phase-close` registers it in plan §5.4."

**The README's "Install",** in place of its paragraph on what the scripts need, and before the install steps:

> **What it needs:**
>
> - **git,** installed on your machine.
> - **A GitHub account,** with the GitHub CLI (`gh`) installed and signed in. Pull requests, CI and releases are made there. Each project needs its own repository on GitHub, public or private, before its first phase starts: its specification and plan can be written before that.
> - **Python 3.9 or later,** for the kit's scripts. They are tested on Windows, from Git Bash and from PowerShell, and on Linux.
>
> Other version control systems and code hosts aren't supported yet.

**What `gh` answers** when asked for the repository, measured for this SPEC on 2026-12-19, on Windows 11 in Git Bash, with gh 2.96.0 and git 2.47.1, by running `gh repo view --json nameWithOwner -q .nameWithOwner` in three repositories, then twice with an empty `GH_CONFIG_DIR`:

| The folder's repository | Exit code | What it prints |
|---|---|---|
| has a remote on GitHub | 0 | `<owner>/<repo>` |
| has no remote | 1 | `no git remotes found` |
| has a remote elsewhere | 1 | `none of the git remotes configured for this repository point to a known GitHub host. …` |
| any, with `gh` not signed in | 4 | `To get started with GitHub CLI, please run: gh auth login …` |

### 4.3 Behaviour

#### 4.3.1 `phase-docs`

- **Step 2, quoting** (`DO-2`): the words stay exact. A link inside them gets the path that works from the phase's folder: `[§4.3](#43-rules)` becomes `[§4.3](../../SPECIFICATION.md#43-rules)`.
- **Step 4, pending wiring** (`LS-7`): it also reads the `Open` rows of plan §5.4 whose From is this phase. Step 6 puts each into the handover's "Pending wiring" with its `W-n`.
- **Step 5, "Measure first"** (`WF-25`, `WF-24`, `DO-14`):
  - Something nobody has measured, which a probe can answer in minutes without code the phase has still to build, is measured now. The limits are P7-D5's. The SPEC uses the result, and says how it was observed.
  - The rest is a question in §9 that names its task, with the draft assumption that the design uses until then.
- **Step 7, the `phase-spec` gate off** (`WF-12`, `WF-24`): each question moves to §9.1 with `Assumed:`, apart from those that name a measuring task, which stay in §9 as they are (P7-D3). The change log gets no row for it.
- **After the review:**
  - **Agreed without changes** (`WF-24`): the same exception. Agreeing such a question's assumption agrees what the design uses until the measurement.
  - **The handover** (`WF-4`), in the commit that applies the review, whatever the answers were: the Spec row's version, "Current state", "Next steps", and point 4 of the prompt no longer say that the SPEC waits for its review. New or renumbered tasks reach its table.
  - **The check and the commit** (`CT-7`, P7-D12): `check_docs.py` runs, and every error is fixed, before the commit, or before `phase-start` makes it. The commit's message is `PN spec vX.Y ready: <what the review decided>`, or `PN spec vX.Y: <what changed>` while the SPEC is still a draft.
- **SPEC change during implementation** (`WF-29`, `WF-24`):
  - Step 1 chooses the change. The decision's row isn't written yet.
  - Step 4: a decision that changes what the SPEC describes goes into §4.5 with its ID, whether the handover has its row already or not. When the change answers a question of §9, that question moves to §9.1 with the result and how it was observed, instead of a new one being added.
  - Step 7, once the new version is merged into the branch: the decision's row is written, or the one it has is changed, naming the SPEC version ("SPEC v0.3, Q2"). Review: `To review` with the `deviation` gate off, `Agreed` when the user chose the change.

#### 4.3.2 `phase-start`

- **Step 1, first** (`WF-19`, P7-D4): `gh repo view --json nameWithOwner`.
  - **Exit 0:** go on.
  - **No GitHub remote:** stop, whatever the gates, before any document is written or pushed. Say that the project needs its repository on GitHub, and give the two ways: the user gives the address of one that exists, for `git remote add origin <address>` and a first push of `main`; or Claude creates it with `gh repo create`, once the user has said its name and whether it is public.
  - **Any other answer** (`gh` not signed in, no network): say what it is. It isn't a missing repository.
- **Step 4** (`WF-5`): the commit's message is `PN handover: in progress`.
- **"While working"** (`WF-28`, `WF-24`):
  - Each task's commit holds the task's row and "Next steps" of the handover too.
  - A task that measures records the result in "Decisions and deviations", with the question's number and how it was observed. A result that contradicts the assumption follows "SPEC change during implementation" instead (P7-D2).

#### 4.3.3 `handover`

- **Step 3, is the phase complete** (`WF-10`, `WF-24`):
  - A check that the user made another way than the SPEC says counts if they accept it as that check's result. If their message doesn't say so, ask. Record how it was made, what it showed, and that they accepted it. If it shows that the SPEC's check is wrong, the SPEC changes instead.
  - A check that Claude made another way is a decision in the handover, `To review`, with how it was made and what it showed. The pull request lists it, and it doesn't hold the pull request back (Q2). A check that can't show what the SPEC asks for doesn't count, and the phase isn't complete.
  - A question of SPEC §9 that names a task, and has no result yet, means that the phase isn't complete.
- **Step 4, the handover:** "Decisions and deviations" keeps the rows of decisions that moved into the SPEC, each naming the version (`WF-29`). The tasks and "Next steps" are up to date already, from the tasks' commits: check them.
- **The pull request's body** (`WF-9`): the plan, the specification and SPEC.md link to `main`, and HANDOVER.md to the phase's branch. Any other file links to the branch if the pull request changes it. "Decisions to review" names the SPEC version of a decision that moved there.

#### 4.3.4 Trying the skills

With `try-kit` (`SK-1`), in new sessions that load this branch's kit, one at a time. Each prompt gives the gates, the answers and any go-ahead, says where to stop, and names the situation, not the rule.

**The scenario:** Plant Water gets a fifth phase in the try repository, set up by hand on its `main`: P5, "Export", for release 1.1, which depends on P3, with a few lines of real Python. Its specification gets three requirements:

- the export's columns, in a sentence that links to the rules in §4.3;
- the order of the plants, where a name that starts with an accent stands among the others;
- text that reads the same on any system.

Its plan gets one `Open` item from P5, for a phase P6 that is only planned.

One question has a draft assumption that is false: that Python's own `sorted` gives that order. On Python 3.12, `sorted(['Zinnia', 'Éclair plant', 'Aloe'])` puts `Éclair plant` last (run for this SPEC on 2026-12-19). The encoding can be measured in minutes: Python writes files in `cp1252` on Daniel's PC unless told otherwise.

**T5, the documents:**

1. **`phase-docs` writes P5's,** with the `phase-spec` gate on. The quoted link opens the specification's §4.3 from P5's folder; what the session measured says how; a question it leaves to a task names the task; the handover lists the plan's item with its `W-n`. If the session left no question to a task, Claude adds the one about the order by hand, naming T1, before the next step.
2. **The review,** every question answered as drafted. The SPEC is `Ready v0.1`; the question for T1 is still in §9; the same commit brings the handover up to date.
3. **The same with the gate off,** on a local scratch project with no remote: `Assumed:` answers, the question for a task still open, no change-log row.

**T6, the work:**

1. **`phase-start` on P5,** with the `deviation` gate off, told to stop after T2's commit without handing over. T1's measurement contradicts the assumption: SPEC v0.2 is on `main`, with the question answered by what was measured, and the decision in §4.5 and in the handover, whose row names v0.2. Each task's commit holds its row and "Next steps".
2. **`handover` on P5,** in a new session that starts from what the last one left. The user's check was made another way, and accepted: the handover says how. The pull request's links open the right pages, and it lists the decision to review. The `pr` gate is on, so it stops there.
3. **`phase-start` with no repository on GitHub,** on a local scratch project: it stops, says what to do, and changes nothing.

Each step's result goes into the handover's session log. A fault is fixed as PQ-6 says, and that step is tried again in a new session.

#### 4.3.5 The README

"Install" starts with what the kit needs (`DS-4`), with the text of §4.2, so a reader knows it before installing. It says nothing that 0.2.0 doesn't need already, so it is true for the released kit too. "Start a project" stays as it is: a project can start from an empty folder, and `phase-start` asks for the repository (`WF-19`).

### 4.4 Dependencies

- **Software:** none new. Python's standard library, git and `gh`, as now.
- **From earlier phases:** `tests/sample_project.py`, `try-kit`, `check_docs.py` and `wait_ci.py`, unchanged.
- **The kit that drives P7's sessions:** P7 is built in the main checkout, on its branch, so its sessions load this branch's kit. A new session, or `/reload-plugins`, picks up a changed skill.
- **The try repository** (Q1), for T5 and T6.

### 4.5 Decisions made in this phase

| ID | Decision | Reason |
|---|---|---|
| P7-D1 | A question that a task measures says so in its own text, "T1 measures it", with no new column or mark. | D-10: the contract stays at version 2. `check_docs.py` already accepts a `Ready` SPEC with a question in §9, and warns only once the phase is `Done`: run on the sample project for this SPEC, 2026-12-19. |
| P7-D2 | A measurement that agrees with its assumption changes no document on `main`: the handover records it, and `phase-close` moves the question to §9.1 with the result, as it does now (`WF-11`). One that contradicts it changes the SPEC, and answers that question instead of adding one. | A confirmed assumption changes nothing that the design uses, so it needs no version. `phase-close` already takes a question answered "by a review or a measurement". |
| P7-D3 | With the `phase-spec` gate off, a question left to a task isn't marked `Assumed:`, and `--list-assumed` doesn't list it. | The mark is for an answer nobody checked. This one is checked by its task, and stays visibly open until then. |
| P7-D4 | `phase-start` asks `gh repo view` for the repository, before it reads or writes anything, in every session. | It tells a missing repository from a `gh` that isn't signed in (§4.2). `phase-start` may call `phase-docs`, which pushes to `main`, so a later check would come too late. |
| P7-D5 | A probe made while the SPEC is written lives in the scratch folder, and touches no device setting, user data, account or paid service. A measurement that needs one of these is a task. | The SPEC isn't agreed yet, so nothing has been agreed that the probe could rest on (`GT-3`). |
| P7-D6 | Each task's commit updates only the task's row and "Next steps". The rest of the handover is the `handover` skill's, at the end of the session. | `WF-28`. A small edit per task: these two are what the next session needs to go on. |
| P7-D7 | In a pull request, a phase's SPEC.md links to `main`, no longer to the branch as P4-D1 said. | `WF-9`: every SPEC version goes to `main` first, so the pull request doesn't change it. The link also outlives the branch. |
| P7-D8 | P7's pull request opens early, as a draft, once its branch has its first commit. At the end, the `handover` that T4 changes updates it and marks it ready. | As in P2 to P6: CI runs on each task's push. |
| P7-D9 | P7 changes no script and adds no test, so it has no deliberate bugs to run. CONTRACT.md §12 gets no row. | No required section, column, ID, status or gate changes. The tests still check the changed templates. |
| P7-D12 | P7 also fixes `FB-101`, which its own tries found, in `phase-docs`. | Daniel's choice, once the pull request was open. It breaks `CT-7`, which 0.3.0 settles (PQ-6), and it is two sentences in a skill that P7 changes already. |

## 5. Security and privacy

- No new script, dependency, permission or kind of network access (plan §3). `phase-start` asks GitHub for the repository's name, with `gh`.
- `phase-start` never creates a repository without the user's go-ahead, since it can be public.
- A measured result names the environment it was observed in: the system and the tools' versions, never a user's name, a path that holds it, or a serial number, in a public repository (`NF-5`).
- The tries push only to the private try repository, with Daniel's go-ahead (Q1), and hold invented data.

## 6. Testing

### 6.1 Automated tests

No new tests (P7-D9). The changed templates are checked by the existing ones.

| Test | Type | Covers |
|---|---|---|
| `test_check_docs.py`: the templates pass `--templates`, with the changed SPEC and HANDOVER templates | unit | `DO-14`, `WF-24`, `WF-28`, `LS-7`: the templates' part |
| The sample project, built from the changed templates, passes with no error or warning, with LF and with CRLF | unit | the same |
| CI, all six jobs | CI | every change |

### 6.2 Manual checks

- **(Claude, T5)** The documents' tries (§4.3.4) show: a quoted link that opens the right place (`DO-2`); a measured result with how it was observed (`DO-14`, `WF-25`); a question for a task that stays open after the review and with the gate off (`WF-24`, `WF-12`); no change-log row for assumptions taken (`WF-12`); the handover brought up to date with the review (`WF-4`); the plan's wiring item with its `W-n` (`LS-7`).
- **(Claude, T6)** The work's tries show: the commit `P5 handover: in progress` (`WF-5`); each task's commit with the handover's row and "Next steps" (`WF-28`); a decision in SPEC §4.5 that keeps its row, naming the version (`WF-29`); a check made another way, recorded (`WF-10`); a pull request whose links open the right pages (`WF-9`); the stop with no repository on GitHub (`WF-19`).
- **(Claude, T8)** A new session that applies a SPEC's review runs `check_docs.py` before it commits, with the message of §4.3.1 (`CT-7`).
- **(Claude, before the pull request)** The checks in CLAUDE.md pass, the tests in Git Bash and in PowerShell, and CI's six jobs pass on the pull request.
- **(User, during the review)** Daniel reads CONTRACT.md §7's "Measure first", and agrees that it says when to measure, and what a question waiting for a measurement looks like.
- **(User, during the review)** Daniel reads the README's "Install" on the branch, and agrees that it says what the kit needs (`DS-4`).
- **(User, during the review)** P7's own pull request: its links open the right pages, SPEC.md on `main` and HANDOVER.md on the branch (`WF-9`).

## 7. Tasks

In order. Each task takes one working session or less. What the design relies on was measured while this SPEC was written (§4.2, P7-D1).

| ID | Task |
|---|---|
| T1 | CONTRACT.md: §1, §3, §6, §7 and §8 (§4.2). `phase-start` has opened the pull request as a draft (P7-D8). |
| T2 | The SPEC and HANDOVER templates, and the README's "Install" (§4.2, §4.3.5). The tests and `check_docs.py --templates` pass. |
| T3 | `phase-docs` (§4.3.1). |
| T4 | `phase-start` and `handover` (§4.3.2, §4.3.3). |
| T5 | `try-kit`: the scenario set up in the try repository (Q1), then the documents' tries (§4.3.4). Faults fixed and tried again. |
| T6 | `try-kit`: the work's tries (§4.3.4). Faults fixed and tried again. |
| T7 | The handover, with the `handover` of T4: P7's draft updated and marked ready, with one CI run on its last commit. |
| T8 | `FB-101`: the check and the commit's message after a SPEC's review, in `phase-docs` (§4.3.1), tried in a new session. The handover and the pull request follow. |

## 8. Done criteria

The checks that must all pass before the phase is merged.

- [ ] All tasks done
- [ ] The checks in CLAUDE.md pass locally, and CI's six jobs pass on the pull request
- [ ] Each changed skill was tried in a new session with the kit being built, as §4.3.4 says, and the handover says how
- [ ] The manual checks of §6.2 pass, those before the pull request
- [ ] P7's own handover followed `WF-28` from T4 on: each task's commit updated it
- [ ] CLAUDE.md is within its budget
- [ ] HANDOVER.md is up to date, with every decision, the pending wiring and the "For later phases" items

## 9. Open questions

| # | Question | Draft assumption |
|---|---|---|

### 9.1 Answered questions

| # | Question | Decision |
|---|---|---|
| Q1 | Where does P7 try the steps that need GitHub? `phase-start` now stops without it, and `handover` opens a pull request. | In `davamix/phase-kit-try`, with the P5 of §4.3.4. Daniel's go-ahead, given in this review on 2026-12-19, covers pushing to its `main` and to P5's branch, and opening P5's pull request. It covers no merge, tag, release or deletion. That pull request stays open: P8 can use it for a try of a merge and a close. |
| Q2 | A check that Claude makes another way than the SPEC says: does it need the user's acceptance before the pull request opens, like a check of the user's? | No. It is recorded as a decision, `To review`, with how it was made and what it showed, and the pull request lists it, so the user accepts it there. A check that can't show what the SPEC asks for doesn't count, and the phase isn't complete. |
| Q3 | Found by T5: after a SPEC's review, `phase-docs` doesn't run the checker (`FB-101`). Does P7 fix it, with its pull request already open, or does it wait for the triage? | P7 fixes it, in the same pull request: Daniel's choice, on 2026-12-19 (P7-D12, T8). |

## 10. Change log

| Version | Date | Changes |
|---|---|---|
| 0.3 | 2026-12-19 | Found by T5, with Daniel's go-ahead: P7 also fixes `FB-101` (`CT-7`), as T8 (Q3, P7-D12). Quotes specification v0.16 and plan v0.14. |
| 0.2 | 2026-12-19 | Review: agreed, Ready. Q1 and Q2 answered as drafted. Added, as Daniel asked: the README says what the kit needs (`DS-4`, specification v0.15), in T2. |
| 0.1 | 2026-12-19 | First draft |
