# phase-kit contract

**Contract version:** 2
**CLAUDE.md budget:** 12 KB

This is the one place that defines how a phase-kit project is organised: its documents and their sections, the IDs, the statuses, the review gates, the git rules, the pending-wiring register, where lessons go, and how a project moves to a newer contract. The kit's skills and templates follow it, and `scripts/check_docs.py` checks a project against it.

**A phase-kit project** is one whose CLAUDE.md has the Kit line in its "Process" section: `- **Kit:** phase-kit, contract N`. The kit can be installed for every project on a machine, so that it is there says nothing about the project. In a project without that line, or with no CLAUDE.md, every skill but `project-init` and `deliberate-bugs` says that the project isn't built with phase-kit, and stops, changing nothing. `project-init` starts projects, and `deliberate-bugs` works in any project when the user asks for it.

A project records the contract version it follows in two places: CLAUDE.md's "Process" section (`phase-kit, contract 2`) and the plan's header row **Kit**. When a project's version differs from this one, the skills stop: the documents would no longer match what the skills expect. A project on an older version can move to this one, as §12 says, and only with the user's go-ahead. A project on a newer version needs a newer kit.

The skills read only the sections they need. Where a skill says "CONTRACT.md §5", that is this file.

## 1. Documents

| File | What it holds | Written by | Changed by |
|---|---|---|---|
| `docs/SPECIFICATION.md` | What the project does, for every release. | `project-init` (v0.1) | `doc-review` |
| `docs/IMPLEMENTATION_PLAN.md` | How it is built: stack, decisions, architecture, phases. | `plan-draft` (v0.1) | `doc-review`; status changes by the phase skills |
| `docs/phases/PN-<name>/SPEC.md` | One phase, self-contained. | `phase-docs` | `phase-docs` |
| `docs/phases/PN-<name>/HANDOVER.md` | One phase's progress, decisions and next steps. | `phase-docs` | `phase-start`, `handover`, `phase-close`; `doc-review`, where a review makes it out of date (§9) |
| `docs/phases/PN-<name>/ACCEPTANCE.md` | A release's acceptance record, written in its last phase from the kit's template `templates/phase/ACCEPTANCE.md`, which that phase's SPEC names. | that phase | that phase |
| `CLAUDE.md` | What every session needs. | `project-init` | every phase; `phase-close` keeps it within budget |
| `.claude/skills/<name>/` | The project's own skills. | `phase-close` (skills review) | `phase-close` |
| `docs/PHASE_KIT_FEEDBACK.md` | What the project found wrong, unclear or missing in the kit, as `KF-n` items, if it keeps the file (§9). | `project-init`, from the kit's template `templates/PHASE_KIT_FEEDBACK.md`, when kit feedback is on | any session, as it finds a problem; `phase-close` reviews it |

The templates live in the kit (`templates/`). A project doesn't copy them.

**Self-contained phases.** A phase SPEC.md quotes the requirement text, the plan decisions and the lessons from earlier phases that it needs. It takes those lessons from the "For later phases" section of each `Done` phase's handover (§9). A session working on a phase reads CLAUDE.md, the phase's HANDOVER.md and its SPEC.md, and nothing else. When it has to open another document, that is a gap, noted in the handover.

**Precedence.** The specification, then the plan, then a phase SPEC. A problem found in a higher document is fixed there first, with a new version, and then flows down.

**Versions.** The specification, the plan and each phase SPEC count their own versions: v0.1, v0.2, …, v0.9, v0.10. A review round or a change raises the minor number. They are not the app's version, and they keep counting across releases; a release's tag keeps them as they were (`git show v1.0.0:docs/SPECIFICATION.md`). Status changes, ticked done criteria, register updates, a release's record and a link to the plan once it exists don't need a new version. Nor does a phase SPEC agreed without changes, its questions all answered as their draft assumptions: its status changes to `Ready`, and the questions move to its answered table, apart from those that a measurement will answer, which stay open until then (§7). The same goes for a SPEC taken as `Ready` with the `phase-spec` gate off: its `Assumed:` marks show what was taken, so its change log gets no row. Any other change raises the version. A change log has its newest version first; a document that already has another order keeps it.

## 2. Required structure

Numbered headings are fixed: never renumber or rename them, because the skills cite them. A project adds subsections at the end of a section (§2.5 after §2.4), level-4 headings inside one, or appendices after the last section, lettered A, B, …. Tables keep their header row even when they are empty.

`check_docs.py` reads the blocks below: the headings each document must have, in this order; the rows of its header table; and the columns of its tables. A heading pattern ending in `*` applies to every table under any heading starting with it.

```headings docs/SPECIFICATION.md
## Contents
## 1. Purpose
## 2. Scope
### Out of scope
## 3. Target platform
## 4. Concepts
### 4.1 Glossary
### 4.2 Structure
### 4.3 Rules
### 4.4 Example
## 5. Functional requirements
## 6. User interface
## 7. Non-functional requirements
## 8. Open questions
## 9. Decisions
### 9.1 Answered questions
### 9.2 Discarded proposals
## 10. Future ideas
## 11. Change log
```

```header docs/SPECIFICATION.md
Status
Last updated
Releases
```

```columns docs/SPECIFICATION.md
5.* | ID | Requirement | Source
7. Non-functional requirements | ID | Requirement | Source
8. Open questions | # | Question | Draft assumption
9.1 Answered questions | # | Question | Decision
9.2 Discarded proposals | ID | Proposal | Reason
11. Change log | Version | Date | Changes
```

```headings docs/IMPLEMENTATION_PLAN.md
## Contents
## 1. Tech stack
### 1.1 Technical decisions
## 2. Architecture
### 2.1 Modules and packages
### 2.2 Components
## 3. Security and privacy
## 4. Testing strategy
## 5. Phases
### 5.1 Overview
### 5.2 Phase details
### 5.3 Requirement coverage
### 5.4 Pending wiring
## 6. Working method
### 6.1 Project rules
## 7. Skills and context
## 8. Open questions
### 8.1 Answered questions
## 9. Change log
```

```header docs/IMPLEMENTATION_PLAN.md
Status
Last updated
Based on
Kit
```

```columns docs/IMPLEMENTATION_PLAN.md
1.1 Technical decisions | ID | Decision | Reason
5.1 Overview | Phase | Name | Folder | Release | Depends on | Status
5.3 Requirement coverage | Requirements | Phases
5.4 Pending wiring | ID | From | For | What | Status
7. Skills and context | ID | Skill | What it does | Status
8. Open questions | # | Question | Draft assumption
8.1 Answered questions | # | Question | Decision
9. Change log | Version | Date | Changes
```

```headings docs/phases/*/SPEC.md
## 1. Goal
## 2. Requirements covered
### 2.1 Quoted from the specification and the plan
### 2.2 From earlier phases
## 3. Scope
### In scope
### Out of scope
## 4. Design
### 4.1 Packages and files owned
### 4.2 Interfaces and data
### 4.3 Behaviour
### 4.4 Dependencies
### 4.5 Decisions made in this phase
## 5. Security and privacy
## 6. Testing
### 6.1 Automated tests
### 6.2 Manual checks
## 7. Tasks
## 8. Done criteria
## 9. Open questions
### 9.1 Answered questions
## 10. Change log
```

```header docs/phases/*/SPEC.md
Status
Phase
Depends on
Branch
Handover
```

```columns docs/phases/*/SPEC.md
2. Requirements covered | ID | Requirement (quoted) | What this phase does for it
4.5 Decisions made in this phase | ID | Decision | Reason
6.1 Automated tests | Test | Type | Covers
7. Tasks | ID | Task
9. Open questions | # | Question | Draft assumption
9.1 Answered questions | # | Question | Decision
10. Change log | Version | Date | Changes
```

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

```header docs/phases/*/HANDOVER.md
Status
Spec
Branch
Last session
```

```columns docs/phases/*/HANDOVER.md
Tasks | Task | Status | Notes
Decisions and deviations | ID | Date | Decision | Reason | Review
Pending wiring | ID | What | For
For later phases | For | What | Where
```

```headings docs/phases/*/ACCEPTANCE.md
## 1. Environment
## 2. The build
## 3. Automated tests
## 4. Requirements
## 5. Checks
```

```header docs/phases/*/ACCEPTANCE.md
Status
Version
Commit
Specification
```

```columns docs/phases/*/ACCEPTANCE.md
4. Requirements | ID | How it was checked | Result
```

```headings CLAUDE.md
## Process
## Skills
## Commands
## Checks
## Phase rules
## Code structure
## Conventions
## Release
## Environment
## Git
```

## 3. IDs

| ID | What | Defined in |
|---|---|---|
| `XX-n` | A requirement. Each functional area has its own prefix of two or three capital letters (`TR-3`), listed in specification §5's introduction; non-functional ones are `NF-n`. | Specification §5, §7 |
| `Qn` | A question about the specification. | Specification §8, then §9.1 |
| `D-n` | A technical decision. | Plan §1.1 |
| `PN` | A phase: `P1`, `P2`, …, numbered across every release. | Plan §5.1 |
| `W-n` | A pending connection between phases. | Plan §5.4 |
| `SK-n` | One of the project's own skills. | Plan §7 |
| `PQ-n` | A question about the plan. | Plan §8, then §8.1 |
| `PN-Dn` | A decision made in a phase (`P3-D2`). | Phase SPEC §4.5, or the handover's "Decisions and deviations" when taken during implementation |
| `PN Qn` | A question about a phase SPEC (`P5 Q3`). | Phase SPEC §9, then §9.1 |
| `PN Tn` | A task of a phase (`P2 T4`). | Phase SPEC §7 |
| `An` | A check of a release's acceptance (`A7`). | ACCEPTANCE.md §5 |
| `KF-n` | An item of the kit feedback file. | `docs/PHASE_KIT_FEEDBACK.md` |

- **IDs are never reused or renumbered.** A discarded requirement keeps its ID in specification §9.2. A new question takes the number after the highest ever used, answered ones included. A new task takes the next free number; only tasks not yet started may be renumbered.
- **Phase numbers go on across releases.** The second release's first phase is the one after the first release's last. Code, commits and documents cite IDs such as `P3-D2`, so each must stay unique.
- **A phase decision taken during implementation** gets the next free `PN-Dn` in the handover's "Decisions and deviations" table. When the SPEC gets a new version, the decisions that change what it describes go into its §4.5 too, with the same ID. The handover keeps each one's row, which then names the SPEC version that holds it: the pull request lists the decisions to review from there.
- **The Source column** of a requirement says who decided what it says, its numbers included:
  - `Requested`: asked for by the user, in the brief or in a review.
  - `Agreed`: a proposal the user accepted, or a choice that they left to Claude's recommendation.
  - `Proposed`: a suggestion waiting for review. A number that Claude adds to a quality the user asked for in words, such as "under 2 minutes" for "quick", makes the requirement one.
  - `Assumed`: a proposal accepted without review, because the `spec` gate is off (§5).

## 4. Statuses

| Of | Statuses |
|---|---|
| A phase, in plan §5.1 | `Planned` → `Spec draft` → `Ready` → `In progress` → `Done` |
| A phase SPEC, in its header | `Draft vX.Y` → `Ready vX.Y` |
| A handover, in its header | `Not started`, `In progress`, `Blocked`, `Done`, each with a short explanation |
| A task, in its handover's table | `To do`, `In progress`, `Blocked`, `In review` (the last task, while the pull request is open), `Done` |
| The specification or the plan, in its header | `vX.Y, draft for review`, `vX.Y, agreed`, or `vX.Y, agreed with assumptions` when a gate was off |

Phase status changes in plan §5.1 are committed straight to `main`, never on a phase branch: parallel phases would conflict.

**Merged, not closed yet.** On `main`, a phase's HANDOVER.md says `Not started` until its branch is merged (§6). So when plan §5.1 says `In progress`, and the handover on `main` says anything else, the phase is merged and waits for `phase-close`; in a release's last phase, for `release` first.

## 5. Review gates

A gate is a point where Claude stops until the user has reviewed. CLAUDE.md's "Process" section lists the gates that are on, in one line:

```text
- **Review gates:** spec, plan, phase-spec, deviation, pr, skills
```

`all` means every gate, and `none` means none. A session's prompt can change them for that session only ("gates for this session: pr"). New projects start with every gate on.

```gates
spec
plan
phase-spec
deviation
pr
skills
```

| Gate | With the gate on, Claude stops… | With the gate off, Claude… |
|---|---|---|
| `spec` | after each specification version that has open questions or proposals, until the user answers. | takes each draft assumption as the answer and accepts each proposal as written, marked `Assumed`, and goes on to the plan. |
| `plan` | once the specification is agreed, before writing the plan, until the user asks for it. Then after each plan version that has open questions or proposals, until the user answers. | writes the plan, does for it what `spec` does for the specification, and goes on to the first phase's documents. |
| `phase-spec` | before writing a phase's documents, until the user asks for them: the first phase's once the plan is agreed, and the next phase's once a phase is closed. Then after writing or changing the SPEC of a phase that hasn't started, until the user agrees it is `Ready`. | writes them, sets the SPEC `Ready` with its draft assumptions marked `Assumed`, and goes on to implement it. |
| `deviation` | when something found during implementation contradicts a phase SPEC, the specification or the plan, or when another phase's close contradicts the SPEC of a phase in progress, before changing course. | makes the smallest change that keeps every requirement, through the usual flow (higher document first, new version), records it as a decision to review, and goes on. |
| `pr` | once a phase's pull request is open, until the user merges it. | merges it itself, once CI passes on its last commit and every done criterion passes, then closes the phase. In a release's last phase, `release` comes between the merge and the close, and still waits for the user's go-ahead. |
| `skills` | after the skills review at a phase's close, until the user picks which changes to make. | makes the changes to the project's own skills and CLAUDE.md that clearly save time later, and lists them for review. |

A stop before a step ends when the user asks for that step, which they can do in the answer that agrees the step before ("agreed; start P3").

**A change to a phase SPEC** follows the phase's status, whoever makes the change: `phase-spec` until the phase starts, and `deviation` once it is `In progress`.

**What a merge agrees.** When the user merges a phase's pull request, the decisions it lists as `To review` become `Agreed`: `phase-close` sets them, removes the same decisions' `Assumed:` marks from the SPEC, and names them in its report. When Claude merges it, with the `pr` gate off, nobody has reviewed them, and they stay `To review`. A decision whose Review is `—` keeps it after any review.

**Always a stop, whatever the gates.** Tagging or publishing a release. Anything that can't be undone: force-pushing, rewriting `main`'s history, deleting branches, tags, repositories or the user's data on a device. Dropping or weakening a requirement. A change to security and privacy (plan §3): a new permission, network access, a secret, or a dependency outside the plan's list. Spending money or creating accounts. Filing kit feedback as an issue on the kit's repository (§9); adding an item to the project's kit feedback file needs no stop.

**Assumed answers are findable.** An answer taken with a gate off starts with `Assumed:` in its answered table, a deviation's answer in a SPEC's §9.1 included; a requirement accepted that way has Source `Assumed`; a decision of the plan (§1.1) or of a phase SPEC (§4.5) taken that way starts with `Assumed:` too; a decision in a handover has `To review` in its Review column, and the pull request lists it. A change that the skills review makes to CLAUDE.md or a project skill with the `skills` gate off is a decision of the phase, `To review`. The user can review them all later: `check_docs.py --list-assumed` lists them, and the `doc-review` skill applies the answers like any review.

**Running end to end.** With the gates off, a session carries on from one step to the next: specification, plan, then each phase's documents, implementation and close. A long plan still works best with one session per phase: each handover starts with a prompt for that.

## 6. Git

- `main` always builds and passes CI.
- **The repository on GitHub** exists before the first phase starts: pull requests, CI and releases are made there. `phase-start` stops without it, whatever the gates: only the user decides where it lives and whether it is public.
- Each phase is built on its own branch, `phase/pN-<name>`, where `<name>` is the phase folder's name without its `PN-` prefix. The branch is created from `main` with `--no-track` and pushed with `-u`, so a plain `git push` never pushes to `main`. Phases running in parallel use separate git worktrees.
- **Straight to `main`:** every version of the specification, the plan and a phase SPEC (one made during implementation too, then merged into the phase branch); a line of CLAUDE.md that an agreed answer about a phase SPEC contradicts; phase status changes; the pending-wiring register; the kit feedback file (§9); a release's record, once it is published; the closing edits after a phase is merged.
- **Several sessions on `main`,** as with phases in parallel:
  - **A push to `main` refused** because another session pushed first: `git fetch`, then `git rebase origin/main`. Two statuses on neighbouring rows of plan §5.1 stop the rebase on a conflict: keep both changes, `git add` the plan, and `git rebase --continue`. Then run `check_docs.py`, and push again.
  - **`main` checked out in another worktree,** so `git switch main` fails: work in a worktree detached at `origin/main` (`git worktree add --detach <folder> origin/main`), commit there, push with `git push origin HEAD:main`, and remove the worktree afterwards.
- **On the phase branch:** the code, the tests and every HANDOVER.md update until the merge.
- A phase is merged through a pull request with green CI, as a merge commit (`gh pr merge --merge`). The `pr` gate decides who merges.
- CI runs on pull requests and on pushes to `main`. A push to a phase branch that has no pull request yet starts no run.
- **A pull request opened early.** A phase may open its pull request as a draft once its branch has its first commit, so that CI runs on each push while it is built. Its SPEC says so. `handover` then updates that pull request and marks it ready for review, instead of opening another.
- **One CI run for the pull request.** `handover` commits and pushes the handover before it opens the pull request, or marks the draft ready, which starts no run. `phase-close` records the pull request's link and CI's result on `main`.
- **Links in a pull request's description** are full addresses, `https://github.com/<owner>/<repo>/blob/<branch>/<path>`, never relative paths: GitHub resolves a relative link against the pull request's own page, where it leads nowhere. A file that the pull request changes links to its branch, and any other to `main`. So a phase's HANDOVER.md links to its branch, and its SPEC.md, the plan and the specification, whose versions go straight to `main`, link there.
- **Small fixes** need no phase: a bug, or a small change that needs no design decision and fits in one session, is tracked as a GitHub issue, built on `fix/<name>` from `main` and merged through a pull request. If it changes what the specification describes, the specification changes first. Anything bigger is a phase.
- **No personal data or secrets** in the repository, public or private: not in CLAUDE.md, nor in any other committed file. A private repository can be made public later, with its whole history.
  - Secrets go where the project's stack keeps them, such as a `.env` file. Personal data that the project needs goes into a file of its own, which a session creates when the user asks. Git ignores both: the line in `.gitignore` comes before the file.
  - Examples and test data use the specification's example (§4.4).
  - The one exception is a brief that the user chooses to keep in a private project.

## 7. Lifecycle

1. **Start:** `project-init` writes specification v0.1 from the brief. `doc-review` applies each review round until it is agreed.
2. **Plan:** `plan-draft` writes plan v0.1 from the agreed specification. `doc-review` applies its reviews.
3. **Each phase:**
   1. `phase-docs` writes its SPEC.md and HANDOVER.md, and applies their review: the phase becomes `Ready`. A SPEC agreed without changes keeps its version (§1). When the user agrees it and asks to start the phase in the same answer, `Ready` and `In progress` go into one commit.
   2. `phase-start` begins each session: branch or worktree, status, next steps.
   3. Work follows SPEC.md, task by task, committing after each. Each task's commit also updates the handover: the task's row and "Next steps". A session cut short then leaves it up to date.
   4. `handover` ends each session: the checks, the handover, commit and push; when the done criteria pass, the pull request, once the handover is pushed (§6). It adds to the handover's "For later phases" what the session found that a later phase needs.
   5. After the merge, `phase-close` moves the SPEC's answered questions to its §9.1, sets what the merge agreed (§5), completes "For later phases", marks the phase `Done`, records the pull request's link and CI's result, updates the pending-wiring register, corrects CLAUDE.md's Code structure, and reviews the skills and CLAUDE.md. Then it has the SPECs of the phases that the close affects brought up to date, and compares the phase with those closed while it was built ("Closing beside other phases", below).
4. **Release:** the release's last phase checks every requirement it adds or changes, in ACCEPTANCE.md, written from the kit's template. It ends in this order: its pull request, the merge, the `release` skill, then `phase-close`, which checks that the release is published before marking the phase `Done`. Its SPEC's done criteria come in two groups, before the merge and after it.

**Measure first.** When a design depends on platform or device behaviour that nobody has measured (timing, what the system does in the background, a permission dialog, a library's limit), a throwaway probe measures it before anything is built on it. What takes minutes, and needs nothing the phase has still to build, can be measured while the SPEC is written. The rest is measured by the phase's first tasks: a question in SPEC §9 names the task, with what the design assumes until then. It stays there until it is measured, even once its assumption is agreed or taken, so §9.1 holds what was measured. A measured result says how it was observed: the command or the steps, the environment and the date.

**Tests that can fail.** A new test that passes on its first run is shown able to fail: one deliberate bug at a time in the code under test (the `deliberate-bugs` skill). The handover records each bug and the tests that caught it.

**Manual checks.** Each manual check in a SPEC's §6.2 starts with who makes it and when: `(User, before the pull request)`. `handover` asks for the user's checks that come before the pull request, and waits for them whatever the gates; those for the review go into the pull request's list for the reviewer. With the `pr` gate off there is no reviewer, so `handover` asks for those too, and waits, before it merges. A check made another way than the SPEC says counts once the user accepts it: the handover records how it was made, what it showed, and that they accepted it. One that Claude made another way is a decision of the phase, `To review`, which the pull request lists.

**Closing beside other phases.** Each phase closes once it is merged, without waiting for those built beside it. `phase-close` then finds each phase that isn't merged, has its documents written, and either depends on the closed phase or is named by a row of its "For later phases", `Any` included. `phase-docs` brings each one's SPEC up to date, by the gate of §5. A phase in progress takes the new version from `main` in its own session: when a session starts on it, after each task's commit, and before its pull request, never in the middle of a task. `phase-close` also compares what the closed phase learnt with each phase that closed while it was being built. It reports a contradiction with the fix it proposes (§6, "Small fixes"), and changes no merged code.

## 8. Pending wiring

When a phase uses a fake or a placeholder because the phase that provides the real thing isn't merged, the connection left to make is **pending wiring**. Plan §5.4 is its one register:

| ID | From | For | What | Status |
|---|---|---|---|---|
| W-3 | P6 | P8 | The editors use the in-memory repository; switch to the store. | Open |

- **During a phase**, a new item goes into the handover's "Pending wiring" table, with `—` as its ID and the phase it is for, or `—` when no phase is chosen yet.
- **At the phase's close**, `phase-close` gives each item whose ID is `—` the next `W-n` in plan §5.4 (`Open`), writes the ID back into the handover, and sets `Done (PN)` on the items this phase completed: those its SPEC §2.2 lists and its handover doesn't list as still open. An item no longer needed becomes `Dropped`, with the reason.
- **When a phase's documents are written**, `phase-docs` takes the `Open` items whose For is this phase, or `—` and inside its scope, into SPEC §2.2. It doesn't scan other handovers for them.
- **A release's last phase** ends with no `Open` item for that release.
- The plan can list items from the start, when the design already leaves a connection for later. `phase-docs` puts each one into the handover of the phase it comes from, with its `W-n`.

## 9. Lessons and context

Each phase runs in fresh sessions, so a lesson not written down is lost. Where it goes depends on who needs it:

| Who needs it | Where it goes |
|---|---|
| Every session of this project, whatever the phase | CLAUDE.md, within its budget |
| One layer, one kind of task or a few phases of this project | A project skill, `.claude/skills/<topic>/SKILL.md`, which loads only when its description matches the task |
| The next phase's documents | `Phase rules` in CLAUDE.md, which `phase-docs` applies |
| One phase only | That phase's SPEC.md or HANDOVER.md |
| A later phase of this project | This phase's handover, "For later phases", which `phase-docs` reads when it writes that phase's documents |
| Any project on the same stack | A project skill for now, marked `Stack candidate` in plan §7, to move into a stack plugin later |
| Every project on this machine, whatever the stack: its shell, its paths, how a tool behaves there | The user level, `~/.claude/CLAUDE.md`: proposed to the user, and added only with their go-ahead, whatever the gates |
| Any project: the process itself | The project's kit feedback file, if it keeps one; filed as an issue on the kit's repository only with the user's go-ahead |

**For later phases.** Each handover's section holds what its phase leaves for a later one, and what that phase couldn't learn from the code, the tests, CLAUDE.md or a project skill: a decision, a limit, something left out of scope, a pitfall. Each row names the phases it is for when the plan has them (a phase ID, or several), or `Any`, for what every later phase needs or no planned one covers. It says the knowledge itself in a sentence or two, and links to the exact place that says more. `handover` adds rows as they come up, and `phase-close` completes the section: with what the phase's own documents hold, and with what the phase took from earlier ones, in its SPEC §2.2, that still holds for a later phase. A row that names one phase is read only when that phase's documents are written, so nobody else would pass it on. `doc-review` corrects a row that a review makes out of date. `phase-close` corrects or removes, in the sections of the other `Done` phases, each row that its phase's work made untrue. `phase-docs` takes a new phase's rows from every `Done` phase, those for that phase or `Any`, instead of searching their other sections. It holds knowledge, not work: a connection left to make is pending wiring (§8).

**Kit feedback.** A project keeps a kit feedback file, `docs/PHASE_KIT_FEEDBACK.md`, when CLAUDE.md's Process section says `- **Kit feedback:** on`, the default. That line holds the rule, so every session follows it: as soon as a session finds the kit wrong, unclear or missing something, it adds an item with the next `KF-n`: what happened, the cause and a suggested change, with no private data from the project. The file goes straight to `main` (§6). `phase-close` reviews it after each phase, and offers to file each item with no issue yet on the kit's repository. It files one only with the user's go-ahead, whatever the gates, and the item records the issue.

- **Words after `on`** count too: with `on, no issues`, or the like, `phase-close` reviews the file and offers to file nothing.
- **`off`:** no skill writes the file or proposes kit feedback.
- **No line,** as in a project started with kit 0.1.0: the first skill that would add an item asks whether to keep the file, and records the answer as the line. Until then, nothing is written.
- The user can change the line at any time. A skill that finds it `on` with no file creates the file from the kit's template.

**The user level.** A note that holds for every project on one machine, whatever the stack, such as a shell's quirk, goes to `~/.claude/CLAUDE.md`, not to the project. A skill that meets one proposes the line, unless that file says it already, and adds it only with the user's go-ahead: the file is outside the project, and loads in every project on the machine.

**CLAUDE.md budget.** CLAUDE.md is loaded in every session, so it holds only what every session needs: the project, its process line, commands, checks, phase rules, code structure, conventions, release, environment and git. Its budget is at the top of this file. `check_docs.py` warns above it, and `phase-close` then proposes moving sections into project skills. A lesson that only one layer needs, such as the pitfalls of the UI tests, is a skill from the start.

**Project skills** are of two kinds: a procedure later phases repeat (a device helper, a release), or knowledge for one kind of task (a test framework's pitfalls). Each has a `description` that says when to use it, and keeps any shell script in a file next to it: a skill's text has its `$1`, `$2`, … replaced with the words it was invoked with.

## 10. Releases

- **Living documents.** One specification and one plan cover every release. Specification §2 says what each release holds, and §10 is the backlog.
- **Planning a release:** pick ideas from the backlog (`doc-review`). A new idea becomes a requirement with a new ID. One that names a requirement rewrites it, under its own ID. An assumption that waits there is reviewed now. Each is listed under the release in specification §2, and leaves the backlog. Then `plan-draft` adds the release's phases to the plan, numbered on from the last phase.
- **A change for a release not planned yet,** one that specification §2 has no part for, to a requirement already released: the specification goes on describing what exists. The change waits in §10, as an idea that names the requirement and, if the user said one, the release. The requirement is rewritten when that release is planned. The SPECs of `Done` phases keep their versions: they say what was built.
- **An assumption that the user leaves for a later release's planning** stays `Assumed`, with a line in specification §10 that names it.
- **Version numbers:** a release with new features raises the minor version (1.1.0); one with only fixes raises the patch (1.0.1).
- **A release's last phase** records how each requirement the release adds or changes was checked, in its ACCEPTANCE.md, written from the kit's template. A requirement whose check is still to come, such as one made after the release is published, has the result `Waits for An`, and one discarded before the release is named under the table. So the phase's done criteria, in the plan and in its SPEC, never ask for `Pass` on every row before the merge: there, a row is `Pass`, or `Waits for An` when a check made after the merge covers its requirement too, and after the release every row is `Pass`. The phase ends in this order: its pull request, the merge, the `release` skill, then `phase-close`, which checks that the release is published before marking the phase `Done` (§7). Only the user's go-ahead tags and publishes the release, given on its notes, which `release` shows with every item taken without review.
- **A change on seeing the release notes:** a change to the repository goes through a pull request, and `release` starts again from its first step on the new commit. The user's agreement to the notes still counts if the notes and the artifact's hash are unchanged.

## 11. Writing documents

- **One behaviour per requirement:** testable, in the present tense ("The app shows …"), with numbers rather than "soon" or "a few".
- **Every open point is a question** with the assumption the document uses meanwhile, so the user can just confirm it. Never settle an open point silently.
  - **When the user keeps a choice open on purpose,** the assumption is what the documents say now, and the question says that it isn't a recommendation. The idea waits in the question, and goes to specification §10 only if the user puts it off to a later release.
- **UI text** quoted in the specification is fixed wording. Elsewhere it is a suggestion: the project's resource files hold the final wording, and changing it needs no new SPEC version.
- **Keep the structure:** the headings and tables of §2, and rows in their order rather than sorted by ID.
- **Dates** are the user's local ones. GitHub gives the time of a merge or a release in UTC: convert it before writing it down.
- **Plain, short sentences.** Name things by their ID the first time they come up in a paragraph.

## 12. Contract versions

The contract's version changes only when existing projects' documents would have to change to keep working with the skills. Each version, what it changed, and the first kit release that follows it:

| Version | What changed | First kit |
|---|---|---|
| 1 | The first contract. | 0.1.0 |
| 2 | Each HANDOVER.md has a "For later phases" section after "Pending wiring", with the table `\| For \| What \| Where \|` (§9). | 0.2.0 |

**When a project is older.** A skill that finds a project on an older contract stops and offers to move it, one version at a time, with the steps below. It moves the project only with the user's go-ahead, whatever the review gates say. `check_docs.py` names the project's version and this section; its other errors then show what the move will change. Don't change the version's number by hand: the documents must change with it.

**Every move,** whatever the versions:

- CLAUDE.md's Checks run before the stop, and so before the pull request opens.
- The stop before the commit shows the user the Checks' results and what the move writes. It holds even when a go-ahead given before included the commit: nobody can agree what they haven't seen.
- The pull request is merged only once the newer kit is installed where the project is worked on: until then, the installed one stops on it.

**Moving from 1 to 2:**

1. **A branch:** `contract-2`, from an up-to-date `main`. The move is one commit there, merged through a pull request like a small fix (§6), but with no issue.
2. **Each HANDOVER.md on `main`** gets the section "For later phases", after "Pending wiring", with the template's text and table:
   - **A `Done` phase:** fill it from what the phase's documents leave for later. Start with its SPEC's "Out of scope" and §4.5, and its handover's decisions and known issues, then anything else in them that a later phase needs. Each row names the phase it is for, or `Any`, and where it is said.
   - **Every other phase:** the empty table. Its handover is on `main` from the time `phase-docs` wrote it, so `main` needs the section too.
   - **A phase in progress on its own branch** takes the section from `main` in step 6, and adds its rows there.
3. **The version:** CLAUDE.md's Process line and the plan's Kit row say `contract 2`, as does any other place in the plan that names the contract's number. Like a status change, this needs no new plan version.
4. **The checks:** `check_docs.py` passes, and so do CLAUDE.md's Checks.
5. **Stop before the commit,** whatever the gates: show the user the Checks' results and the rows of every `Done` phase, and change them as the user says. Then commit, push the branch, and open the pull request.
6. **Once it is merged,** merge `main` into the branch of every phase in progress, and push. Until then that branch's CLAUDE.md names the older contract, and the skills stop there. If its HANDOVER.md conflicts, because the branch changed the lines next to the new section, keep both.
