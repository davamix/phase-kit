# P3 — Contract 2: Specification

| | |
|---|---|
| **Status** | Ready v0.3 |
| **Phase** | P3, see [implementation plan §5](../../IMPLEMENTATION_PLAN.md#5-phases) |
| **Depends on** | P1 |
| **Branch** | `phase/p3-contract-2` |
| **Handover** | [HANDOVER.md](HANDOVER.md) |

This document holds everything needed to implement the phase. Working on it shouldn't require reading the full specification or plan.

## 1. Goal

Each handover gets a section that carries what its phase leaves for later phases. `phase-docs` reads that section, instead of searching earlier phases' documents. The checker warns about a question left open in a finished phase. A project on contract 1 can move to contract 2: the skills offer the move, and CONTRACT.md says how. This repository moves first, and from then on its sessions load the kit being built.

## 2. Requirements covered

The text of each requirement is quoted from [SPECIFICATION.md](../../SPECIFICATION.md) (version v0.7). This phase settles the feedback items `FB-7` (with `CT-8` and `WF-11`) and `FB-19` (with `WF-16` and `CT-9`).

| ID | Requirement (quoted) | What this phase does for it |
|---|---|---|
| CT-8 | `check_docs.py` warns about a question still open in the SPEC of a `Done` phase. | A warning per open question in the SPEC of a phase that plan §5.1 marks `Done`. |
| CT-9 | When a project follows an older contract than the installed kit's, the skills stop and offer to move it to the current one, and do so only with the user's go-ahead. CONTRACT.md lists what each contract version changed and how a project moves to it. For contract 2, each HANDOVER.md gets its "For later phases" section, filled for `Done` phases from what their documents leave for later. | CONTRACT.md §12, "Contract versions". The skills' contract check offers the move (Q3). `check_docs.py` names the project's version and §12. This repository is the first to move. |
| WF-11 | `phase-close` moves every answered question of the phase's SPEC to its answered table, without a new version. | A step in `phase-close`, before it closes the documents. |
| WF-16 | Each HANDOVER.md has a "For later phases" section: what the phase leaves for a later one, such as a decision, a limit, something left out of scope or a pitfall, each with the phase it is for and a link to the exact place that says more. `handover` adds items as they come up, and `phase-close` completes the section before closing the phase. `phase-docs` takes a new phase's items from this section of every `Done` phase, instead of searching their other sections (Q7). | The section in the contract, the template and the checker (D-6). Steps in `handover`, `phase-close` and `phase-docs`. |
| DO-2 | A phase's SPEC.md quotes the requirement text, plan decisions and earlier phases' lessons it needs, so a session reads only CLAUDE.md and that phase's two documents. | `phase-docs` takes earlier phases' lessons from their "For later phases", so none is missed (`FB-19`). |
| LS-2 | After each phase, `phase-close` sorts each lesson by who needs it: CLAUDE.md, a project skill, the phase rules, one phase, a later phase (its handover's "For later phases"), a stack candidate, or the kit. | The destination "a later phase", in contract §9 and in `phase-close`'s sorting. |
| WF-4, its part | `phase-docs` writes a phase's SPEC.md and HANDOVER.md, applies their review, and changes a SPEC during implementation. | `phase-docs` reads "For later phases" (`WF-16`). P4 does the rest (`WF-12`, `RL-5`). |
| WF-7, its part | `phase-close` closes a merged phase on `main`, updates the pending-wiring register, and reviews what the phase taught. | `phase-close` moves answered questions (`WF-11`) and completes "For later phases" (`WF-16`). P4 does the rest (`RL-4`). |

### 2.1 Quoted from the specification and the plan

- **Contract versions** (`CT-2`): "The contract has a version of its own, separate from the plugin's. It changes only when existing projects' documents would have to change to keep working with the skills."
- **Where it is recorded** (`CT-3`): "A project records the contract version it follows in CLAUDE.md and in the plan's header. A skill stops when it differs from the installed kit's."
- **One source of structure** (`CT-4`): "The required headings, header rows and table columns are written once, as blocks in CONTRACT.md, and the checker reads them from there."
- **Checks after each change** (`CT-7`): "Every skill that changes a document runs `check_docs.py` and fixes every error before committing." A version error is the exception: the move needs the user's go-ahead (`CT-9`), so the message says not to fix it by hand.
- **The kit built with itself** (`KD-1`): "The kit's repository follows its own contract: this specification, a plan, phase folders in `docs/phases/`, and a CLAUDE.md in the template's form, all checked by `check_docs.py`."
- **D-4:** "CONTRACT.md's fenced blocks stay the single source of the required headings, header rows and table columns. Contract 2 adds the handover's "For later phases" section there."
- **D-5:** "CONTRACT.md gets a "Versions" section: what each contract version changed, and the steps that move a project to it. Every skill's contract check points there when a project is older; there is no separate skill. `check_docs.py` names the project's version and that section." Reason: "`CT-9`. One place to keep up to date, and the skills the specification lists stay the same."
- **D-6:** "'For later phases' is a table, `| For | What | Where |`. For is a phase ID, several, or `Any`. What is the knowledge itself, in a sentence or two. Where links to the exact place that says more: a file and section, or an ID." Reason: "`WF-16`, Q7: a later phase gets the exact knowledge, or a link to it, without reading whole documents."
- **Plan §2.3, contract version 2** (plan v0.6):
  - "**What changes:** each HANDOVER.md has a required section, "For later phases", after "Pending wiring", with the columns of D-6. CONTRACT.md's version line says 2, and its new "Versions" section says what changed and how a project moves from 1 (D-5)."
  - "**How a project moves:** with the user's go-ahead, each HANDOVER.md gets the section, filled for `Done` phases from what their SPEC's "Out of scope" and §4.5 and their handover's decisions leave for later; CLAUDE.md's Process line and the plan's Kit row say contract 2; `check_docs.py` passes. The move is one commit, on a branch `contract-2` merged through a pull request, like a small fix (P3 Q2)."
  - "**The kit itself moves first:** this repository's documents move to contract 2 in P3, as the first use of `CT-9`."
  - "**The installed kit:** once this repository follows contract 2, the installed 0.1.0 stops on it (`CT-3`). Sessions here load the kit being built instead (§6.1)."
- **Plan §4, testing:** "`check_docs.py`: a project built from the templates passes; each kind of error, introduced one at a time, is found; a contract-1 project is named as one, with the way to move it." And: "Skills can't be unit-tested. Each phase that changes a skill tries it in a session that loads the kit being built, on a scratch project made with `SK-1`, and its handover says what was tried."
- **Plan §5.1, parallel work** (PQ-3: P2 runs beside P3, each in its own worktree):
  - "P2 owns `deliberate_bugs.py`, `wait_ci.py` and the `deliberate-bugs` skill; P3 owns `check_docs.py` and CONTRACT.md during its phase. A change to a file another phase owns is listed line by line in both SPECs: P2 changes only the lines of `handover` that start the CI wait, and one Commands row of the CLAUDE.md template."
  - "Each script has its own test file, so P2 and P3 don't edit the same tests."
  - "P2 merges `main` into its branch after P3 is merged, which also brings its handover to contract 2."
  - P3 is the riskiest phase: "it changes the contract every project follows, and moves this repository first."
- **Plan §6.1:** "From P3 on, sessions load the kit being built. Once this repository follows contract 2, the installed 0.1.0 stops on it (`CT-3`). Until then, the installed kit drives the work. […] In VS Code, the `phase-kit-dev` junction serves the main checkout's kit, so P3 is built in the main checkout, on its branch, and P2 in its own worktree (P3 Q1)."
- **PQ-1:** P6 moves exam-practice-simulator to contract 2 "with Daniel's go-ahead, on a branch of that repository, merged through a pull request there: the first real use of `CT-9`". Not this phase.
- **CLAUDE.md's phase rule "Contract first":** "A phase that changes a section, an ID, a status or a gate changes CONTRACT.md first, then the templates, the skills that cite it and `check_docs.py`, all in the same phase."
- **Contract 1 today:**
  - CONTRACT.md's §2 blocks list the handover's headings (Prompt to start or continue, Current state, Next steps, Tasks, Decisions and deviations, Known issues, Pending wiring, How to verify, Session log) and the columns of its three tables.
  - §9 routes lessons to CLAUDE.md, a project skill, the phase rules, one phase, a stack candidate or kit feedback.
  - Only `doc-review`, `phase-docs` and `phase-start` check the contract version, and they stop "and say so".
  - `check_docs.py` reports any other version as an error, "the documents and the skills may not match".

### 2.2 From earlier phases

From P1 (Test harness), all in its [HANDOVER.md](../P1-test-harness/HANDOVER.md) and [SPEC.md](../P1-test-harness/SPEC.md). No pending wiring in plan §5.4 is for P3.

- **Loading the kit being built in VS Code** (P1 SPEC Q2, P1-D7):
  - Once per PC, there is a marketplace named `phase-kit-dev`, at `F:\Development\phase-kit-dev`. Its `plugins\phase-kit` is a junction to the main checkout's, `F:\Development\phase-kit\plugins\phase-kit`.
  - A folder is switched to it with `claude plugin enable phase-kit@phase-kit-dev --scope local` and `claude plugin disable phase-kit@phase-kit --scope local`, run from that folder. These commands write its gitignored `.claude/settings.local.json`. Every other folder keeps the installed kit.
  - The `/plugins` dialog can't make this per-folder choice. A new session, or `/reload-plugins`, reads the kit live through the junction. VS Code's suggestion menu can still show an older description.
- **The worktree caveat** (P1 SPEC Q2): "A session in another worktree loads the kit of the working copy the junction points to." A session in a P3 worktree would load the main checkout's kit, not P3's branch's. Q1 decides how P3 deals with it.
- **The junction** is removed with `cmd /c rmdir`, never by a recursive delete (CLAUDE.md's Environment).
- **Which copy loaded:** `try-kit` step 3 puts a temporary word at the start of a skill's description in the checkout. A `claude -p` session started the same way then quotes the description back. `--tools Skill` is needed, or the session gets no skill list.
- **Tests** (P1-D1, P1-D2): the tests run `check_docs.py` as a subprocess, on the sample project that `tests/sample_project.py` builds from the templates. The builder stops with `TemplateChanged` when a template no longer has what it fills: a new template section needs the builder to fill it. P1's test `test_a_kit_row_on_another_contract_version` expects "Kit row follows contract N+1, but this kit is contract N".
- **Deliberate bugs on `check_docs.py`** (P1-D8, `kit-bugs`): until P2 is merged, they run with `kit-bugs`'s `unittest` wrapper, and on Windows with a copy of the runner that starts Git Bash. The 19 bugs of P1's T8 show the kind of bug each check needs.
- **A draft pull request** (P1 T5): CI runs only on pull requests and on `main`. The installed `handover` would then create a second pull request (`FB-27`, fixed in P4 as `WF-17`).
- **What P1 leaves that the move records:** when this repository moves, P1's handover gets its "For later phases" rows (§4.3.5).

## 3. Scope

### In scope

- CONTRACT.md:
  - version 2;
  - the "For later phases" section in the handover's blocks (D-6);
  - the lesson destination in §9;
  - the lifecycle's steps for the section and for answered questions;
  - §12, "Contract versions" (D-5).
- Templates:
  - the HANDOVER template's new section;
  - "contract 2" in the CLAUDE.md and plan templates.
- `check_docs.py`, with tests and the sample project:
  - open questions in `Done` phases;
  - the messages for an older or newer contract;
  - the "For later phases" For column.
- Skills:
  - the contract check offers the move (Q3);
  - `handover` adds items to the section;
  - `phase-close` completes the section, moves answered questions and routes lessons to a later phase;
  - `phase-docs` reads the section from every `Done` phase.
- This repository moved to contract 2: its CLAUDE.md, its plan's Kit row and §6 line, and its handovers.
- The README's sentence on contract versions.
- Measuring how P3's sessions load P3's own kit in VS Code (Q1).

### Out of scope

- Moving exam-practice-simulator: P6 (PQ-1).
- The other changes to `handover`, `phase-close`, `phase-docs` and `phase-start`, the HANDOVER template's prompt, and contract §5 to §7 on gates, pull requests and releases: P4.
- The kit feedback file, and the `Kit feedback` line in CLAUDE.md and the checker: P5.
- `deliberate_bugs.py`, `wait_ci.py` and the `deliberate-bugs` skill: P2.
- The specification's description of 0.1.0's parts, the CHANGELOG and the plugin's version: P6.

## 4. Design

### 4.1 Packages and files owned

Changed, owned by this phase:

- `plugins/phase-kit/CONTRACT.md`.
- `plugins/phase-kit/scripts/check_docs.py`.
- `tests/test_check_docs.py` and `tests/sample_project.py`. P2 doesn't change either.
- `plugins/phase-kit/templates/phase/HANDOVER.md`.
- `plugins/phase-kit/skills/phase-docs/SKILL.md`, `phase-close/SKILL.md`, `doc-review/SKILL.md`, `plan-draft/SKILL.md` and `phase-start/SKILL.md`. P4 changes them later, one after the other.

Shared files changed, line by line:

- `plugins/phase-kit/skills/handover/SKILL.md`:
  - **P3:** a contract check at the top (Q3), and a "For later phases" bullet in step 4.
  - **P2:** the "Scripts" line and the "Wait for CI" bullet of step 3. P3 doesn't touch those.
- `plugins/phase-kit/templates/PROJECT_CLAUDE.md`:
  - **P3:** the `Kit:` line, contract 2.
  - **P2:** one Commands row.
- `plugins/phase-kit/templates/IMPLEMENTATION_PLAN.md`: the **Kit** row and the first line of §6, contract 2.
- `README.md`: the "Versions" bullet on the contract: the skills offer the move.
- `CLAUDE.md`, this repository's:
  - **P3:** the `Kit:` line in Process (the move); the first paragraph of Skills, since the kit being built now drives the work (plan §6.1); and the Environment line on the kit being built, which says the main checkout is switched to it from P3 on (Q1).
  - **P2:** the `kit-bugs` line, a Commands row, Checks step 4, and the `scripts/` line of Code structure.
- `docs/IMPLEMENTATION_PLAN.md`: the **Kit** row and §6's first line, on P3's branch (P3-D4). Status changes still go straight to `main`.
- `docs/phases/*/HANDOVER.md`: the new section, as the move says (§4.3.5).

### 4.2 Interfaces and data

**CONTRACT.md's handover blocks** in contract 2: the new heading goes after `## Pending wiring`, and the new columns line after `Pending wiring | ID | What | For`.

```headings docs/phases/*/HANDOVER.md
## Prompt to start or continue
## Current state
## Next steps
## Tasks
## Decisions and deviations
## Known issues
## Pending wiring
## For later phases
## How to verify
## Session log
```

```columns docs/phases/*/HANDOVER.md
Tasks | Task | Status | Notes
Decisions and deviations | ID | Date | Decision | Reason | Review
Pending wiring | ID | What | For
For later phases | For | What | Where
```

**The HANDOVER template's section** (suggested wording):

```markdown
## For later phases

What this phase leaves for a later one: a decision, a limit, something left out of scope, a pitfall. `handover` adds items as they come up, `phase-close` completes the section, and `phase-docs` reads it when it writes a later phase's documents. For: a phase ID, several (`P4, P5`), or `Any`. What: the knowledge itself, in a sentence or two. Where: the exact place that says more, a file and section, or an ID.

| For | What | Where |
|---|---|---|
```

**CONTRACT.md §12, "Contract versions"** (P3-D1):

| Version | What changed | First kit |
|---|---|---|
| 1 | The first contract. | 0.1.0 |
| 2 | Each HANDOVER.md has a "For later phases" section after "Pending wiring": `\| For \| What \| Where \|`. | 0.2.0 |

Then, under "Moving from 1 to 2", the steps of §4.3.1.

**`check_docs.py`'s new messages:**

| Finding | Kind | Message |
|---|---|---|
| A project on an older contract, at each place that records it | Error | `<what> follows contract 1, but this kit is contract 2: with the user's go-ahead, move the project as CONTRACT.md §12 says. Don't change the number by hand.` |
| A project on a newer contract | Error | `<what> follows contract 3, but this kit is contract 2: update the kit.` |
| An open question in a `Done` phase's SPEC | Warning | `Q2 is still open, but P1 is Done: answer it, and move it to §9.1.` |
| A For value in "For later phases" that isn't a phase in plan §5.1, a list of them, or `Any` | Error | `For 'P9' should be phases in plan §5.1, or Any.` |

`<what>` is "CLAUDE.md's Process section" or "The plan's Kit row", as now. Both version messages keep today's start, "follows contract N, but this kit is contract M", so P1's test still holds.

**The skills' contract check** (suggested wording, Q3):

> Check CLAUDE.md's Process line first. If the project follows an older contract than [CONTRACT.md](${CLAUDE_PLUGIN_ROOT}/CONTRACT.md), stop: offer to move it as CONTRACT.md §12 says, and move it only with the user's go-ahead. If it follows a newer one, stop and say the kit needs updating.

### 4.3 Behaviour

#### 4.3.1 Contract 2 in CONTRACT.md

- **The version line:** `**Contract version:** 2`.
- **The paragraph under the title** says what a skill does when a project's version differs: offer the move when the project is older, ask for a kit update when it is newer.
- **§1, "Self-contained phases":** a phase SPEC takes earlier phases' lessons from their handovers' "For later phases".
- **§2:** the blocks of §4.2.
- **§7, Lifecycle:**
  - Step 3.4: `handover` adds to "For later phases" as items come up.
  - Step 3.5: `phase-close` moves answered questions to the SPEC's §9.1 and completes "For later phases".
- **§9's table** gets a row: "A later phase of this project" goes to "That phase's handover, 'For later phases', which `phase-docs` reads" (`LS-2`).
- **§12, "Contract versions":** the table of §4.2, then "Moving from 1 to 2":
  1. **Only with the user's go-ahead.** A skill that finds a project on contract 1 stops and offers the move.
  2. **Where it lands:** in one commit, on a branch `contract-2` from `main`, merged through a pull request like a small fix (§6, Q2).
  3. **Each HANDOVER.md on `main` gets the section** after "Pending wiring", with its table.
     - A `Done` phase's section is filled from what its documents leave for later. Start with its SPEC's "Out of scope" and §4.5, and its handover's decisions and known issues, then anything else in them that a later phase needs. Each row names the phase it is for and where it is said. Show the rows to the user before committing.
     - Every other phase gets the empty table on `main`, since its handover is there from `phase-docs` on. A phase in progress on its own branch takes the section into the branch when it next merges `main`, and adds its rows there (Q4).
  4. **CLAUDE.md and the plan:** CLAUDE.md's Process line and the plan's Kit row say contract 2, as does any other mention of the contract's number in the plan. Like a status change, this needs no new plan version.
  5. **The check:** `check_docs.py` passes.

#### 4.3.2 The templates

- **The HANDOVER template:** the section of §4.2, between "Pending wiring" and "How to verify".
- **The CLAUDE.md template:** its `Kit:` line says contract 2.
- **The plan template:** its Kit row and §6's first line say contract 2.

`check_docs.py --templates` passes.

#### 4.3.3 `check_docs.py`

- **Version (`CT-9`, D-5):**
  - As now, each place that records the version is checked: CLAUDE.md's Kit line and the plan's Kit row.
  - An older version gives the "move" error of §4.2, and a newer one the "update the kit" error.
  - The other checks still run, so the errors the move fixes show too, such as a missing "For later phases" (P3-D2).
- **Open questions (`CT-8`):**
  - For each phase plan §5.1 marks `Done`, each row in its SPEC's "9. Open questions" table gives the warning of §4.2.
  - A phase with another status may have open questions.
  - This needs the plan's phase statuses, which the checker already reads.
- **For later phases (D-6):**
  - The structure check comes from the contract's blocks, as for every section.
  - Each For cell must be `Any`, or one or more phase IDs from plan §5.1, separated by commas. An empty table is fine: a phase may leave nothing (P3-D3).

#### 4.3.4 The skills

- **Contract check (Q3):** the wording of §4.2, at the start of `doc-review`, `plan-draft`, `phase-docs`, `phase-start`, `handover` and `phase-close`.
- **`handover`, step 4:** a bullet, **For later phases**. Add what this session found that a later phase needs: a decision, a limit, something left out of scope, a pitfall. Each row gives the phase it is for (or `Any`), the knowledge in a sentence or two, and where it is said.
- **`phase-close`:**
  - **Before closing the documents:** every question in the SPEC's §9 that has an answer moves to §9.1, without a new version (`WF-11`). A question with no answer is asked now. The checker warns while one stays open (`CT-8`).
  - **Completing "For later phases":** start with the SPEC's "Out of scope" and §4.5, and the handover's decisions, known issues and session log, then anything else in the phase's documents that a later phase needs (Q4). Add what the section doesn't have yet.
  - **Sorting lessons (step 6):** a new destination, "a later phase: the handover's 'For later phases'" (`LS-2`).
- **`phase-docs`, step 4:**
  - The lessons come from the "For later phases" section of every `Done` phase: the rows whose For names this phase or `Any`. Follow a row's Where only for what the row doesn't say.
  - This replaces reading three sections of each dependency's handover (`WF-16`, `DO-2`).
  - Pending wiring still comes from plan §5.4.
- **`phase-docs`, step 6:** the new handover's section starts empty, apart from anything the phase already knows it leaves for later.

#### 4.3.5 Moving this repository (`CT-9`, the first use)

The move goes on P3's branch, not on a `contract-2` branch, because the contract and the documents must change in the same merge (P3-D4). In T4, a session that loads P3's branch's kit (Q1) runs a skill, which stops on the contract-1 repository and offers the move. With Daniel's go-ahead, it then moves the repository:

- **CLAUDE.md:** the `Kit:` line says contract 2.
- **The plan:** the Kit row and §6's first line say contract 2.
- **P1's handover** gets its section, with the rows for Daniel to agree. The candidates, from P1's documents:

  | For | What | Where |
  |---|---|---|
  | P2 | On Windows, a bare `bash` is WSL's launcher; Git Bash is three folders above `git --exec-path`, then `bin/bash.exe`. | P1 handover, Known issues |
  | P2 | P1's deliberate bugs ran with a `unittest` wrapper and a runner that starts Git Bash. | P1-D8, `kit-bugs` |
  | P2 | `wait_ci.sh` has no tests: P2 tests `wait_ci.py`. | P1 SPEC, Out of scope |
  | P3 | The kit being built loads in VS Code through the `phase-kit-dev` junction. A session in another worktree loads the working copy the junction points to. | P1 SPEC Q2 |
  | P5 | A project's `.gitattributes` (`DO-10`) is P5's; the kit's own is `* text=auto eol=lf`. | P1 SPEC, Out of scope; P1 T6 |
  | Any | CI's Python 3.9 job on Linux runs on `ubuntu-24.04`, the last Ubuntu with 3.9: move it when GitHub retires that image. | P1 SPEC Q3 |

- **P2's handover:**
  - **P2 not merged yet:** the copy on `main` gets the empty section. P2's branch adds its own items once it merges `main`.
  - **P2 merged first:** P2 is `Done`, and its section is filled from its documents, as for P1.
- **P3's own handover:** the section, with any items P3 has found by then.

#### 4.3.6 The sample project

- `tests/sample_project.py` fills P1's "For later phases" with one row for P2. P2's section stays empty, so the template's empty table is checked too.
- The sample project still passes with no error and no warning.

### 4.4 Dependencies

- **Software:** Python's standard library only.
- **From P1:** `tests/support.py`, unchanged; the sample project; `try-kit` and `kit-bugs`; CI's six jobs.
- **P2, in parallel:**
  - The shared files of §4.1 change only on the lines each phase lists.
  - If P2 is merged first, P3 merges `main` into its branch before its pull request.
  - If P3 is merged first, P2 merges `main` and gives its own handover the section.
- **The kit that drives P3's sessions:**
  - The installed 0.1.0 until T3.
  - From T3 on, P3's branch's own kit, loaded as Q1 says. The installed kit stops on a contract-2 repository.
  - A skill P3 is changing may be half done in a session that loads it, so commit each skill's change whole.

### 4.5 Decisions made in this phase

| ID | Decision | Reason |
|---|---|---|
| P3-D1 | The new section is "12. Contract versions", not "Versions". | §1 already has a paragraph called "Versions", about the documents' own versions. |
| P3-D2 | For a project on an older contract, `check_docs.py` reports the version error at each place it is recorded, then runs every other check as usual. | The other errors show what the move will change. One rule, and no second set of blocks for contract 1. |
| P3-D3 | "For later phases" may be empty. The checker checks only its For column: phases from plan §5.1, or `Any`. | A phase may leave nothing; a For that names no phase would never be read. |
| P3-D4 | This repository's move goes on P3's branch, not straight to `main`. That includes the plan's Kit row and §6 line and CLAUDE.md's Kit line, which `main` would otherwise take directly. | `main` passes its checks at every commit only if the contract and the documents change in the same merge. |
| P3-D5 | T3 and T4 are pushed together. Between them, the repository's own check fails by design: CONTRACT.md says 2 and the documents still say 1. | The draft pull request's CI then never sees that state. |
| P3-D6 | The pull request opens as a draft in T1. At the end, its description is updated with `gh pr edit --body-file` and it is marked ready with `gh pr ready`, instead of `handover`'s `gh pr create`. | As in P2: CI runs from T1, and the installed `handover` can't use an open pull request yet (`FB-27`). |

## 5. Security and privacy

- No new script, dependency, permission or network access (plan §3).
- The move changes only the project's own documents, and only with the user's go-ahead.
- The "For later phases" rows of a public repository carry no personal data (`NF-5`). The sample project's are invented.
- On Daniel's PC, T1 changes only which kit a folder loads, in its gitignored `.claude/settings.local.json`. The handover records it.

## 6. Testing

### 6.1 Automated tests

| Test | Type | Covers |
|---|---|---|
| `test_check_docs.py`: the templates pass `--templates`, with the HANDOVER's new section | unit | `CT-6`, `WF-16` |
| The sample project passes, with LF and with CRLF; P1's handover has a row in "For later phases" | unit | `KD-1`, `WF-16` |
| A handover without "For later phases": error, missing heading | unit | `WF-16`, `CT-4` |
| A For that isn't a phase in §5.1 or `Any`: error; `P2, P3` and `Any` pass | unit | `WF-16`, D-6 |
| A project on contract 1, with no section: the "move" error names contract 1 and CONTRACT.md §12, and the missing sections show; exit 1 | unit | `CT-9` |
| A project on a newer contract: the "update the kit" error (P1's test, which keeps its expected start) | unit | `CT-3` |
| An open question in a `Done` phase's SPEC: warning naming the question and the phase, exit 0; the same question in a phase `In progress`: nothing | unit | `CT-8` |
| `--list-assumed`, unchanged | unit | `CT-6` |
| CI, all six jobs | CI | `KD-1`, `NF-4` |

### 6.2 Manual checks

- **(User and Claude, T1)** In VS Code on Daniel's PC, a new session in P3's working copy loads P3's branch's kit, shown with `try-kit`'s "which copy loaded" check (Q1).
- **(User, T4)** Daniel's go-ahead for this repository's move, and his agreement to P1's "For later phases" rows.
- **(Claude, before the pull request)** `try-kit`:
  - A contract-1 scratch project, built with `main`'s `tests/sample_project.py` before P3 is merged, meets a skill of P3's kit. The skill stops and offers the move. With the go-ahead it moves the project, and `check_docs.py` from P3's branch passes on it (`CT-9`).
  - On the moved project: `phase-docs` writes P3's documents taking P1's "For later phases" rows; `handover` adds an item; `phase-close` completes the section and moves an answered question.
- **(Claude, before the pull request)** This repository passes `check_docs.py` as contract 2, in a session that loads the kit being built.
- **(Claude, before the pull request)** Deliberate bugs on `check_docs.py`'s new code, with `kit-bugs`: each new test is shown able to fail (`TE-1`).
- **(Claude, before the pull request)** CI's six jobs pass on the pull request.

## 7. Tasks

In order. Each task takes one working session or less. T1 measures what the design relies on.

| ID | Task |
|---|---|
| T1 | Measure, with Daniel, in VS Code: how a session in P3's working copy loads P3's branch's kit (Q1), with `try-kit`'s "which copy loaded" check. Record it in the handover. Push the branch and open the draft pull request (P3-D6). |
| T2 | `check_docs.py`: open questions in `Done` phases (`CT-8`), with tests. |
| T3 | Contract 2: CONTRACT.md (§4.3.1), the templates (§4.3.2), `check_docs.py`'s version messages and For check (§4.3.3), the sample project (§4.3.6), and tests. Commit, but don't push yet (P3-D5). |
| T4 | The contract check in the six skills (Q3). Then, in a session that loads the branch's kit, move this repository with Daniel's go-ahead (§4.3.5). The checks pass: push T3 and T4 together. |
| T5 | The skills for the section and for answered questions: `handover`, `phase-close` and `phase-docs` (§4.3.4). CLAUDE.md's Skills paragraph and the README's sentence. |
| T6 | `try-kit` (§6.2): a contract-1 scratch project moved by the kit being built, and each changed skill tried on it. |
| T7 | Deliberate bugs on `check_docs.py`'s new code, recorded in the handover; the pull request made ready (P3-D6). |

## 8. Done criteria

The checks that must all pass before the phase is merged.

- [ ] All tasks done
- [ ] The checks in CLAUDE.md pass locally, and CI's six jobs pass on the pull request
- [ ] This repository passes `check_docs.py` as contract 2, and its sessions load the kit being built
- [ ] A contract-1 scratch project moves to contract 2 with the kit being built, and passes the check
- [ ] The manual checks of §6.2 pass, the user's ones included
- [ ] Each new test is shown able to fail, and the handover lists the bugs and the tests that caught them
- [ ] Each changed skill was tried with `try-kit`, and the handover says how
- [ ] CLAUDE.md is within its budget
- [ ] HANDOVER.md is up to date, with every decision, the pending wiring and the "For later phases" items

## 9. Open questions

| # | Question | Draft assumption |
|---|---|---|

### 9.1 Answered questions

| # | Question | Decision |
|---|---|---|
| Q1 | Where is P3 built, so that its sessions load P3's branch's kit in VS Code once the branch is on contract 2? The `phase-kit-dev` junction points to the main checkout, and a session in a worktree loads what the junction points to. | In the main checkout, `F:\Development\phase-kit`, on P3's branch. From T1 on, that folder is switched to `phase-kit-dev`, so the junction serves P3's kit unchanged. P2 works in its own worktree. Documents for `main` are committed from a temporary worktree on `origin/main`, as the skills do when the working copy is busy. P2's handover says so. Plan v0.6 §6.1. |
| Q2 | How does a project's move to contract 2 land? | In one commit, on a branch `contract-2` from `main`, merged through a pull request like a small fix (contract §6), as PQ-1 chose for exam-practice-simulator. In this repository, P3's branch carries it instead (P3-D4). Plan v0.6 §2.3. |
| Q3 | Which skills check the contract version first? Until now only `doc-review`, `phase-docs` and `phase-start` did. | The six that change a project's documents: those three, `plan-draft`, `handover` and `phase-close`. `project-init` writes the current contract, and `deliberate-bugs` and `release` change no document that the contract defines. The checker's message also tells a skill not to change the number by hand. |
| Q4 | Found in T6, moving a contract-1 scratch project with a new session: the move gave a phase in progress nothing on `main`, but every phase's HANDOVER.md is on `main` from `phase-docs` on, so `main`'s check would fail on it. And the list of where a `Done` phase's rows come from read as complete: the session left out a lesson from the SPEC's requirements. | Agreed with Daniel: every phase that isn't `Done` gets the empty table on `main`, and a phase in progress takes the section into its branch when it next merges `main`, adding its rows there. A `Done` phase's rows, and `phase-close`'s, start with the listed sections and take anything else a later phase needs (§4.3.1, §4.3.4). |

## 10. Change log

| Version | Date | Changes |
|---|---|---|
| 0.3 | 2026-12-11 | Q4, from T6: during the move, every phase that isn't `Done` gets the empty section on `main`; the sources of a `Done` phase's rows, and of `phase-close`'s, are where to start, not a complete list. |
| 0.2 | 2026-12-11 | Review: agreed, Ready. Q1 to Q3 answered as drafted; plan v0.6 records Q1 (§6.1), Q2 (§2.3) and Q3 (P3's scope), quoted here. |
| 0.1 | 2026-12-11 | First draft |
