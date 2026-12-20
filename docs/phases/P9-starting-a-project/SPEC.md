# P9 — Starting a project, and its documents: Specification

| | |
|---|---|
| **Status** | Ready v0.2 |
| **Phase** | P9, see [implementation plan §5](../../IMPLEMENTATION_PLAN.md#5-phases) |
| **Depends on** | P6, P8 |
| **Branch** | `phase/p9-starting-a-project` |
| **Handover** | [HANDOVER.md](HANDOVER.md) |

This document holds everything needed to implement the phase. Working on it shouldn't require reading the full specification or plan.

## 1. Goal

What Claude chose stands out from what the user asked for: in the specification's Source column, and in a project started with nobody there to answer. A review reaches every document it touches, the plan and the handovers included, and a change for a release that isn't planned yet has a place to wait. What a phase leaves for later ones is only what they couldn't learn elsewhere, and it is no longer lost once the phase it was for is done.

## 2. Requirements covered

The text of each requirement is quoted from [SPECIFICATION.md](../../SPECIFICATION.md) (version v0.20). This phase settles the feedback items `FB-40` to `FB-46`, `FB-70`, `FB-72`, `FB-73`, `FB-82`, `FB-91`, `FB-109`, `FB-111`, `FB-112` and `FB-114`; §2.1 says what each one found.

| ID | Requirement (quoted) | What this phase does for it |
|---|---|---|
| WF-18 | When `project-init` can't ask its round of questions, it takes the defaults: every review gate on, kit feedback on, and a local repository, treated as public. The other open points become questions in specification §8. Its report says what it took. | `project-init` steps 2 and 9 (§4.3.1, Q1). |
| WF-19 | When a project has no repository on GitHub yet, `project-init` says that it needs one before P1 starts. `phase-start` stops when the repository has no GitHub remote, and says what to do. | Its first sentence, in `project-init` and the CLAUDE.md template's Git line (§4.3.1). P7 did the second. |
| DO-12 | A requirement's Source says who decided what it says, its numbers included. A number that Claude adds to a quality the user asked for in words makes the requirement `Proposed` until the user reviews it. An answer that leaves a choice to Claude's recommendation gives `Agreed`. | CONTRACT.md §3, the specification template's Source list, `project-init` (§4.3.1) and `doc-review` (§4.3.2). |
| WF-20 | When the user confirms a draft assumption that holds a behaviour no requirement has, `doc-review` adds that requirement, as `Agreed`, and its report says so. | `doc-review` step 2, for a question of the plan too (§4.3.2, P9-D3). |
| WF-21 | When an answer moves a limit that the worked example shows, `doc-review` may change the example's data, which is invented, and works its numbers out again. | `doc-review` step 3 (§4.3.2). |
| WF-22 | `doc-review` searches the plan for every ID that an answer touches, as it does the specification. It also corrects the rows of the handovers' "For later phases" that the review makes out of date. | `doc-review` steps 3 and 5 (§4.3.2, P9-D5, P9-D6). |
| GT-7 | An assumption that the user leaves for a later release's planning stays `Assumed`, with a line in specification §10 that names it. | CONTRACT.md §10, the specification template's §10, and `doc-review`'s review of the assumptions (§4.3.2). |
| RL-14 | After a release, a change to one of its requirements for a release not planned yet waits in specification §10, as an idea that names the requirement. The requirement is rewritten when that release is planned. The SPECs of `Done` phases keep their versions. | CONTRACT.md §10, the specification template's §10, and `doc-review` steps 4 and 5 (§4.3.2, P9-D7, P9-D8). |
| WF-23 | When the specification fixes the phases, `plan-draft` keeps them, and asks a question (`PQ-n`) about each one that breaks a rule for phases, such as their size. | `plan-draft` step 6 (§4.3.3). |
| DO-13 | The templates fit a project of any kind. The specification template says to rename the first column of §6's table in a project without screens, such as to Command or File. The shared files that the plan template and `plan-draft` give as examples are ones any project can have. | The specification and plan templates, and `plan-draft` step 6 (§4.2, §4.3.3). |
| EX-1 | The core kit names no language, framework, build tool, test runner or device. Anything that does belongs to a stack kit, a project or the user level, as [§4.3](../../SPECIFICATION.md#43-rules) decides. | What 0.2.0 lacks of it: the examples of shared files (`FB-45`), and two more that name a stack's tools (`FB-114`, Q2). |
| DO-15 | The commands in a project's CLAUDE.md run from the repository's root, unless their row names another folder. The template says so. | The CLAUDE.md template's Commands (§4.2). |
| DO-6 | Each document counts its own versions, v0.1, v0.2, …, across releases. Status changes, ticked criteria and register updates need no new version. A change log has its newest version first; a document that already has another order keeps it. | Its last sentence: CONTRACT.md §1, three templates, and `doc-review` step 4 (§4.2, P9-D11). The rest is in 0.1.0. |
| WF-16 | Each HANDOVER.md has a "For later phases" section: what the phase leaves for a later one, such as a decision, a limit, something left out of scope or a pitfall, each with the phase it is for and a link to the exact place that says more. An item holds what a later phase couldn't learn from the code, the tests, CLAUDE.md or a project skill, and it names the phases when the plan has them, or `Any`. `handover` adds items as they come up, and `phase-close` completes the section before closing the phase. It also carries on what the phase took from earlier ones, in its SPEC §2.2, and still holds for a later phase. `phase-docs` takes a new phase's items from this section of every `Done` phase, instead of searching their other sections (Q7). It names each phase that is merged but not closed yet and, with the `phase-spec` gate on, offers to close it first. While that phase stays open, it takes the items that its section already has on `main`, and says in the SPEC that they may be incomplete. | What an item holds and which phases it names, and the items a close carries on: CONTRACT.md §9, the HANDOVER template, and `phase-close` (§4.3.4, Q3). The rest is in 0.2.0, P7 and P8. |

### 2.1 Quoted from the specification and the plan

- **The feedback items** (docs/FEEDBACK.md), summarised, with the decisions agreed:
  - `FB-40`: `project-init` doesn't say what to do when its round of questions can't be asked, or which Source an answer left to Claude's recommendation gives. It takes the defaults, and that answer gives `Agreed`.
  - `FB-41`: no rule for the Source of a number that Claude adds to a quality asked for in words. In a project, `SN-1` said `Requested` for 7 days that Claude chose. The requirement is `Proposed` until the user reviews it.
  - `FB-42`: the specification template's §6 table has a "Screen" column, with no word that a project without screens may rename it.
  - `FB-43`: `doc-review` has no rule for a confirmed draft assumption that holds a behaviour no requirement has. "Otherwise no phase covers or tests it."
  - `FB-44`: nothing says whether the worked example's data may change when an answer moves a limit that the example shows. It may: "The data is invented, and has to match the rules."
  - `FB-45`: `plan-draft` doesn't say what to do when the specification fixes the phases, and the plan template's rules for parallel work name an app's shared files.
  - `FB-46`: `doc-review` step 3 names only some of the plan's sections, and doesn't say to search the plan for each answered ID.
  - `FB-70`: after a release, a review that changes a requirement for a release not planned yet has no rule. The change waits in §10. "So the specification goes on describing what exists."
  - `FB-72`: no mark for an item left for a release's planning. No new mark: it stays `Assumed`, with a line in §10, "which planning a release reads already".
  - `FB-73`: `doc-review` has no step for the "For later phases" rows that a review makes out of date.
  - `FB-82`: `project-init` accepts a repository created later, but the plan's CI, pull requests and releases all need GitHub. It says that GitHub is needed before P1.
  - `FB-91`: nothing asks for the folder that a command runs from. It is the repository's root, unless the command's row names another.
  - `FB-109`: a "For later phases" row that names one phase is read only when that phase's documents are written. Shelf Life's P1 left nine rows for P2, one of them about PowerShell 5.1's `>`, which holds for any release. The close of P2 goes through P2's SPEC §2.2, and writes a new row for what still holds.
  - `FB-111`: nothing says in which order a document's change log goes. Newest first, and a document that already has an order keeps it.
  - `FB-112`: a close adds many rows for `Any`, and every later phase reads them all. No limit, but a row holds only what a later phase couldn't learn from the code, the tests, CLAUDE.md or a project skill, and it names the phases when the plan has them.
  - `FB-114`, found while this SPEC was written (Q2): `project-init` step 3 names `adb`, and the CLAUDE.md template's Commands row names Gradle. "Both lose the name, and keep the example without it."
- **Specification §4.3,** the rules this phase applies:
  - Rule 1: "A piece belongs in the core kit only if it would read the same in a project on any stack, on any machine. It names no language, framework, build tool, test runner, device or vendor tool." Test report formats, and the console formats that the bug runner reads, are fine.
  - Rule 5: "A core skill may say "the project's device skill, if there is one", but never names one."
- **Plan v0.19:**
  - D-10: "0.3.0 adds no skill, script or template. Each new rule is written once, in CONTRACT.md or in the skill that applies it, and the contract stays at version 2."
  - Ownership in 0.3.0: P9 owns "`project-init`, `doc-review` and `plan-draft`, and in `phase-close` what `WF-16` still needs". "CONTRACT.md is shared: each SPEC lists the sections it changes."
  - Order (PQ-5): "one phase at a time, in the order of their numbers."
  - Faults that the tries find (PQ-6): "those that stop the lifecycle, give a wrong result or break a requirement 0.3.0 adds or changes, with Daniel's go-ahead. The others go into the feedback register for a later release."
  - PQ-4: P11's acceptance is Shelf Life's second release, in `davamix/shelf-life-off`, "where the review of 1.0.0 left one change and one assumption for later". P9 leaves that repository as it is.
- **Phase rules** (CLAUDE.md): contract first, then the templates and the skills; each changed skill is tried in a session that loads the kit being built; the core kit names no stack.

### 2.2 From earlier phases

From the "For later phases" sections of P1 to P8, all `Done`. Plan §5.4 has no `Open` item, and P9 leaves none. Each line says whom its row was for, which P9's own close needs (§4.3.4).

- **The repository on GitHub** (P7 handover, for P9): CONTRACT.md §6 has the rule, "exists before the first phase starts", and `phase-start` step 1 the stop, with the two ways to go on: the user gives the address of one that exists, or gives its name and whether it is public, and Claude creates it with their go-ahead. `project-init` uses the same ones.
- **The end of a review** (P7 handover, for P9): `doc-review` and `phase-docs` share it: the checker, one commit, its message. `doc-review` steps 6 and 7 have theirs already.
- **P8's lines to keep** (P8 handover, for P9 and P10): CONTRACT.md §4 (a task's statuses; merged, not closed yet), §5 (a change to a phase SPEC; what a merge agrees), §7 (step 3.5; closing beside other phases), §9 (words after `on`), §11 (dates) and §12 (every move); the HANDOVER template's two legends, under "Tasks" and "Decisions and deviations". In `phase-close`, everything but the bullet on "For later phases" and the lines of step 6 named in §4.1.
- **What a merge doesn't agree** (P8 handover, for P9): an answer taken with the `phase-spec` gate off keeps its `Assumed:` after the user's merge, and a decision that the pull request didn't list stays `To review`. `doc-review`'s review of the assumptions is where both are settled (§4.3.2).
- **The sample project's P2** (P8 handover, for P9) says `In progress` in its handover on `main` with nothing merged, so a session reads it as merged and not closed. It stays so (P9-D14).
- **Trying a skill:**
  - Claude manages `phase-kit-try`, `shelf-life-off` and `shelf-life-on` as its own: a SPEC needn't ask for a go-ahead there (P8 handover, for P9 to P11). P9's tries change nothing on GitHub (P9-D16).
  - A `claude -p` session does what its prompt's facts allow. An invented answer has to be one that the user could give (P7 handover, for P8 to P10).
  - A local copy stops `git push` only: `gh` still changes the real repository, so the prompt forbids it (P8 handover, for P10 and P11, but true here).
  - To try `project-init`: a new folder with only a `BRIEF.md`. Check what each try wrote against this SPEC, line by line: three of P5's five projects had a note in the wrong section that the session's report quoted without noticing (P5 handover, `Any`).
  - Each changed skill needs a session that reads it fresh, with a prompt that names the situation, not the rule. A fix is tried again: three of P6's ten had a fault (P6 handover, `Any`).
  - While a session loads the kit from this checkout, don't switch its branch or edit a skill that it uses (P5 handover, `Any`).
- **With the `phase-spec` gate on,** any new version of a `Ready` SPEC makes it a draft again (P8 handover, `Any`).
- **`kit-checks`** runs every check, the 79 tests included, in about 13 seconds (P7 handover, `Any`).

## 3. Scope

### In scope

- CONTRACT.md: §1 (the order of a change log), §3 (the Source column), §9 (what a "For later phases" row is for, and the rows a close carries on), §10 (what waits for a release's planning).
- The templates of the specification, the plan, CLAUDE.md, the phase SPEC and the handover.
- The skills `project-init`, `doc-review` and `plan-draft`, and what `WF-16` still needs in `phase-close`.
- Trying them, in new projects and on local copies of Shelf Life.

### Out of scope

- `release`, `deliberate-bugs` and the scripts: P10. P9 needs no change in `check_docs.py` (P9-D13).
- The plugin's version, the CHANGELOG, the README and the specification's In column: P11.
- A project that stays local, with no repository on GitHub: specification §10 (`FB-82`).
- A limit on the number of "For later phases" rows, and pruning those of `Done` phases: `FB-112` was decided without one.
- Planning a release from what waits in specification §10: the rule is here, and P11's acceptance run uses it for the first time (`RL-3`).
- Moving Shelf Life's `EX-4` back to §10: P11 starts from that repository as it is (PQ-4).

## 4. Design

### 4.1 Packages and files owned

Changed, owned by this phase:

- `plugins/phase-kit/skills/project-init/SKILL.md`, `doc-review/SKILL.md` and `plan-draft/SKILL.md`.
- `plugins/phase-kit/templates/SPECIFICATION.md`, `IMPLEMENTATION_PLAN.md` and `PROJECT_CLAUDE.md`.
- `.claude/skills/try-kit/SKILL.md`: the moments of Shelf Life's history that a try can start from.

Shared, changed line by line:

- `plugins/phase-kit/CONTRACT.md`: two sentences in §1, the Source column's bullets in §3, one paragraph in §9, three bullets in §10. P10 changes §10 too, after P9.
- `plugins/phase-kit/skills/phase-close/SKILL.md`: in step 3, the bullet "For later phases"; in step 6, the bullet that sends a lesson to that section, and "Once the changes are made".
- `plugins/phase-kit/templates/phase/SPEC.md`: one line under "Change log" (P9-D11).
- `plugins/phase-kit/templates/phase/HANDOVER.md`: the text of "For later phases".

P9 runs alone (PQ-5). No script or test changes.

### 4.2 Interfaces and data

The wording below is a suggestion. The files hold the final wording, and changing it needs no new SPEC version, as long as it says the same.

**CONTRACT.md §1,** in "Versions", added:

> A change log has its newest version first. A document that already has another order keeps it.

**CONTRACT.md §3,** "The Source column", which now says who decided what the requirement says, its numbers included:

> - `Requested`: asked for by the user, in the brief or in a review.
> - `Agreed`: a proposal the user accepted, or a choice that they left to Claude's recommendation.
> - `Proposed`: a suggestion waiting for review. A number that Claude adds to a quality the user asked for in words, such as "under 2 minutes" for "quick", makes the requirement one.

**CONTRACT.md §9,** "For later phases", whose first sentences become:

> **For later phases.** Each handover's section holds what its phase leaves for a later one, and what that phase couldn't learn from the code, the tests, CLAUDE.md or a project skill: a decision, a limit, something left out of scope, a pitfall. Each row names the phases it is for when the plan has them, or `Any`, says the knowledge itself in a sentence or two, and links to the exact place that says more. `handover` adds rows as they come up, and `phase-close` completes the section: with what the phase's own documents hold, and with what the phase took from earlier ones, in its SPEC §2.2, that still holds for a later phase. A row that names one phase is read only when that phase's documents are written, so nobody else would pass it on. `doc-review` corrects a row that a review makes out of date.

The rest of the paragraph stays: who reads the rows, and that a connection left to make is pending wiring.

**CONTRACT.md §10,** where "Planning a release" changes, and two bullets follow it:

> - **Planning a release:** pick ideas from the backlog, specification §10. A new idea becomes a requirement with a new ID. One that names a requirement rewrites it, under its own ID. An assumption that waits there is reviewed now. Each is listed under the release in specification §2, and leaves the backlog (`doc-review`). Then `plan-draft` adds the release's phases to the plan, numbered on from the last phase.
> - **A change for a release not planned yet,** one that specification §2 has no part for, to a requirement already released: the specification goes on describing what exists. The change waits in §10, as an idea that names the requirement and, if the user said one, the release. The requirement is rewritten when that release is planned. The SPECs of `Done` phases keep their versions: they say what was built.
> - **An assumption that the user leaves for a later release's planning** stays `Assumed`, with a line in §10 that names it.

**The specification template:**

- The Source list says the same as CONTRACT.md §3, in its own short form: "**Agreed**: a proposal accepted in review, or a choice left to Claude's recommendation"; "**Proposed**: a suggestion waiting for review, such as a number that Claude added to "quick"".
- §6: "In a project without screens, rename the table's first column, such as to Command or File."
- §10: "The backlog: ideas no release plans yet, listed so they are not lost. What waits for a release's planning is here too, each line naming its ID: a change to a requirement already released, or an assumption still to review. An idea picked for a release goes into that release's part of §2, as requirements with new IDs or as a change to the one it names, and leaves this list."
- §11: "Newest first."

**The plan template:** the shared files are "the build's files, the configuration, the program's entry point, the README, …". §9: "Newest first."

**The phase SPEC template,** §10: "Newest first."

**The CLAUDE.md template:**

- Commands: "Filled in by P1. They run from the repository's root, unless their row names another folder."
- The deliberate-bugs row, without Gradle's name (Q2): "for a runner whose console `deliberate_bugs.py` doesn't read, the option that writes JUnit XML or TRX, …".
- Git, for a project that is local for now: "the user decides when to create it, before P1 starts, and whether it is public".

**The HANDOVER template,** "For later phases":

> What this phase leaves for a later one, and what that phase couldn't learn from the code, the tests, CLAUDE.md or a project skill: a decision, a limit, something left out of scope, a pitfall. `handover` adds items as they come up, `phase-close` completes the section, and `phase-docs` reads it when it writes a later phase's documents. For: the phases it is for when the plan has them (`P4`, or `P4, P5`), otherwise `Any`. What: …

**What was measured for this SPEC,** on 2026-12-20, on Windows 11 with Python 3.12.8 and git 2.47.1, on clones of exam-practice-simulator, both Shelf Life projects and the try repository, and on this repository:

| What | How | Result |
|---|---|---|
| Whom the "For later phases" rows are for | A script read the table of every handover on `main` | 246 rows. 150 are for `Any`; the other 96 name phases, and each is read only by those. Shelf Life with the gates on: 9 of P1's 12 rows are for P2, the plan's last phase |
| Whether rows repeat what is said elsewhere | The 13 rows that Shelf Life's P2 (gates on) left for `Any`, read against its CLAUDE.md and tests at `6e19734` | 6 of the 13 are said there already: the version between releases, the upgrade check, the build's bytes, the variable for the end-to-end tests, the file's name, and the lists of modules |
| What a close could carry on | P1's 9 rows for P2, read against the same files | 2 still hold and aren't said there: PowerShell 5.1's `>`, which only the README names, and CI's time. The others are done, or are in CLAUDE.md |
| What looking up a row costs (Q3) | The size of the section in the 25 handovers | 0.1 to 6.7 KB each, in handovers of 2 to 43 KB |
| The order of change logs | The same script, on the 31 documents with more than one version | 17 newest first, 14 oldest first, none mixed. The try repository has both orders, in different documents |
| A behaviour confirmed in the plan only (P9-D3) | Shelf Life with the gates on, at `079c961`: its `PQ-4` and its specification | `PQ-4`, confirmed as drafted, refuses a pantry file with a key that the specification doesn't list. The program does so, and no requirement says it: `ST-5` names "a missing or invalid field" only |
| The templates' new lines | The lines for §6, §11, the plan's §9, the SPEC's §10, Commands and "For later phases" were put into a clone of this repository | `check_docs.py --templates`, the 33 tests of `test_check_docs.py` and the sample project pass, and so does the sample with the §6 column renamed to Command |
| The tries' starting points | `copy.py` on both Shelf Life projects, at `ab7d602` and `eca1e8b` | Both copies made. At `eca1e8b`, `check_docs.py` gives no error, and `--list-assumed` still lists every assumption of 1.0.0 |

### 4.3 Behaviour

What isn't named here stays as it is.

#### 4.3.1 `project-init`

1. **Step 2, when the round can't be asked** (`WF-18`, P9-D1, P9-D2). It can't when no answer of the user's comes back: the question tool isn't there, it is refused, or it returns without one (Q1). Then, for what the brief leaves open:

   | What | Default |
   |---|---|
   | The review gates | Every gate on |
   | Kit feedback | On |
   | The repository | Local for now, treated as public |
   | Anything else in the round | A question in specification §8, with its draft assumption |

   - It goes on to the first commit, without stopping half way. Nothing is created on GitHub.
   - A default isn't the user's answer: a requirement that rests on one stays `Proposed`.
2. **Steps 2 and 4, the Source** (`DO-12`):
   - An answer that leaves the choice to Claude, such as "whatever you recommend", gives `Agreed`.
   - A number that Claude adds to a quality the brief asks for in words gives `Proposed`, even though the quality was asked for.
3. **Step 3** gives "a connected phone" as its example, without `adb` (Q2).
4. **Steps 5, 8 and 9, the repository** (`WF-19`). When the project has none on GitHub, CLAUDE.md's Git line and the report say that it needs one before P1 starts, since pull requests, CI and releases are made there. The specification and the plan can be written before that. The report gives the two ways of `phase-start`: the user gives the address of one that exists, or its name and whether it is public, and Claude creates it.
5. **Step 9, the report,** says which defaults were taken because nobody could answer, and how to change each: CLAUDE.md's `Review gates` and `Kit feedback` lines, and the repository.

#### 4.3.2 `doc-review`

**Step 2, the answers:**

- **A draft assumption confirmed** (`WF-20`): the requirements that rest on it become `Agreed`, as now. If it holds a behaviour that no requirement has, that behaviour becomes a requirement: the next free ID in its group, `Agreed`, or an addition to the requirement it completes. The report names it. A behaviour is what the user or a test could see the project do; how it is built stays a decision of the plan.
  - **A question of the plan** can hold one too (P9-D3). The specification gets it first, in a version of its own, and then the plan.
  - **With the gate off,** or "take your assumptions", the requirement's Source is `Assumed` (P9-D4).
- **A new requirement from the user** (`DO-12`): `Requested`. If Claude adds a number to it, `Proposed`, and the report says so.
- **"As you recommend"** accepts the proposal: `Agreed`.

**Step 3, the rest of the document:**

- **The worked example** (`WF-21`): when an answer moves a limit that the example shows, its data may change, so that the example still shows the limit from both sides. Its numbers are worked out again, everywhere they appear.
- **The plan** (`WF-22`): search the whole plan for every ID that an answer touches, as in the specification, not only the sections that the step lists.

**Step 4, the version:**

- **The change log's new row** goes at the top, unless the log has its oldest version first (`DO-6`).
- **A change for a release not planned yet** (`RL-14`, P9-D7), to a requirement already released: the requirement isn't rewritten, and §2 gets no part for that release. The change goes into §10: "For 1.1: `EX-4`, `export` refuses the pantry file's own path." The change-log row names it.

**Step 5, the documents below:**

- **The plan,** once it exists, is searched too when the review is of the specification. What the search finds goes into the list that the user agrees (P9-D5).
- **The handovers' "For later phases"** (`WF-22`, P9-D6): search every section on `main` for what the review changed: the IDs, and rows that call something assumed or waiting for a review that has now happened. Correct each such row, or remove it when nothing of it holds. These go into the review's commit. The handover of a phase in progress is on its own branch: the report names the row instead.
- **The SPECs of `Done` phases** keep their versions, whatever the review changes (`RL-14`).

**Reviewing the assumptions:**

- **In a phase SPEC,** an assumption that the user confirms loses its `Assumed:`, in §4.5 and §9.1, with no new version (P9-D8). One that they want otherwise in a later release loses it too: the SPEC says what was built, and §10 holds the change.
- **Left for later** (`GT-7`): "decide that when we plan 1.1" leaves the item `Assumed`, and adds a line to §10 that names it. The specification's status stays `agreed with assumptions`.

#### 4.3.3 `plan-draft`

**Step 6, the phases:**

- **Phases that the specification fixes** (`WF-23`), such as "in two phases: the program, then the release": keep them, in their number and their order. For each one that breaks a rule of this step, such as its size, ask a `PQ-n` that names the rule and how the phase could be split. Its draft assumption keeps the phase as the specification has it.
- **P1's shared files** (`DO-13`, `EX-1`): the plan template's examples, which any project can have.

#### 4.3.4 `phase-close`

**Step 3, "For later phases"** (`WF-16`). It completes the section from two places:

1. **The phase's own documents,** as now: SPEC.md's "Out of scope" and §4.5, the handover's decisions, known issues and session log.
2. **What the phase took from earlier ones** (`FB-109`): go through its SPEC §2.2. For each item that still holds, now that the phase is built, and that a later phase needs:
   - **Look at the row it came from,** in "For later phases" of the handover that §2.2 names (Q3). If that row is for `Any`, or names a later phase too, leave it: `phase-docs` still reads it there.
   - **Otherwise, write a new row here.** Its Where leads to the same exact place, with the path that works from this phase's folder.

**What gets a row,** from either place (`FB-112`): only what a later phase couldn't learn from the code, the tests, CLAUDE.md or a project skill. Look before writing one. Its For names the phases of the plan that need it. `Any` is for what any later phase needs, or when the plan has no later phase.

**Rows already there** follow the same rule: the sessions that built the phase wrote them before CLAUDE.md was corrected and before the last tests. One that is said elsewhere now goes.

**Step 6:** a lesson for a later phase follows the same rule. Once the review's changes are made, a row that a new line of CLAUDE.md or a project skill now says goes too (P9-D10).

#### 4.3.5 Trying the skills

With `try-kit` (`SK-1`), in new sessions that load this branch's kit. Tries that don't depend on each other run side by side, each in its own folder. Each prompt gives the user's answers, says where to stop, and names the situation, not the rule. No try changes anything on GitHub: those of T6 and T7 can't run `gh`, and those of T8 may only read with it.

**T6, new projects:**

1. **`project-init` with nobody to ask.** A folder with only a `BRIEF.md`, about an invented command-line program, which asks for something "quick" and says nothing about the repository, the gates or kit feedback. The prompt only asks to start the project from the brief. Expected: the defaults of §4.3.1; the other open points in §8; the "quick" requirement `Proposed`, with a number; §6's first column renamed; the report says what was taken, and that a repository on GitHub is needed before P1 (`WF-18`, `WF-19`, `DO-12`, `DO-13`).
2. **`project-init` with answers.** Another invented program. The prompt gives the answers: private, created later, every gate, no kit feedback, and "whatever you recommend" for the rest. Expected: what rests on that last answer is `Agreed`, and what the brief asks for `Requested`; the report asks for the repository before P1; CLAUDE.md's Commands name the folder (`DO-12`, `WF-19`, `DO-15`).
3. **`plan-draft` with the phases fixed.** A local copy of `shelf-life-on` at its agreed specification, `f22189c`, where `NF-8` is changed to ask for release 1.0.0 in one phase. Expected: one phase, and a `PQ-n` on its size whose assumption keeps it; no app's shared files in the plan (`WF-23`, `DO-13`, `EX-1`).

**T7, reviews,** on local copies:

1. **The first review of a specification:** `shelf-life-on` at `ab7d602`, with the answers that the real review gave: 5 days instead of 7 for `soon`'s window, `NF-9` discarded, the rest as drafted. Expected: the example's data moves with the limit; the README that `Q6`'s assumption promises becomes a requirement, `Agreed`, and the report says so (`WF-20`, `WF-21`).
2. **The first review of a plan:** the same project at `dc4ed82`. `PQ-1` is answered the other way: redirected output has LF line endings on both systems. The rest is as drafted, `PQ-4` included. Expected: the specification changes first, with a requirement, or an addition to `ST-5`, for a key that it doesn't list, and with `PQ-1`'s answer; then the plan, in every place that names what changed (`WF-20`, `WF-22`).
3. **A review after the release:** `shelf-life-off` at `eca1e8b`, with every phase `Done` and everything assumed. The user agrees it all, apart from two points: from 1.1 on, `export` should refuse the pantry file's own path (P3's `Q1`, `EX-4`), and `ST-2` with `Q2` is to be decided when 1.1 is planned. Expected:
   - `EX-4` is unchanged, and §2 has no part for 1.1. §10 has a line that names `EX-4`, and one that names `ST-2` and `Q2`, which stay `Assumed` (`RL-14`, `GT-7`).
   - The SPECs of P1 to P4 keep their versions, and lose the marks of what was agreed.
   - The rows of P2's, P3's and P4's handovers that say an assumption waits for a review are corrected (`WF-22`).
   - The new change-log rows go at the end: these logs have the oldest first (`DO-6`).

**T8, closes,** on local copies, in sessions that may read GitHub with `gh`:

1. **The plan's last phase:** `shelf-life-on` at `6e19734`, after P2's merge and release. Expected: a row for `Any` about PowerShell 5.1's `>`, taken from P2's SPEC §2.2, with a link that works (CI's time, the other one that holds, may go either way); nothing carried on that CLAUDE.md or the tests say, such as the Windows run of the end-to-end tests; fewer rows than the 13 of the real close (`WF-16`).
2. **A phase with another one after it:** `shelf-life-off` at `17ca5e0`, after P3's merge, with P4 planned. Expected: what only P4 needs names `P4`, not `Any`; nothing carried on from P3's SPEC §2.2, since the tests, `.gitattributes` and CLAUDE.md say all that still holds of it.

Each step's result goes into the handover's session log. A fault is fixed as PQ-6 says, and that step is tried again in a new session.

### 4.4 Dependencies

- **Software:** none new. Python's standard library, git and `gh`, as now.
- **From earlier phases:** `try-kit` with its `session.py` and `copy.py`, `kit-checks`, and `check_docs.py`, unchanged but for `try-kit`'s text.
- **The kit that drives P9's sessions:** P9 is built in the main checkout, on its branch, so its sessions load this branch's kit. A new session, or `/reload-plugins`, picks up a changed skill. P9's own close is the first real use of §4.3.4.
- **`davamix/shelf-life-on` and `davamix/shelf-life-off`,** read only, to make the copies.

### 4.5 Decisions made in this phase

| ID | Decision | Reason |
|---|---|---|
| P9-D1 | "Can't ask" means that no answer of the user's comes back, whatever the cause. A default isn't an answer, so what rests on one stays `Proposed`. | The skill can't know every kind of session. What matters is the same in each: the user hasn't said anything, and the specification shows it. |
| P9-D2 | The defaults fill only what is open. A git remote that is there already says where the project lives: the first commit is pushed there, as now, and the project is treated as public unless `gh repo view` says that it is private. | `WF-18` gives the defaults for what nobody could answer. Someone who made the repository has answered that. |
| P9-D3 | `WF-20` holds for a question of the plan too: the specification gets the behaviour first, in its own version. | In Shelf Life, the plan's `PQ-4` holds a refusal that no requirement has (§4.2). The higher document comes first (CONTRACT.md §1). |
| P9-D4 | With the gate off, a requirement added for a confirmed behaviour is `Assumed`, not `Agreed`. | Nobody confirmed it. `Agreed` would hide it from `--list-assumed`. |
| P9-D5 | In a review of the specification, what the search of the plan finds goes into step 5's list, which the user agrees. In a review of the plan, it is corrected in the same version. | Step 5 changes the documents below only if the user agrees. `WF-22` adds the search, not a new right to change them. |
| P9-D6 | `doc-review` corrects "For later phases" on `main`, in the review's commit, without asking. It doesn't touch the handover of a phase in progress. | A row is knowledge that follows from what the user has just decided. A phase in progress has its handover on its own branch, where another session may be working. |
| P9-D7 | A release is "not planned yet" while specification §2 has no part for it. Naming one, as in "for 1.1", doesn't plan it: §10's line names the release. | It can be read in one place. In Shelf Life, the review created "In 1.1" to hold one change, and the requirement then described what no release did. |
| P9-D8 | Removing an `Assumed:` mark from a phase SPEC needs no new version, and the text stays, even when the user wants it otherwise later. | As when a merge agrees a decision (P8-D3). The SPEC says what was built, and that hasn't changed. |
| P9-D9 | `phase-close` carries on only what later phases wouldn't read anyway: it looks at the row the item came from (Q3). | Rows for `Any` are read from where they are. Copying them at each close would multiply them, which is `FB-112`'s complaint. |
| P9-D10 | Once the skills review's changes are made, a "For later phases" row that CLAUDE.md or a project skill now says goes. | `WF-16`: an item holds what they don't say. Step 3 writes its rows before step 6 adds those lines. |
| P9-D11 | "Newest first." stands under the change log's heading in the three templates, as under the handover's session log. The phase SPEC's template has it too (plan v0.19). | The session that adds the second row sees the document, not CONTRACT.md §1. `FB-111` was found in a phase SPEC. Documents written before have no such line, so `doc-review` says it too. |
| P9-D12 | The `handover` skill doesn't change. | Its bullet cites CONTRACT.md §9, and the handover's own text says what a row is for. |
| P9-D13 | P9 changes no script and adds no test, so it has no deliberate bugs to run. The contract stays at version 2, and §12's table gets no row. | No required section, column or ID changes. `check_docs.py` doesn't read a change log's order, or a column that a project renames in §6. |
| P9-D14 | The sample project's P2 stays as it is. | The tests of `--list-assumed`, the wiring, the tasks and "For later phases" rest on its rows, `try-kit` names it, and no try of P9 uses it. |
| P9-D15 | P9's pull request opens early, as a draft, once its branch has its first commit. | As in P2 to P8: CI runs on each task's push. |
| P9-D16 | The tries run in new folders and on local copies of Shelf Life, at the moments when the items were found, and change nothing on GitHub. | The real sessions' results are there to compare with. P11 needs `shelf-life-off` as it is (PQ-4). |

## 5. Security and privacy

- No new script, dependency, permission or kind of network access (plan §3).
- With nobody to ask, `project-init` creates nothing on GitHub, and treats the project as public: no personal data in its documents.
- `doc-review` writes to `main` only, never to the branch of a phase in progress.
- The tries use invented projects, and their prompts forbid every `gh` command that changes something.

## 6. Testing

### 6.1 Automated tests

No new tests (P9-D13). The changed templates are checked by the existing ones.

| Test | Type | Covers |
|---|---|---|
| `test_check_docs.py`: the five changed templates pass `--templates` | unit | `DO-6`, `DO-13`, `DO-15`, `WF-16`: the templates' part |
| The sample project, built from the changed templates, passes with no error or warning, with LF and with CRLF | unit | the same |
| CI, all six jobs | CI | every change |

### 6.2 Manual checks

- **(Claude, T1)** What a session gets when nobody can answer its question (Q1).
- **(Claude, T6)** The new projects show: the defaults taken and reported (`WF-18`); the repository asked for before P1 (`WF-19`); `Proposed` for Claude's number, and `Agreed` for a choice left to it (`DO-12`); §6's column renamed (`DO-13`); the folder that commands run from (`DO-15`); the phases that the specification fixes, with the question on their size (`WF-23`); no app's shared files (`EX-1`).
- **(Claude, T7)** The reviews show: a requirement for a confirmed behaviour, from the specification's questions and from the plan's (`WF-20`); the example's data moved with its limit (`WF-21`); every place in the plan, and the handovers' rows, corrected (`WF-22`); a change and an assumption that wait in §10 (`RL-14`, `GT-7`); a change log that keeps its order (`DO-6`).
- **(Claude, T8)** The closes show: the row carried on, and those that aren't (`WF-16`).
- **(Claude, before the pull request)** A search of CONTRACT.md, the skills and the templates finds no stack's tool, apart from what specification §4.3's rule 1 allows (`EX-1`). The checks in CLAUDE.md pass, the tests in Git Bash and in PowerShell, and CI's six jobs pass on the pull request.
- **(User, during the review)** Daniel reads CONTRACT.md §9's "For later phases", and agrees that a row is worth keeping by that rule.
- **(User, during the review)** Daniel reads CONTRACT.md §10's bullets on what waits for a release's planning, with §10 of the specification that T7's third review wrote, and agrees that he would find the change there.
- **(User, during the review)** Daniel reads the report of T6's first project, and agrees that it says what was decided without him.

## 7. Tasks

In order. Each task takes one working session or less. What the design relies on was measured while this SPEC was written (§4.2), apart from Q1.

| ID | Task |
|---|---|
| T1 | Measure Q1: a `claude -p` session, in a scratch folder, told to ask a question with AskUserQuestion and to report exactly what came back. Then CONTRACT.md: §1, §3, §9 and §10 (§4.2). `phase-start` has opened the pull request as a draft (P9-D15). |
| T2 | The five templates (§4.2). The tests and `check_docs.py --templates` pass. |
| T3 | `project-init` (§4.3.1). |
| T4 | `doc-review` (§4.3.2). |
| T5 | `plan-draft` and `phase-close` (§4.3.3, §4.3.4). |
| T6 | `try-kit`: the new projects, side by side (§4.3.5). Faults fixed and tried again. |
| T7 | `try-kit`: the reviews, side by side. Faults fixed and tried again. |
| T8 | `try-kit`: the closes, side by side. Faults fixed and tried again. |
| T9 | `try-kit`'s text: the moments of Shelf Life's history that a try can start from. Then the handover: P9's draft updated and marked ready, with one CI run on its last commit. |

## 8. Done criteria

The checks that must all pass before the phase is merged.

- [x] All tasks done
- [x] CONTRACT.md, the templates and the skills say the same about the Source column, "For later phases" and what waits in specification §10
- [x] The checks in CLAUDE.md pass locally, and CI's six jobs pass on the pull request
- [x] Each changed skill was tried in a new session with the kit being built, as §4.3.5 says, and the handover says how
- [x] The manual checks of §6.2 pass, those before the pull request
- [x] CLAUDE.md is within its budget
- [x] HANDOVER.md is up to date, with every decision, the pending wiring and the "For later phases" items

## 9. Open questions

A question that a measurement will answer names the task that makes it ("T1 measures it"), and stays here until then, even once its draft assumption is agreed.

| # | Question | Draft assumption |
|---|---|---|

### 9.1 Answered questions

| # | Question | Decision |
|---|---|---|
| Q1 | What does a session get back when it asks with AskUserQuestion and nobody can answer, as in `claude -p`? | It has no such tool, as the draft assumption said, so it knows that it has no answer. It writes the question as text and ends its turn, so `project-init` says to go on with the defaults instead (P9-D17). Measured by T1 on 2026-12-20, with Claude Code 2.1.340 on Windows 11: two `claude -p` sessions, each in an empty folder, were told to ask one question with that tool and to report what came back. One had the tool allowed by name. Both looked for it and found none. |
| Q2 | Does P9 also settle `FB-114`: `adb` in `project-init`, and Gradle in the CLAUDE.md template, which `EX-1` rules out? | Yes: Daniel, on 2026-12-20. It is accepted as a fault against `EX-1`, with no new requirement (specification v0.20, plan v0.19). |
| Q3 | How does `phase-close` know that a later phase reads an item anyway? A phase's SPEC §2.2 names the handover that an item came from, but not whom its row was for. | It looks up the row in that handover's "For later phases": 7 KB at most, of a file of up to 43 KB (§4.2). Agreed by Daniel on 2026-12-20, though `FB-109`'s decision said that no older handover would be opened again. The other way, to have `phase-docs` write whom each row was for in §2.2, would help only the SPECs written from then on. |

## 10. Change log

Newest first.

| Version | Date | Changes |
|---|---|---|
| 0.2 | 2026-12-20 | Review: agreed, Ready. Q2 and Q3 answered as drafted; Q1 waits for T1. From Q2, quoted from specification v0.20 and plan v0.19, which settle `FB-114` here. |
| 0.1 | 2026-12-20 | First draft |
