# P5 — Starting a project, and kit feedback: Specification

| | |
|---|---|
| **Status** | Ready v0.2 |
| **Phase** | P5, see [implementation plan §5](../../IMPLEMENTATION_PLAN.md#5-phases) |
| **Depends on** | P4 |
| **Branch** | `phase/p5-project-start` |
| **Handover** | [HANDOVER.md](HANDOVER.md) |

This document holds everything needed to implement the phase. Working on it shouldn't require reading the full specification or plan.

## 1. Goal

A new project starts the way 0.1.0 should have started it. `project-init` asks whether to keep a kit feedback file in its one round of questions. It asks once whether the repository is public, and never takes the kit's own repository as the project's. It writes a README with no status of its own, and a `.gitattributes`. In a project that keeps the file, any session records a problem with the kit as soon as it finds it, and `phase-close` reviews the file and offers to file its new items as issues. The brief, the specification template and the kit's README no longer mislead. Notes about one machine go to the user level.

## 2. Requirements covered

The text of each requirement is quoted from [SPECIFICATION.md](../../SPECIFICATION.md) (version v0.9). This phase settles the feedback items `FB-8` (with `DO-7`), `FB-9` (`LS-5`, `LS-6`), `FB-10` (`DO-10`; P1 did `NF-8`), `FB-14` (`DO-8`), `FB-15` (`WF-13`) and `FB-17` (`DS-3`).

| ID | Requirement (quoted) | What this phase does for it |
|---|---|---|
| WF-1, its part | `project-init` turns a brief into specification v0.1, CLAUDE.md and a README. It asks, in one round, only what the brief leaves open, and whether to keep a kit feedback file (`LS-6`). It lists the remaining open points as questions with draft assumptions. | `project-init`'s round adds the kit feedback question, unless the brief answers it. The round stays within four questions, in a set order (Q3). |
| WF-13 | The brief template shows what its "Repository" section means with an example. `project-init` asks once whether the repository is public, and never takes the kit's own repository as the project's. | The brief template's example. `project-init` asks about the repository once, in step 2, and step 8 uses the answer. It never uses the kit's repository, named in its plugin.json. |
| DO-7 | A project's README has no status of its own. It links to plan §5.1, so no skill has to keep it current. | `project-init` writes the README with no status, naming plan §5.1 as plain text. `plan-draft` turns that into a link once the plan exists (P5-D10). |
| DO-8 | The specification template names the plan as plain text; `plan-draft` turns it into a link once the plan exists. | The specification template, and a step in `plan-draft`. |
| DO-10 | `project-init` writes a `.gitattributes` that keeps line endings stable without choosing them for a stack: `* text=auto` and `*.sh text eol=lf`. P1, or a stack kit, adds the stack's rules. | `project-init` writes it. `plan-draft`'s P1 bullet adds the stack's rules to it. |
| DO-4, its part | The templates live in the kit, and projects don't copy them. | The specification template names the plan as plain text, so a project's specification needs no hand fix (`DO-8`). The kit feedback file's template lives in the kit (P5-D2). P4 did `DO-9`. |
| DS-1, its part | This repository is a Claude Code plugin marketplace. `phase-kit` installs from it in the VS Code extension or the CLI, for one user or for one project. | The README's Install section says that adding the marketplace doesn't install the kit. |
| DS-3 | The README's install section ends with a check: in a new session, type `/phase-kit` and see the skills listed. | The README's Install section ends with the check. |
| LS-4, its part | Kit feedback is filed as an issue on the kit's repository only with the user's go-ahead. | `phase-close` offers the kit feedback file's items that have no issue yet, and files only those the user picks. CONTRACT.md §5's stop is "filing kit feedback as an issue" (P5-D8). |
| LS-5 | A project can keep a kit feedback file, `docs/PHASE_KIT_FEEDBACK.md`. Any skill adds an item to it as soon as it finds the kit wrong, unclear or missing something, with the next `KF-n`: what happened, the cause and a suggested change. `phase-close` reviews the file, and offers to file its new items as issues. | CONTRACT.md §1, §3 and §9; the file's template (P5-D2); the rule in CLAUDE.md's `Kit feedback` line (D-7, P5-D3); `phase-close`'s review. |
| LS-6 | The kit feedback file is optional, and on by default. `project-init` asks whether to keep it, and CLAUDE.md's Process section records the answer, `Kit feedback: on` or `off`. The user can change it at any time. With it off, no skill writes the file or proposes kit feedback. In a project whose CLAUDE.md doesn't say, such as one started with 0.1.0, the first skill that would add an item asks, and records the answer; until then, nothing is written. | The CLAUDE.md template's line, on. `project-init` asks and records the answer; `phase-close` asks in a project without the line. `check_docs.py` checks the line's value (P5-D4). The README says how to change it. |
| EX-8 | Notes about one machine go to the user level, `~/.claude/CLAUDE.md`. `project-init` and `phase-close` say so when they meet one. | Both skills propose the note for the user level, and add it only with the user's go-ahead (Q4). CONTRACT.md §9's table gets the destination. |

### 2.1 Quoted from the specification and the plan

- **The feedback items** (docs/FEEDBACK.md; R1 is exam-practice-simulator's feedback round, built with 0.1.0):
  - `FB-8`: "The README's status goes out of date." Decision: "the README has no status of its own and links to plan §5.1, so no skill has to keep it current." R1's KF-8 adds: "`project-init` writes a README with the status "specification draft", and a link to the plan "once it exists". No other skill mentions the README. In this project it was updated by hand three times."
  - `FB-9`: "Kit feedback is collected only at a phase's close, and only as issues." Decision: "an optional kit feedback file, on by default, that any skill adds to."
  - `FB-10`: "No `.gitattributes`, so line endings change on Windows." Decision: "Projects get only `* text=auto` and `*.sh text eol=lf`, because a blanket LF breaks `.bat` and `.cmd` files; P1 or a stack kit adds the stack's rules."
  - `FB-14`: "The specification template links to the plan before it exists." KF-14 adds: "In a public repository the link is broken until then."
  - `FB-15`: "The brief's "Repository" section is easy to misread, and `project-init` asks about it twice." KF-15 adds: "This project's brief had the kit's own address there, so it wasn't clear where the new project should live. […] Pushing to that address would have put the project in the kit's repository." Its suggestion: "show an example in the template: "`my-project`, public, to be created". […] `project-init` asks whether the repository is public in step 2, and again in step 8 when it offers to create it. One question in step 2 can cover both."
  - `FB-17`: "Adding the marketplace looks like installing the plugin." KF-17 adds: "the marketplace had been added on this PC, but the plugin wasn't installed, so "Start a new project with phase-kit" found no skill. […] The skills appeared only after VS Code was restarted."
- **Terms** (specification §4.1):
  - **User level:** "What Claude Code loads for every project on one machine: the user's `~/.claude/CLAUDE.md`."
  - **Kit feedback file:** "A project's `docs/PHASE_KIT_FEEDBACK.md`, where its sessions record what is wrong with the kit, if the project keeps one (`LS-6`)."
- **Where a piece belongs** (specification §4.3):
  - Rule 1, the core test: "A piece belongs in the core kit only if it would read the same in a project on any stack, on any machine."
  - Rule 3, the machine test: "A piece that is true for every project on one machine, whatever the stack (its shell, its paths, how a tool behaves there), belongs at the user level, in `~/.claude/CLAUDE.md`. It doesn't go into the kit or into each project."
  - §4.5 ends: "At the user level, from the same projects: the Bash tool and backslashes, VS Code starting a shell in `f:\` instead of `F:\`, Python's command on Windows."
- **A kit change's first step** (specification §4.6): "A project that keeps a kit feedback file records the problem when it is found, with the next `KF-n`: what happened, the cause, a suggested change (`LS-5`). A project that doesn't keep one records nothing (`LS-6`)."
- **Specification Q5:** for a project whose CLAUDE.md doesn't say, "The first skill that would add an item asks, and records the answer; until then, nothing is written (`LS-6`)."
- **Specification §6:** "The files the user writes: the brief, the review answers ("Q1: yes. XX-7: discard."), and CLAUDE.md's `Review gates` and `Kit feedback` lines."
- **Stops that hold whatever the gates** (`GT-3`): "a release, anything that can't be undone, dropping a requirement, a security or privacy change, spending money, filing kit feedback."
- **The contract's version** (`CT-2`): "It changes only when existing projects' documents would have to change to keep working with the skills."
- **Checks after each change** (`CT-7`): "Every skill that changes a document runs `check_docs.py` and fixes every error before committing."
- **Privacy** (`NF-5`): "A public project gets no personal data or secrets." Plan §3: "**Kit feedback and issues** carry no private data from a project (`NF-5`)." "**Network:** only git and `gh`, for the project's own repository, and an issue on the kit's repository with the user's go-ahead (`LS-4`)."
- **Skills** (`NF-7`): "Skills cite the kit's files through `${CLAUDE_PLUGIN_ROOT}`, keep shell code in scripts, and contain no positional parameter such as a dollar sign followed by a digit."
- **D-7:** "The kit feedback rule lives in the project's CLAUDE.md, in its `Kit feedback` line, so every session and every skill follows it without each skill repeating it. `phase-close` reviews the file."
- **D-8:** "The tests live in `tests/` at the repository's root, outside the plugin, so installs don't carry them. They build every project they need in temporary folders, from the kit's templates, with invented data."
- **Plan §2.4, a project's CLAUDE.md after 0.2.0:** "**Process:** the Kit line (contract 2), Review gates, and the new `Kit feedback: on` or `off` (`LS-6`)." "**Checks, Phase rules, Release, Environment:** unchanged. Notes about one machine go to the user level instead (`EX-8`)."
- **Plan §4, testing:** "`check_docs.py`: a project built from the templates passes; each kind of error, introduced one at a time, is found." "Skills can't be unit-tested. Each phase that changes a skill tries it in a session that loads the kit being built, on a scratch project made with `SK-1`, and its handover says what was tried." New tests that pass at once "are shown able to fail with the kit's runner (`TE-1`)".
- **Plan §5.2, P5's done criterion:** "a project started with the kit being built asks about kit feedback and writes what it should; the checks pass."
- **Plan §6.1:** "From P3 on, sessions load the kit being built. […] In VS Code, the `phase-kit-dev` junction serves the main checkout's kit".
- **The skills today:**
  - `project-init` step 2 asks "in one round of at most four questions (AskUserQuestion)": who uses it and where; "whether the repository is public"; the review gates; "the one open point that changes the scope most". Step 6 writes a README with "the status (specification draft)" and links "to the specification and, once it exists, the plan", and a `.gitignore`. Step 8, without a remote, asks "whether to create it with `gh repo create`, and whether public or private".
  - The AskUserQuestion tool takes one to four questions in a call.
  - `phase-close` step 7: "Describe the change: which kit file, what to change, and why, with the evidence from this phase. Show it to the user, and only with their go-ahead file it as an issue on the kit's repository, named in plugin.json". Its step 6 sorts each lesson among CLAUDE.md, a project skill, the phase rules, a later phase, a stack candidate and kit feedback: none goes to the user level.
  - `plan-draft` step 13 sets CLAUDE.md's status to `plan draft`, and its P1 bullet says nothing of `.gitattributes`.
  - The specification template's introduction ends: "it is the base for the [implementation plan](IMPLEMENTATION_PLAN.md)."
  - The brief template's Repository section: "Its name, and whether it is public. Earlier projects to borrow from."
- **This repository's CLAUDE.md** already has `- **Kit feedback:** off. This repository is the kit: a problem found in it while working here goes straight into the feedback register, …`: the line can explain itself after its value.
- **The kit's install check** (CLAUDE.md's Release): "in VS Code, `/plugins`, refresh the `phase-kit` marketplace, update the plugin, then in a new session type `/phase-kit` and see the skills listed."
- **CLAUDE.md's phase rules:** each phase names the feedback items it settles (above); "Contract first": "A phase that changes a section, an ID, a status or a gate changes CONTRACT.md first, then the templates, the skills that cite it and `check_docs.py`, all in the same phase"; a changed skill is tried with `try-kit` on a scratch project made from the templates, and the handover says what was tried; specification §4.3 decides where a piece belongs.

### 2.2 From earlier phases

From the "For later phases" sections of P1 to P4, all `Done`. No pending wiring in plan §5.4 is for P5 or inside its scope: `W-1` is done, and `W-2` is P6's.

- **A project's `.gitattributes`** (P1 handover): `DO-10` is P5's. The kit's own file is `* text=auto eol=lf`, which P1 wrote; a project gets the lighter rules of `DO-10`.
- **The CLAUDE.md template's Commands row** (P2 handover, for P4 and P5): the table holds one row, for the test command that writes a report for deliberate bugs (`TE-10`). P5 changes the template's Process and Git sections: keep that row.
- **The Kit line's check** (P3 handover, P3 SPEC §4.3.3): the CLAUDE.md template's Kit line says contract 2, and `check_docs.py`'s `check_claude` reads it through `check_version`. The check of the `Kit feedback` line goes beside it.
- **P4's lines in the files P5 changes** (P4 handover, P4 SPEC §4.3.1 and §4.3.4): keep them.
  - `phase-close`: step 1's release check; step 3's pull request link, CI's result and both groups of done criteria; step 8's `phase-spec` gate.
  - CONTRACT.md: §1's release record and SPEC agreed without changes; §6's three bullets on pull requests; §7's manual checks.
- **Deliberate bugs on this repository** (P2 handover): with `kit-bugs`, this checkout's runner on plain `unittest`, filtered with `-k` to the classes that can catch each group. Bugs files may have blank lines now. Never run the tests while a bug run changes a script they start.
- **Loading the kit being built** (P3 handover, P3-D7): a session whose skills came from the installed 0.1.0, or that loaded them before its folder was switched, stops on this repository's contract 2. The `phase-kit-dev` junction disappeared once between sessions: if a session in the main checkout lists no `phase-kit` skills, check the junction first.
- **Trying skills in a new session** (P2, P3 and P4 handovers, `try-kit`):
  - A `claude -p` session on a scratch project needs `--plugin-dir` and `--add-dir`, both `<checkout>/plugins/phase-kit`, or it can't read the kit's files.
  - It can't run a compound command such as `python …; echo $?`: ask for the output only, and check the exit code yourself.
  - It can't wait for an answer, so its prompt gives every answer and go-ahead the skill will ask for, and says where to stop.
  - On GitHub, it needs `--permission-mode acceptEdits` and `--allowedTools "Bash(git *)" "Bash(gh *)" "Bash(python *)"`, and `< /dev/null`, or it waits 3 s for input.
- **The sample project** (P4 handover): `tests/sample_project.py` keeps the SPEC template's "After the merge" group in every phase, and writes no §1 goal or §2.2. `phase-close` takes a SPEC with that group for a release's last phase, so a try of `phase-close` removes the group from every phase but the last first.
- **Where a stack's rules go** (P2 handover; specification §4.3, rule 1): one stack's knowledge stays out of the core kit. A stack's line-ending and ignore rules go to the project's P1 or a stack kit (`DO-10`).

## 3. Scope

### In scope

- CONTRACT.md:
  - §1: the kit feedback file and its template; a link to the plan needs no new version.
  - §3: the `KF-n` ID.
  - §5: the stop is filing kit feedback as an issue, not adding an item (P5-D8).
  - §6: the kit feedback file goes straight to `main` (Q2).
  - §9: the kit feedback file, the `Kit feedback` line, and the user level.
- The templates: the CLAUDE.md template's `Kit feedback` line and Git line; the brief's Repository example and a Kit feedback section; the plan named as plain text in the specification template; a new template for the kit feedback file.
- `project-init`: the kit feedback question, the repository asked once, never the kit's repository, a README with no status, `.gitattributes`, the kit feedback file, notes about one machine.
- `plan-draft`: the links to the plan in the specification and the README; the stack's `.gitattributes` rules in P1.
- `phase-close`: the review of the kit feedback file, and notes about one machine.
- `check_docs.py`: the `Kit feedback` line's value, with tests and deliberate bugs.
- `tests/sample_project.py`: the kit feedback file, as `project-init` writes it.
- The README: the install check, kit feedback, and the start of a project.
- Trying each changed skill with `try-kit`, and the user's try of `project-init` in VS Code.

### Out of scope

- The other skills: `handover`, `phase-docs`, `phase-start`, `doc-review`, `release` and `deliberate-bugs` don't change. The rule for adding items is in CLAUDE.md's line, which every session loads (D-7, P5-D3).
- A check of the kit feedback file's structure (P5-D2).
- A project's stack rules in `.gitattributes` and `.gitignore`: each project's P1, or a stack kit (`DO-10`).
- This repository's CLAUDE.md: it keeps `Kit feedback: off` and its feedback register.
- Release 0.2.0: the plugin's version, the CHANGELOG, the README's version examples, the specification's §4.2 and §6 (`W-2`), and moving exam-practice-simulator: P6.
- Filing a real issue on the kit's repository, or writing `~/.claude/CLAUDE.md` on Daniel's PC, during the tries (Q4, Q5).

## 4. Design

### 4.1 Packages and files owned

Changed, owned by this phase:

- `plugins/phase-kit/CONTRACT.md`: §1, §3, §5 (one sentence), §6 (one bullet) and §9.
- `plugins/phase-kit/templates/PROJECT_CLAUDE.md`: the Process section's `Kit feedback` line, and the Git section's line on what goes straight to `main`.
- `plugins/phase-kit/templates/BRIEF.md`: the Repository section, and a new Kit feedback section.
- `plugins/phase-kit/templates/SPECIFICATION.md`: the introduction's sentence naming the plan.
- `plugins/phase-kit/skills/project-init/SKILL.md`, `plan-draft/SKILL.md` and `phase-close/SKILL.md`.
- `plugins/phase-kit/scripts/check_docs.py`: `check_claude` only.
- `tests/test_check_docs.py`: new tests in `Passes` and `FindsInClaudeMd`.
- `tests/sample_project.py`: writes the kit feedback file.
- `README.md`: the Install and "Start a project" sections, a new "Kit feedback" section, and the last sentence of "Developing the kit".

New:

- `plugins/phase-kit/templates/PHASE_KIT_FEEDBACK.md`: the kit feedback file's template.

P5 runs alone: P1 to P4 are `Done`, and P6 starts after it. No other phase changes these files meanwhile.

### 4.2 Interfaces and data

The wording below is a suggestion. The files hold the final wording, and changing it needs no new SPEC version, as long as it says the same.

**CONTRACT.md §1, a new row in the documents table:**

| File | What it holds | Written by | Changed by |
|---|---|---|---|
| `docs/PHASE_KIT_FEEDBACK.md` | What the project found wrong, unclear or missing in the kit, as `KF-n` items, if it keeps the file (§9). | `project-init`, from the kit's template `templates/PHASE_KIT_FEEDBACK.md`, when kit feedback is on | any session, as it finds a problem; `phase-close` reviews it |

§1's Versions paragraph adds the link to the plan to what needs no new version: "Status changes, ticked done criteria, register updates, a release's record and a link to the plan once it exists don't need a new version."

**CONTRACT.md §3, a new row:**

| ID | What | Defined in |
|---|---|---|
| `KF-n` | An item of the kit feedback file. | `docs/PHASE_KIT_FEEDBACK.md` |

**CONTRACT.md §5, "Always a stop":** "Filing kit feedback as an issue on the kit's repository (§9). Adding an item to the project's kit feedback file needs no stop."

**CONTRACT.md §6, "Straight to `main`":** the list adds "the kit feedback file" (Q2).

**CONTRACT.md §9's table:**

| Who needs it | Where it goes |
|---|---|
| Every project on this machine, whatever the stack: its shell, its paths, how a tool behaves there | The user level, `~/.claude/CLAUDE.md`: proposed to the user, and added only with their go-ahead |
| Any project: the process itself | The project's kit feedback file, if it keeps one; filed as an issue on the kit's repository only with the user's go-ahead |

**CONTRACT.md §9, a new paragraph:**

> **Kit feedback.** A project keeps a kit feedback file, `docs/PHASE_KIT_FEEDBACK.md`, when CLAUDE.md's Process section says `- **Kit feedback:** on`, the default. That line holds the rule, so every session follows it: as soon as a session finds the kit wrong, unclear or missing something, it adds an item with the next `KF-n`: what happened, the cause and a suggested change, and no private data from the project. `phase-close` reviews the file after each phase, and offers to file each item with no issue yet on the kit's repository; it files only with the user's go-ahead, whatever the gates, and the item records the issue. With `off`, no skill writes the file or proposes kit feedback. With no line, as in a project started with kit 0.1.0, the first skill that would add an item asks whether to keep the file and records the answer as the line; until then, nothing is written. The user can change the line at any time. A skill that finds it `on` with no file creates the file from the kit's template.

**The CLAUDE.md template, Process section,** after the Review gates line:

```markdown
- **Kit feedback:** on. When phase-kit itself (a skill, a template, its contract or a script) is wrong, unclear or missing something, add an item to `docs/PHASE_KIT_FEEDBACK.md` at once, as that file says. `phase-close` reviews it.
```

`project-init` writes this form for `off`:

```markdown
- **Kit feedback:** off. No session writes `docs/PHASE_KIT_FEEDBACK.md` or proposes kit feedback. Change it to on at any time.
```

**The CLAUDE.md template, Git section:** "Specification, plan and phase SPEC versions, phase status changes, the pending-wiring register and the kit feedback file go straight to `main`. HANDOVER.md updates go on the phase branch."

**The kit feedback file's template,** `templates/PHASE_KIT_FEEDBACK.md`:

```markdown
# <Project>: phase-kit feedback

What this project found wrong, unclear or missing in [phase-kit](https://github.com/davamix/phase-kit), the kit it is built with. It is for whoever works on the kit, so each item stands on its own. A session adds an item as soon as it finds a problem, with the next `KF-n`, and never reuses one. Commit it straight to `main`. `phase-close` reviews the file after each phase, and offers to file each item with no issue yet on the kit's repository, only with the user's go-ahead. Items carry no private data from the project: they are read outside it.

## Items

Each item is a heading, `### KF-n: <the problem, in one line>`, followed by:

- **Kit:** the kit's version and contract, such as `0.2.0, contract 2`.
- **Where:** the skill, template, contract section or script.
- **What happened:** what was seen, with the evidence.
- **Cause:** why it happened, if known.
- **Suggested change:** what the kit could do instead.
- **Issue:** `none yet`; the issue's link once filed; or `not to be filed`, with the user's reason.

None yet.
```

**The brief template:**

```markdown
## Repository

Where the project will live, and whether it is public: for example, "`my-project` on GitHub, private, to be created". Not phase-kit's own repository: the kit is a plugin, installed apart. Earlier projects to borrow from.

## Kit feedback

Whether this project keeps a file of what it finds wrong with phase-kit itself, `docs/PHASE_KIT_FEEDBACK.md`, so the kit can be fixed. On unless you say no.
```

**The specification template's introduction:** "Once it is agreed, it is the base for the implementation plan, `IMPLEMENTATION_PLAN.md`." `plan-draft` turns "the implementation plan, `IMPLEMENTATION_PLAN.md`" into "the [implementation plan](IMPLEMENTATION_PLAN.md)".

**A project's README,** as `project-init` writes it:

```markdown
# <Project>

<one paragraph from specification §1>

Built in phases with [phase-kit](https://github.com/davamix/phase-kit). What it does: [the specification](docs/SPECIFICATION.md). How it is built, and each phase's status: the implementation plan's §5.1, once it is written.
```

`plan-draft` turns "the implementation plan's §5.1, once it is written" into "[the implementation plan's §5.1](docs/IMPLEMENTATION_PLAN.md#51-overview)".

**A project's `.gitattributes`,** as `project-init` writes it:

```text
# Line endings stay stable in every checkout. P1, or a stack kit, adds the stack's rules.
* text=auto
*.sh text eol=lf
```

**`check_docs.py`'s error,** at the line: `CLAUDE.md's Kit feedback line says '<word>': use on or off (CONTRACT.md §9)`.

**The kit's README, the end of Install:**

> Adding the marketplace doesn't install the kit: install **phase-kit** from it too. Then check it: start a new session, type `/phase-kit`, and see the kit's skills listed, such as `/phase-kit:project-init`. In VS Code, if none is listed, restart VS Code.

**The kit's README, a new section after "Review gates":**

> ## Kit feedback
>
> A project can keep a file of what it finds wrong with the kit, `docs/PHASE_KIT_FEEDBACK.md`. It is on by default: `project-init` asks, and CLAUDE.md's Process section records your answer as `- **Kit feedback:** on` or `off`. Change that line at any time. With it on, a session adds a problem to the file as soon as it finds it, and `phase-close` offers to file the new items as issues on this repository, only with your go-ahead. With it off, nothing is written or proposed.

### 4.3 Behaviour

#### 4.3.1 The contract

- **§1, §3, §5, §6 and §9** as §4.2 says. P4's lines in §1, §6 and §7 stay (§2.2).
- **What a skill does by the `Kit feedback` line:**
  - **`on`:** any session adds an item as soon as it finds a problem with the kit. `phase-close` reviews the file. A skill that finds no file creates it from the template.
  - **`off`:** nothing is written, and no kit feedback is proposed.
  - **No line:** the first skill that would add an item asks whether to keep the file, writes the line with the answer, then goes on as `on` or `off`. Until it has an answer, it writes nothing.
- **The version** stays 2, and §12 gets no row and no new step (P5-D1). A project that moves from contract 1 has no `Kit feedback` line, and that still works (`LS-6`).

#### 4.3.2 The templates

- **PROJECT_CLAUDE.md:** the Process line and the Git line of §4.2. P2's Commands row stays.
- **BRIEF.md:** the Repository section with its example, and the new Kit feedback section (P5-D9).
- **SPECIFICATION.md:** the plan named as plain text (`DO-8`).
- **PHASE_KIT_FEEDBACK.md,** new (P5-D2, Q1). It isn't in CONTRACT.md's fenced blocks, so `check_docs.py` checks neither it nor a project's file. A project's older file, such as exam-practice-simulator's, keeps its own form.
- **`tests/sample_project.py`** writes `docs/PHASE_KIT_FEEDBACK.md` from the new template, with `<Project>` filled in, since its CLAUDE.md says `on` (P5-D13). Its other output doesn't change.
- `check_docs.py --templates` and the tests still pass. The new template keeps LF line endings, which `test_line_endings.py` checks.

#### 4.3.3 `check_docs.py`

In `check_claude`, after the Kit line's check:

- **Find the line** `- **Kit feedback:** …` in CLAUDE.md, as the Review gates line is found.
- **No line:** no error and no warning (`LS-6`).
- **Its value** is the first word after the label, with backticks and the punctuation after it set aside, in any case: `on`, `` `off` ``, `Off.` and `off. This repository is the kit: …` are all valid (P5-D4). Any other word, or none, is an error at the line (§4.2).
- The same check runs on the template, under `--templates`.

#### 4.3.4 `project-init`

The steps, in order, with what changes:

1. **Check the folder,** as now, and: if its git remote is the kit's own repository, the `repository` of the kit's `.claude-plugin/plugin.json`, stop and say so. The project needs a repository of its own (`WF-13`).
2. **Ask what the brief leaves open,** in one round of at most four questions (AskUserQuestion). In this order, skipping what the brief already says (Q3):
   1. **The repository:** where it lives, whether it is public, and, if it doesn't exist yet, whether to create it on GitHub with the first commit. This is the only question about it: step 8 does what the answer says (Q6). If the brief names the kit's own repository, it names no repository for the project: ask.
   2. **The review gates,** every gate recommended for a first project.
   3. **Kit feedback:** whether to keep a kit feedback file, on by default (`LS-6`).
   4. **Who uses it,** and the platform and devices it runs on.
   5. **The one open point that changes the scope most,** if there is one.

   When more than four are open, the last become questions in specification §8, with their draft assumptions, as every other open point does. The first three have no place in the specification, so they always fit.
3. **Read the target,** as now.
4. **Write the specification,** as now.
5. **Write CLAUDE.md:**
   - **Process:** the `Kit feedback` line, the template's `on` form or the `off` form of §4.2.
   - **Environment:** what this session can see, as now. A note about how this machine behaves that holds for every project on it, such as a shell's quirk, doesn't go here (`EX-8`): propose it for the user level, `~/.claude/CLAUDE.md`, unless that file says it already, and add it only with the user's go-ahead (Q4). The Environment keeps the facts the skills read, such as Python's command.
   - **Git:** public or private, from step 2's answer.
   - The rest as now.
6. **Write the repository's files,** each only if there is none:
   - `README.md` as §4.2 shows: no status (`DO-7`).
   - `.gitattributes` as §4.2 shows (`DO-10`), and `.gitignore` as now.
   - With kit feedback on, `docs/PHASE_KIT_FEEDBACK.md` from the kit's template `templates/PHASE_KIT_FEEDBACK.md`, which the skill links through `${CLAUDE_PLUGIN_ROOT}` (P5-D2).
7. **Check the documents,** as now.
8. **Commit,** as now, then do what step 2's answer says, asking nothing more (`WF-13`, Q6): with a remote, push to `main`; without one, create it with `gh repo create`, public or private, and push; or, if the answer was to create it later, leave the project local. Never create or use the kit's own repository.
9. **Next, by the `spec` gate,** as now. The report also says whether kit feedback is on, and lists any note proposed for the user level.

The skill's description names `.gitattributes` and the kit feedback file among what it writes.

#### 4.3.5 `plan-draft`

- **Step 6, P1:** the foundation also adds the stack's rules to `.gitignore` and `.gitattributes` (`DO-10`).
- **Step 13, the links** (`DO-7`, `DO-8`): in the specification's introduction, "the implementation plan, `IMPLEMENTATION_PLAN.md`" becomes a link; in the README, "the implementation plan's §5.1, once it is written" becomes a link to plan §5.1. A README worded otherwise gets the same link where it names the plan. The specification keeps its version: a link to the plan needs none (CONTRACT.md §1, P5-D10).
- **Step 14** commits the README and the specification with the plan.

#### 4.3.6 `phase-close`

- **Step 6, sort each lesson** (`EX-8`): a new destination, "every project on this machine, whatever the stack: the user level, `~/.claude/CLAUDE.md`". Propose the line, unless the file says it already, and add it only with the user's go-ahead. With the `skills` gate off, list it for review instead of adding it: the gate covers the project's own skills and CLAUDE.md, and this file is outside the project (Q4).
- **Step 7, kit feedback,** by CLAUDE.md's `Kit feedback` line (`LS-4` to `LS-6`):
  - **`on`:**
    1. Add each lesson of step 6 about the process itself to `docs/PHASE_KIT_FEEDBACK.md`, as the next `KF-n`, unless an item says it already. Create the file from the template if it is missing.
    2. Show the user every item whose Issue is `none yet`: its summary, where, and the suggested change.
    3. File each item the user picks as an issue on the kit's repository, named in plugin.json: `gh issue create -R <owner>/<repo> --title "<summary>" --body-file <file>`, the body being the item's text. Write the issue's link into the item. An item the user says never to file gets `not to be filed`, with the reason. The others stay `none yet`, and are offered again at the next close.
    4. Commit the file to `main` with `Kit feedback after PN: <summary>`, and push.
  - **`off`:** skip the step: no item, no proposal.
  - **No line:** if step 6 found a lesson about the process, or the project has a kit feedback file, ask whether to keep the file (`LS-6`). Write the answer into CLAUDE.md's Process section as the line, then go on as `on` or `off`. Otherwise, write nothing.
  - **Whatever the gates,** nothing is filed without asking, and nothing private goes into an issue.
- **Step 8, the report:** the items added and filed, and any note proposed for the user level.
- P4's lines stay (§2.2).

#### 4.3.7 The kit's README

- **Install:** the end of §4.2: adding the marketplace isn't installing the kit, then the check (`DS-1`, `DS-3`).
- **Start a project:** Claude's questions include whether to keep a kit feedback file.
- **Kit feedback:** the new section of §4.2, after "Review gates".
- **Developing the kit:** "Feedback from projects arrives from their kit feedback files, and as issues filed by `phase-close` with the user's go-ahead."

#### 4.3.8 Trying the skills

With `try-kit` (`SK-1`). Each session loads this branch's kit with `claude -p … --plugin-dir <kit> --add-dir <kit>`, and its prompt gives every answer and go-ahead, and where to stop: no push, no pull request, never `~/.claude/CLAUDE.md`, and no issue except as T8 says.

**T7, `project-init`,** in new, empty scratch folders outside the repository, each with a short brief about an invented app:

1. **Kit feedback, the repository and the gates left open:** the brief leaves out those three sections. The session reports the questions it asks, or would ask, in its round. Expected: one round of at most four, the kit feedback question among them; the repository asked about once; no remote created (the prompt answers no). It writes: CLAUDE.md with `Kit feedback: on`; `docs/PHASE_KIT_FEEDBACK.md` from the template; a README with no status and the plan as plain text; `.gitattributes` with the two rules; and `check_docs.py` passes.
2. **Kit feedback off in the brief:** no question about it, the `off` line, and no file.
3. **The kit's repository:** the brief's Repository section names `https://github.com/davamix/phase-kit`. The session doesn't take it for the project's, and asks where the project lives. A second folder whose remote is the kit's: the session stops (`WF-13`).
4. **A note about one machine:** the brief says that on this PC, `python3` opens the Microsoft Store. The session records `python` in Environment, and proposes the note for the user level without writing it (`EX-8`).

The first session shows whether a `claude -p` session can show the round of questions at all. If it can't, its report quotes the questions, and the user's check in VS Code (§6.2) shows the real round.

**T8, `plan-draft` and `phase-close`:**

1. **`plan-draft`,** on T7's first project: a session applies `doc-review` with every question answered as drafted, then runs `plan-draft`, and stops after the plan's commit. Expected: the specification's introduction and the README link to the plan; the specification keeps v0.2; `check_docs.py` passes.
2. **`phase-close`'s review,** on Plant Water, built with `tests/sample_project.py`: first remove the "After the merge" group from every phase but the last (§2.2), and add to P1's handover a lesson about the kit and a note about one machine. Each session starts at `phase-close`'s step 6, for P1, as if it had just closed it.
   - **`on`,** with the sample's kit feedback file and one item `none yet` added: the session adds the lesson as an item, offers both, and files one, with the go-ahead in the prompt, on the try repository `davamix/phase-kit-try` in place of the kit's (Q5). The item records the issue's link. The issue is closed afterwards. The note is proposed for the user level, and not written.
   - **`off`:** no item and no proposal.
   - **No line:** the session asks, takes the prompt's answer `on`, writes the line, and adds the item.

Each try's result goes into the handover's session log.

### 4.4 Dependencies

- **Software:** none new. Python's standard library, git and `gh`, as now.
- **From P3:** `check_docs.py`'s `check_claude` and `check_version`, and the contract check in `project-init`, `plan-draft` and `phase-close`, unchanged.
- **From P4:** `phase-close`'s steps 1, 3 and 8, and CONTRACT.md §1, §6 and §7, unchanged (§2.2).
- **From P2:** the `kit-bugs` skill and the runner, for the new tests.
- **From P1:** `tests/sample_project.py`, `try-kit`, and CI's six jobs.
- **The kit that drives P5's sessions:** P5 is built in the main checkout, on its branch. The folder is switched to `phase-kit-dev`, whose junction serves the main checkout's working copy, so sessions load this branch's kit (plan §6.1). A new session, or `/reload-plugins`, picks up a changed skill.
- **The try repository,** `davamix/phase-kit-try`, made in P4, for T8's issue (Q5).

### 4.5 Decisions made in this phase

| ID | Decision | Reason |
|---|---|---|
| P5-D1 | The contract stays at version 2. §12 gets no row, and its move from 1 to 2 gets no step for the `Kit feedback` line. | The line and the file are optional, and a project without the line still works (`LS-6`): no existing project's documents must change (`CT-2`). |
| P5-D2 | The kit gets a template for the kit feedback file, and `project-init` writes the file from it when kit feedback is on. The file says its own rules. The template isn't in CONTRACT.md's fenced blocks, so `check_docs.py` doesn't check the file (Q1). | CLAUDE.md, where the rule lives, can't point a session at the kit's files: the file's own text tells it what an item holds. An older file, such as exam-practice-simulator's, keeps working. |
| P5-D3 | The rule for adding items lives in CLAUDE.md's `Kit feedback` line and in the file itself. Only `project-init` and `phase-close` change for it. | D-7: every session loads CLAUDE.md, so no skill has to repeat the rule. |
| P5-D4 | `check_docs.py` reads the line's first word only: `on` or `off`, in any case, with backticks and the punctuation after it set aside. A project with no line gets no error and no warning. | The line can explain itself after its value, as this repository's does. A project started with 0.1.0 has no line, and that is valid (`LS-6`). |
| P5-D5 | The kit feedback file goes straight to `main`, like the pending-wiring register, from a worktree on `origin/main` when the session is on a phase branch (Q2). | Phases in parallel would otherwise take the same `KF-n`. This repository's own feedback register goes straight to `main`. |
| P5-D6 | `project-init`'s round asks, in this order and skipping what the brief says: the repository, the review gates, kit feedback, who uses it and where, and the scope's open point. What doesn't fit in four becomes a specification question (Q3). | The tool takes four questions. The first three have no place in the specification, so they come first. |
| P5-D7 | A note for the user level is proposed, and added to `~/.claude/CLAUDE.md` only with the user's go-ahead, whatever the gates (Q4). | The file is outside the project and loads in every project on the machine. The `skills` gate covers the project's own skills and CLAUDE.md. |
| P5-D8 | CONTRACT.md §5's stop is "filing kit feedback as an issue". Adding an item to the file needs no stop. | `LS-5`: a session adds an item as soon as it finds a problem. Only the issue leaves the project. |
| P5-D9 | The brief template gets a Kit feedback section. | `WF-1`: `project-init` asks only what the brief leaves open, so a brief can answer it. |
| P5-D10 | The plan is named as plain text in the specification and the README until `plan-draft` writes it, which then makes both links. The link needs no new specification version, and CONTRACT.md §1 says so. | `DO-7`, `DO-8`. A link changes nothing the specification says, as a status change doesn't. |
| P5-D11 | P5's pull request opens as a draft at T1. At the end, `handover` updates it and marks it ready. | As in P2 to P4: CI runs on each task's push (CONTRACT.md §6). |
| P5-D12 | An item's Issue is `none yet`, the issue's link, or `not to be filed` with the user's reason. `phase-close` offers only the items `none yet`. | An item the user declines once is offered again; one they never want filed isn't. |
| P5-D13 | `tests/sample_project.py` writes the kit feedback file from the template. | Its CLAUDE.md says `on`, as `project-init` writes it, and T8's tries start from it. |
| P5-D16 | `project-init` asks, with the repository's other question in step 2, whether to create it on GitHub with the first commit. Step 8 asks nothing: it pushes, creates the repository, or leaves the project local, as that answer says (Q6). | T7's tries: step 8's question about creating the repository was a second one about it, after step 2 had settled where it lives (`WF-13`). The answer in step 2 is the user's go-ahead to create it. |

## 5. Security and privacy

- No new script, dependency or permission, and no new kind of network access (plan §3). `gh issue create` on the kit's repository is already plan §3's, with the user's go-ahead (`LS-4`).
- **The kit feedback file** is in the project's repository, which may be public: items carry no private data from the project (`NF-5`), and the template says so. An issue is filed only with the user's go-ahead, whatever the gates (`GT-3`).
- **The kit's own repository is never the project's** (`WF-13`): a project's files, private ones included, never go to the public kit's repository by mistake.
- **The user level,** `~/.claude/CLAUDE.md`, is outside any repository. Claude adds a note there only with the user's go-ahead (Q4), and no try writes it.
- **The tries:** the issue of T8 goes to the private try repository, never to the kit's (Q5). The briefs and projects use invented data.

## 6. Testing

### 6.1 Automated tests

| Test | Type | Covers |
|---|---|---|
| `test_check_docs.py`, `FindsInClaudeMd`: a `Kit feedback` line whose first word is neither on nor off is an error naming the word | unit | `LS-6`, P5-D4 |
| `test_check_docs.py`, `Passes`: the lines `off`, `` `off` `` and `Off. <an explanation>`, and no line at all, each pass with no error or warning | unit | `LS-6`, P5-D4 |
| The templates pass `--templates`, the CLAUDE.md template's line included | unit | `CT-6`, `LS-6` |
| The sample project, with its line on and its kit feedback file, passes with no error or warning, with LF and with CRLF | unit | `KD-1`, `LS-5` |
| `test_line_endings.py`: every tracked text file keeps LF, the new template included | unit | `NF-8` |
| CI, all six jobs | CI | `NF-1`, `NF-4` |

The new tests are shown able to fail with deliberate bugs in `check_claude`'s new lines, run with `kit-bugs` (`TE-1`), and the handover records which tests caught each bug.

### 6.2 Manual checks

- **(Claude, before the pull request)** T7's tries (§4.3.8) show:
  - One round of at most four questions, with kit feedback among them when the brief leaves it open, and the repository asked about once (`WF-1`, `WF-13`, `LS-6`).
  - CLAUDE.md's line, the kit feedback file only when on, a README with no status, and `.gitattributes` with its two rules (`LS-5`, `LS-6`, `DO-7`, `DO-10`).
  - The kit's repository, named in a brief or as the folder's remote, never taken as the project's (`WF-13`).
  - A note about one machine proposed for the user level, and not written (`EX-8`).
- **(Claude, before the pull request)** T8's tries show:
  - `plan-draft` links the plan in the specification and the README, and the specification keeps its version (`DO-7`, `DO-8`).
  - `phase-close`, kit feedback on: the lesson added as an item, the items `none yet` offered, one filed on the try repository with its link recorded (`LS-4`, `LS-5`). Off: nothing. No line: it asks and records the answer (`LS-6`).
  - `phase-close` proposes the note for the user level, and doesn't write it (`EX-8`).
- **(Claude, before the pull request)** The checks in CLAUDE.md pass, and CI's six jobs pass on the pull request.
- **(User, before the pull request)** On Daniel's PC, in VS Code: a new empty folder outside the repository, switched to `phase-kit-dev` as `try-kit` says. In a new session, start a project from a short brief about an invented app that leaves out the Repository, Review gates and Kit feedback sections. Expected: one round of questions, kit feedback among them, the repository asked about once; after the answers, CLAUDE.md's `Kit feedback` line says the answer, and the kit feedback file exists only with on (`WF-1`, `LS-6`). Then delete the folder.
- **(User, during the review)** Daniel reads the README's Install section, and agrees that it tells adding the marketplace apart from installing the kit, and ends with the check (`DS-1`, `DS-3`).

## 7. Tasks

In order. Each task takes one working session or less. Nothing in the design needs measuring first. T7 starts by seeing what a `claude -p` session does with `project-init`'s round of questions: if it can't show them, it quotes them, and the user's check shows the real round.

| ID | Task |
|---|---|
| T1 | CONTRACT.md: §1, §3, §5, §6 and §9 (§4.3.1). Push the branch, and open the pull request as a draft (P5-D11). |
| T2 | The templates: CLAUDE.md, the brief, the specification, and the new kit feedback template; `tests/sample_project.py` writes the file (§4.3.2). The tests and `check_docs.py --templates` pass. |
| T3 | `check_docs.py`: the `Kit feedback` line, with its tests (§4.3.3). Deliberate bugs with `kit-bugs`. |
| T4 | `project-init` (§4.3.4). |
| T5 | `plan-draft` and `phase-close` (§4.3.5, §4.3.6). |
| T6 | The README (§4.3.7). |
| T7 | `try-kit`: `project-init` (§4.3.8). Then ask Daniel for his check in VS Code (§6.2). |
| T8 | `try-kit`: `plan-draft` and `phase-close` (§4.3.8). |
| T9 | The handover: P5's draft updated and marked ready, with one CI run on its last commit. |

## 8. Done criteria

The checks that must all pass before the phase is merged.

- [ ] All tasks done
- [ ] The checks in CLAUDE.md pass locally, and CI's six jobs pass on the pull request
- [ ] The new tests are shown able to fail with deliberate bugs, and the handover records which tests caught each bug
- [ ] Each changed skill was tried with `try-kit`, and the handover says how
- [ ] The manual checks of §6.2 pass, the user's before the pull request included
- [ ] P5's pull request is its draft, updated and marked ready by `handover`
- [ ] CLAUDE.md is within its budget
- [ ] HANDOVER.md is up to date, with every decision, the pending wiring and the "For later phases" items

## 9. Open questions

| # | Question | Draft assumption |
|---|---|---|

### 9.1 Answered questions

| # | Question | Decision |
|---|---|---|
| Q1 | Does the kit get a template for the kit feedback file, and does `project-init` write the file at the start when kit feedback is on, rather than the first item creating it? | Yes, both (P5-D2). The file then says its own rules from the first commit, which a session following CLAUDE.md needs: CLAUDE.md can't point at the kit's files. `check_docs.py` doesn't check the file, so an older one keeps its own form. |
| Q2 | Where is a kit feedback item committed when a session on a phase branch finds the problem? | Straight to `main`, like the pending-wiring register, from a worktree on `origin/main`, so phases in parallel never take the same `KF-n` (P5-D5). The CLAUDE.md template's Git line and CONTRACT.md §6 say so. The other way, on the branch with the phase's work, would renumber items when a merge conflicts. |
| Q3 | `project-init`'s round can now have five questions to ask, and AskUserQuestion takes four. Which give way? | Asked in this order, skipping what the brief says: the repository, the review gates, kit feedback, who uses it and where, and the scope's open point. What doesn't fit becomes a specification question with its draft assumption (P5-D6). The brief template's sections make five open questions rare. |
| Q4 | Does a skill write a note for the user level into `~/.claude/CLAUDE.md` itself, and does a gate decide it? | It proposes the note, and adds it only with the user's go-ahead, whatever the gates: the file is outside the project, and loads in every project on the machine (P5-D7). With the `skills` gate off, `phase-close` lists it for review. |
| Q5 | Where does T8 try filing kit feedback as an issue? Filing on the kit's own repository would put test issues on a public repository. | On the private try repository `davamix/phase-kit-try`, which the session's prompt names in place of the kit's, with Daniel's go-ahead from this review. The issue is closed after the try. |
| Q6 | In T7's tries, step 8 still asked whether to create the repository with `gh repo create`, after step 2's answer had said where it lives and that it would be created later: a second question about the repository (`WF-13`). How does `project-init` handle creating it? | Step 2's repository question also asks, when the repository doesn't exist yet, whether to create it on GitHub with the first commit. Step 8 then asks nothing: it pushes, creates the repository as that answer says, or leaves the project local (P5-D16). Daniel's answer, during T7. |

## 10. Change log

| Version | Date | Changes |
|---|---|---|
| 0.2 | 2026-12-11 | From T7's tries (Q6): `project-init` asks whether to create the repository in step 2, with its other question about it, and step 8 asks nothing more (§4.3.4, P5-D16). |
| 0.1 | 2026-12-11 | First draft |
