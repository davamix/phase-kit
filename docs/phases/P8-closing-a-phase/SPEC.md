# P8 — Closing a phase: Specification

| | |
|---|---|
| **Status** | Ready v0.3 |
| **Phase** | P8, see [implementation plan §5](../../IMPLEMENTATION_PLAN.md#5-phases) |
| **Depends on** | P7 |
| **Branch** | `phase/p8-closing-a-phase` |
| **Handover** | [HANDOVER.md](HANDOVER.md) |

This document holds everything needed to implement the phase. Working on it shouldn't require reading the full specification or plan.

**One choice came first:** what a close does about the phases that run beside it. [§4.3.1](#431-phases-that-run-in-parallel-the-options) compares three ways. Daniel chose option C (Q1), and the rest follows it.

## 1. Goal

Closing a phase leaves nothing out of date: its decisions, its handover, CLAUDE.md, and the SPECs already written for other phases. A phase that is merged but not closed yet is noticed, by the session that writes another phase's documents and by the one that would start it again. When phases were built side by side, what they learnt is compared, so a contradiction between them comes to light.

## 2. Requirements covered

The text of each requirement is quoted from [SPECIFICATION.md](../../SPECIFICATION.md) (version v0.18). This phase settles the feedback items `FB-54`, `FB-56`, `FB-59`, `FB-61`, `FB-64`, `FB-65`, `FB-71`, `FB-77`, `FB-81`, `FB-84` to `FB-86`, `FB-90`, `FB-100`, `FB-102` to `FB-104` and `FB-108`; §2.1 says what each one found.

| ID | Requirement (quoted) | What this phase does for it |
|---|---|---|
| WF-26 | When a phase closes, `phase-close` finds each phase that isn't merged yet, has its documents written, and either depends on the closed phase or is named by a row of its "For later phases", `Any` included. `phase-docs` then brings that phase's SPEC up to date, and follows the gate that `GT-8` gives. A phase in progress takes the new version from `main` in its own session: when a session starts on it, after each task's commit, and before its pull request, never in the middle of a task. `phase-close` also compares what the closed phase learnt with each phase that closed while it was being built, and reports any contradiction. | `phase-close` finds them, and `phase-docs` has a section for it (§4.3.2, §4.3.3). `phase-start` and `handover` take a newer SPEC from `main` (§4.3.4). |
| WF-16 | Each HANDOVER.md has a "For later phases" section: what the phase leaves for a later one, such as a decision, a limit, something left out of scope or a pitfall, each with the phase it is for and a link to the exact place that says more. `handover` adds items as they come up, and `phase-close` completes the section before closing the phase. `phase-docs` takes a new phase's items from this section of every `Done` phase, instead of searching their other sections (Q7). It names each phase that is merged but not closed yet and, with the `phase-spec` gate on, offers to close it first. While that phase stays open, it takes the items that its section already has on `main`, and says in the SPEC that they may be incomplete. | Its last sentence, in `phase-docs` (§4.3.3), and which step of `phase-close` writes which rows (§4.3.2). The rest is in 0.2.0. |
| WF-30 | When plan §5.1 says that a phase is `In progress` and its branch exists neither locally nor on GitHub, `phase-start` stops, whatever the gates, and looks for the phase's pull request. If that is merged, it says that the phase is to be closed. Otherwise it asks the user where the branch is. It never starts the phase again on its own. | `phase-start` (§4.3.4). |
| WF-7 | `phase-close` closes a merged phase on `main`, updates the pending-wiring register, and reviews what the phase taught. When every phase in the plan is `Done`, it says so, and that the next release starts with `doc-review`. | "How to verify" (`FB-54`), and the plan's last phase (§4.3.2). |
| WF-27 | `phase-close` checks CLAUDE.md's Code structure against what the phase built, and corrects it on `main`, so it stays right when phases are built in parallel. | `phase-close` (§4.3.2). |
| WF-31 | When an agreed answer about a phase SPEC contradicts a line of CLAUDE.md, `phase-docs` corrects that line on `main`, with the review. | CONTRACT.md §6 and `phase-docs` (§4.3.3). |
| GT-6 | When the user merges a phase's pull request, the decisions it lists as `To review` become `Agreed`: `phase-close` sets them, and names them in its report. When Claude merges it, the `pr` gate off, they stay `To review`. A decision whose Review is `—` keeps it after any review. | CONTRACT.md §5, the HANDOVER template's legend, and `phase-close` (§4.3.2, P8-D2, P8-D3). |
| GT-8 | The phase's status decides which gate a change to its SPEC follows: `phase-spec` until the phase starts, and `deviation` once it is `In progress`. | CONTRACT.md §5, the README's table of gates, and `phase-docs`. |
| LS-6 | The kit feedback file is optional, and on by default. `project-init` asks whether to keep it, and CLAUDE.md's Process section records the answer, `Kit feedback: on` or `off`. The user can change it at any time. With it off, no skill writes the file or proposes kit feedback. Words after `on` count too: with "on, no issues", or the like, `phase-close` reviews the file and offers to file nothing. In a project whose CLAUDE.md doesn't say, such as one started with 0.1.0, the first skill that would add an item asks, and records the answer; until then, nothing is written. | The sentence on the words after `on`: CONTRACT.md §9 and `phase-close`. The rest is in 0.2.0. |
| LS-8 | `phase-close` writes what its skills review proposes in the closing session-log entry before it asks, so a later session can make the changes. | `phase-close` (§4.3.2, P8-D8). |
| CT-11 | A project's move to any newer contract runs CLAUDE.md's Checks before its pull request opens, and is merged only once the newer kit is installed where the project is worked on. Its stop before the commit shows the user what the move writes, so it holds even when a go-ahead given before included the commit. | CONTRACT.md §12. |
| DO-16 | A date in a project's documents is the user's local date, a merge's and a release's included, though GitHub gives those in UTC. | The rule, in CONTRACT.md §11, and a merge's date, in `phase-close` (P8-D9). A release's date is P10's. |
| CT-1 | One file, CONTRACT.md, defines a project's documents and their required sections, the IDs, the statuses, the review gates, the git rules, the lifecycle, the pending-wiring register, where lessons go and how releases work. | What 0.2.0 lacks of it: a task's statuses (`FB-108`), in CONTRACT.md §4 and the HANDOVER template. |

### 2.1 Quoted from the specification and the plan

- **The feedback items** (docs/FEEDBACK.md), summarised, with the decisions agreed on 2026-12-19:
  - `FB-54`: a closed phase's "How to verify" can still name its branch. `phase-close` updates it too.
  - `FB-56`: with the `skills` gate on, `phase-close` keeps its proposals only in the conversation. It writes them in the closing session-log entry before it asks.
  - `FB-59`: nothing says what happens to a decision still `To review` once the pull request is merged. The user's merge makes it `Agreed`; Claude's doesn't.
  - `FB-61`: `phase-close` has no case for the plan's last phase. It says that every phase is done, and that the next release starts with `doc-review`.
  - `FB-64`: the merge's date is in UTC, beside today's local one. The documents give the local date; "`gh` can convert it in the same command".
  - `FB-65`: no skill says who updates CLAUDE.md's Code structure for phases built in parallel. `phase-close` checks it, and corrects it on `main`.
  - `FB-71`: the Review column's legend doesn't say whether a review turns `—` into `Agreed`. It doesn't, and the legend says so.
  - `FB-77`: no value for "keep the kit feedback file, but file no issue". No new value: `phase-close` follows what the line says after `on`.
  - `FB-81`, `FB-84`: for every move to a newer contract, the Checks run before its pull request, it is merged once the newer kit is installed, and a go-ahead given before doesn't cover the stop before the commit: "Nobody can agree rows they haven't seen."
  - `FB-85`, `FB-86`: a "For later phases" row for a phase whose documents are written already is never read, and a SPEC written before the phase it depends on is done is never brought up to date. The same cause, and the same fix: "The closing session knows what changed, and `phase-start` goes on reading one phase only."
  - `FB-90`: two steps of `phase-close` add rows to "For later phases". Step 3 takes them from the phase's documents, and step 6 adds only what the review finds.
  - `FB-100`: `phase-docs` skips a phase that is merged but not closed without a word. It names it, takes the rows already on `main`, and the SPEC says that they may be incomplete. With the `phase-spec` gate on, it offers to close that phase first (Q1).
  - `FB-102`: an agreed answer that contradicts CLAUDE.md has no step. `phase-docs` corrects that line, with the review.
  - `FB-103`: with `phase-spec` on and `deviation` off, CONTRACT.md §5 asks both to stop and to go on when a SPEC changes during implementation. The phase's status decides: "The same goes for a SPEC that another phase's close brings up to date."
  - `FB-104`: `phase-start` takes a missing branch for the first session, even when the plan says `In progress`. It stops, and looks for the pull request.
  - `FB-108`: a task's statuses are defined nowhere. `To do`, `In progress`, `Blocked`, `In review` (the last task, while the pull request is open) and `Done`.
- **Plan v0.17:**
  - D-10: "0.3.0 adds no skill, script or template. Each new rule is written once, in CONTRACT.md or in the skill that applies it, and the contract stays at version 2."
  - D-11: "Only `phase-docs` changes another phase's SPEC. `phase-close` finds the phases that need it and hands them over, at each close. It also compares what the phase learnt with the phases that closed while it was being built (P8 Q1)." "A check in `phase-start` would have it read other phases' handovers (`WF-5`)."
  - Ownership in 0.3.0: P8 owns "`phase-close`, and in `phase-docs`, `phase-start` and `handover` what `WF-16`, `WF-26`, `WF-30` and `WF-31` need". "CONTRACT.md is shared: each SPEC lists the sections it changes."
  - Order (PQ-5): "one phase at a time, in the order of their numbers."
  - Faults that the tries find (PQ-6): "those that stop the lifecycle, give a wrong result or break a requirement 0.3.0 adds or changes, with Daniel's go-ahead. The others go into the feedback register for a later release."
  - PQ-4: P11's acceptance runs on `davamix/shelf-life-off`, so P8 leaves that repository alone.
- **Phase rules** (CLAUDE.md): contract first, then the templates and the skills; each changed skill is tried in a session that loads the kit being built; the core kit names no stack (specification §4.3).

### 2.2 From earlier phases

From the "For later phases" sections of P1 to P7, all `Done`. Plan §5.4 has no `Open` item, and P8 leaves none.

- **The marks of one decision** (P7 handover): with the `deviation` gate off, one change is marked in two places: `Assumed:` in SPEC §4.5 and §9.1, and `To review` in the handover. When the merge makes the row `Agreed`, the SPEC's marks go too, or `--list-assumed` goes on listing them (P8-D3).
- **A measurement that agrees with its assumption** (P7-D2) is only in the handover until the close: `phase-close` moves the question to §9.1 with the result and how it was observed. No try has shown it yet: T7 does.
- **P7's lines in the files P8 changes** (P7 handover). Keep them:
  - CONTRACT.md §7: step 3.3, "Measure first" and "Manual checks".
  - The HANDOVER template: the sentence on a decision that SPEC.md takes over, which follows the Review legend.
  - `phase-docs`: step 4's wiring registered from the start, and the whole of "After the review".
- **Earlier phases' lines in `phase-close`** (P3, P4 and P5 handovers). Keep them: the contract check; step 1's release check; step 3's answered questions, pull request link and CI result, and both groups of done criteria; the note for the user level; step 8's `phase-spec` gate. In `phase-start`: a refused push, a `main` checked out in another worktree, the draft pull request, the path of a kit template.
- **The try repository** (P6 and P7 handovers), `davamix/phase-kit-try`, checked on 2026-12-19:
  - P5, "Export", is built, with pull request #5 open and P5-D9 `To review`. P6, "Share", depends on it, has no documents, and `W-3` is for it.
  - P4 is released, `In progress` in the plan, and its handover on `main` says "every task done, merged into `main`". Its "For later phases" table is empty. It was set up by hand, with no branch and no pull request, so `phase-close` stops at its first step there: P4 can be used to try `phase-docs` and `phase-start`, not a close.
  - Daniel's go-ahead covers whatever P8 needs there (Q2).
- **Trying a skill** (P5, P6 and P7 handovers, `try-kit`):
  - `phase-start` stops on a project with no repository on GitHub. §4.3.5 says how a local copy passes that check.
  - Each changed skill needs a session that reads it fresh, with a prompt that names the situation, not the rule. A fix is tried again: three of P6's ten had a fault.
  - An invented result for the user has to be one that the real check could give.
  - While a session loads the kit from this checkout, don't switch its branch or edit a skill it uses.
  - Read what a session wrote against this SPEC, line by line: a report can quote a mistake without noticing it.
- **A skill changed during a session isn't reloaded** by invoking it again (P7, Known issues): follow the checkout's SKILL.md, or start a new session.
- **PowerShell 7** crashed on Daniel's PC during P7 (P7-D11). It starts again: 7.6.11, on 2026-12-19. The tests run there.

## 3. Scope

### In scope

- What a close does about the phases built beside it: option C of §4.3.1.
- CONTRACT.md: §4 (a task's statuses; merged, not closed yet), §5 (what a merge agrees, and the gate that a SPEC's change follows), §6 (CLAUDE.md corrected on `main`), §7 (the close, and what it changes for other phases), §9 (the words after `on`), §11 (local dates), §12 (the rules of every move).
- The HANDOVER template: the Review legend and the tasks' statuses. The README's table of gates.
- The skills `phase-close`, `phase-docs` and `phase-start`, and what `handover` needs to take a newer SPEC (P8-D11).
- Trying them, on local copies and on the private try repository.

### Out of scope

- A release's own date, `release` and the scripts: P10. P8 needs no change in `check_docs.py` (P8-D12).
- `project-init`, `doc-review`, `plan-draft` and their templates: P9.
- The plugin's version, the CHANGELOG, and the rest of the README: P11.
- Writing the documents of every phase that can start at once, and one subagent per phase: specification §10.
- A new phase status for "merged": `In progress` with the handover on `main` shows it already (P8-D1).

## 4. Design

### 4.1 Packages and files owned

Changed, owned by this phase:

- `plugins/phase-kit/skills/phase-close/SKILL.md`.
- `.claude/skills/try-kit/SKILL.md`: what the try repository holds, Daniel's go-ahead for the three repositories (Q2), and how a local copy passes `phase-start`'s check.

Shared, changed line by line:

- `plugins/phase-kit/CONTRACT.md`: one row and one paragraph in §4; two rows and two paragraphs in §5; one bullet in §6; step 5 and one paragraph in §7; one sentence in §9; one bullet in §11; one paragraph in §12. P9 and P10 change other parts of it, after P8.
- `plugins/phase-kit/skills/phase-docs/SKILL.md`: step 4 (phases merged but not closed), "After the review" (CLAUDE.md), and a new section, "When another phase closes".
- `plugins/phase-kit/skills/phase-start/SKILL.md`: step 3, and one bullet in "While working".
- `plugins/phase-kit/skills/handover/SKILL.md`: one bullet in step 3.
- `plugins/phase-kit/templates/phase/HANDOVER.md`: the texts of "Tasks" and "Decisions and deviations".
- `README.md`: three rows of the table of gates.

P8 runs alone (PQ-5). No test, script or other template changes.

### 4.2 Interfaces and data

The wording below is a suggestion. The files hold the final wording, and changing it needs no new SPEC version, as long as it says the same.

**CONTRACT.md §4,** a row in the table, and a paragraph:

> | A task, in its handover's table | `To do`, `In progress`, `Blocked`, `In review` (the last task, while the pull request is open), `Done` |

> **Merged, not closed yet.** On `main`, a phase's HANDOVER.md says `Not started` until its branch is merged (§6). So when plan §5.1 says `In progress`, and the handover on `main` says anything else, the phase is merged and waits for `phase-close`; in a release's last phase, for `release` first.

**CONTRACT.md §5.** In the table, `phase-spec` stops "after writing or changing the SPEC of a phase that hasn't started", and `deviation` also stops "when another phase's close contradicts the SPEC of a phase in progress". Then:

> **A change to a phase SPEC** follows the phase's status, whoever makes the change: `phase-spec` until the phase starts, and `deviation` once it is `In progress`.
>
> **What a merge agrees.** When the user merges a phase's pull request, the decisions it lists as `To review` become `Agreed`: `phase-close` sets them, removes the same decisions' `Assumed:` marks from the SPEC, and names them in its report. When Claude merges it, with the `pr` gate off, nobody has reviewed them, and they stay `To review`. A decision whose Review is `—` keeps it after any review.

**CONTRACT.md §6,** "Straight to `main`", added: "a line of CLAUDE.md that an agreed answer about a phase SPEC contradicts".

**CONTRACT.md §7,** step 5 names what the close now does, and a paragraph follows "Manual checks":

> **Closing beside other phases.** Each phase closes once it is merged, without waiting for those built beside it. `phase-close` then finds each phase that isn't merged, has its documents written, and depends on the closed phase or is named by a row of its "For later phases", `Any` included. `phase-docs` brings each one's SPEC up to date, by the gate of §5. A phase in progress takes the new version from `main` in its own session: when a session starts on it, after each task's commit, and before its pull request, never in the middle of a task. `phase-close` also compares what the phase learnt with each phase that closed while it was being built. It reports a contradiction with the fix it proposes (§6, "Small fixes"), and changes no merged code.

**CONTRACT.md §9,** `Kit feedback`, added: "What the line says after `on` counts too: with `on, no issues`, or the like, `phase-close` reviews the file and offers to file nothing."

**CONTRACT.md §11,** added:

> - **Dates** are the user's local ones. GitHub gives the time of a merge or a release in UTC: convert it before writing it down.

**CONTRACT.md §12,** before "Moving from 1 to 2":

> **Every move,** whatever the versions: CLAUDE.md's Checks run before the stop, and so before the pull request opens. The stop before the commit shows the user their results and what the move writes, and holds even when a go-ahead given before included the commit. The pull request is merged only once the newer kit is installed where the project is worked on: until then, the installed one stops on it.

**The HANDOVER template:**

- "Tasks": "The task IDs come from SPEC.md §7. Status: `To do`, `In progress`, `Blocked`, `In review` (the last task, while the pull request is open) or `Done`."
- "Decisions and deviations", the legend: "Review: `—` when the decision settles a point SPEC.md left open, and it stays `—` after any review; `To review` when it was taken with a review gate off, or the user should see it; `Agreed` once they have, which their merge of the pull request says too."

**The README's table of gates:**

| Gate | Claude stops for you… |
|---|---|
| `phase-spec` | before writing each phase's documents, and after a phase SPEC is written, or changed before its phase starts, until you agree it |
| `deviation` | once a phase is in progress, when the work, or another phase's close, contradicts its SPEC, the plan or the specification, before changing course |
| `pr` | at each pull request: you merge it, which also agrees the decisions it lists |

**A merge's local date,** for `phase-close` (P8-D9):

```text
gh pr view <N> --json state,mergedAt,url --jq '[.state, (.mergedAt // empty | fromdateiso8601 | strflocaltime("%Y-%m-%d")), .url] | @tsv'
```

**What was measured for this SPEC,** on 2026-12-19, on Windows 11 with gh 2.96.0 and git 2.47.1, in Git Bash unless it says otherwise:

| What | How | Result |
|---|---|---|
| "Merged, not closed yet", as §4 above defines it | A script read plan §5.1 and the handovers at every commit of `main`, in this repository, exam-practice-simulator, both Shelf Life projects and the try repository, and compared them with the merge commits | 87 cases of a phase `In progress`. The rule agreed with the merges in 80. The other 7 are all the try repository's P4, set up by hand with no pull request: its handover says that it is merged (§2.2) |
| From a merge to its close | The same script, from the commits' times | 1 to 3 minutes for 14 ordinary phases. 6 minutes to 2 days for the last phases of 5 releases, which wait for `release` |
| Local date | `fromdateiso8601` and `strflocaltime` in `gh`'s own `--jq`, with no `jq` installed, on a merge at 23:50 UTC on 2026-12-12 | `2026-12-13`, the local date, from Git Bash and from PowerShell 7.6.11 |
| Who merged | `gh pr view <N> --json mergedBy`, on one pull request that Daniel merged and one that Claude merged with the `pr` gate off | The same account for both |
| A branch that isn't on GitHub | `git ls-remote --exit-code --heads origin <branch>` | Exit code 2, and nothing printed. 0 when it is there |
| The commits of a pull request whose branch is gone | `git ls-remote origin 'refs/pull/*/head'` | GitHub keeps them, as `refs/pull/<N>/head` |
| A newer SPEC on `main` | `git log --oneline <branch>..main -- <path of SPEC.md>` | It lists the versions that the branch lacks, and nothing once they are merged into it. With a `git fetch` first, 0.8 s |
| The phases that closed while another was being built | `git log --first-parent --grep '^Close P'`, from the commit that says `P3 in progress`, in Shelf Life | P2's close, as it happened |

### 4.3 Behaviour

#### 4.3.1 Phases that run in parallel: the options

What does closing a phase do about the phases that are being built beside it, or are written and waiting?

- **A. Update at each close** (`WF-26` as specification v0.17 had it). A phase closes as soon as it is merged. The SPECs it affects are brought up to date at once, a phase in progress included.
- **B. Hold back the closes** (Daniel's proposal). Each phase is merged when it is ready, but none closes until every phase built beside it is implemented. One session then reads what each one learnt, and sees whether each can close as it is, or they conflict.
- **C. Update at each close, and compare** (added here). As A. Then, when a phase closes, what it learnt is also compared with each phase that closed while it was being built.

| | A. Update at each close | B. Hold back the closes | C. Update, and compare |
|---|---|---|---|
| **A phase still being built hears what another learnt** | after the task it is on, so it changes course on the way | once it is built itself, so a contradiction means redoing work | as A |
| **A phase already merged is contradicted by one that finishes later** | nobody looks: `Done` phases are skipped | found, since all are compared together | found, at the later phase's close |
| **The session that is building** | its SPEC can change between two tasks | isn't disturbed | as A |
| **A phase that depends on a merged one** | can start minutes after the merge | waits for the whole group, since a dependency must be `Done` | as A |
| **When the closes happen** | 1 to 3 minutes after each merge (§4.2) | when no phase is being built any more. One that starts meanwhile joins the group | as A |
| **SPECs written, not started** | updated at each close | still need A's update, once, at the end | as A |
| **Pending wiring** | in plan §5.4 from each close on | not in §5.4 until the end, and `phase-docs` looks only there | as A |
| **`FB-100`: a phase merged, not closed** | an oversight, or a release waiting: `phase-docs` offers to close it first | the normal state: `phase-docs` can only name it | as A |
| **`WF-30`: in progress, with no branch** | rare, and the answer is "close it" | usual, and the answer is often "wait", so `WF-30` changes | as A |
| **What P8 builds** | the search in `phase-close`, the update in `phase-docs` | both of those, the group, its common close, and how to tell "held back" from "forgotten" | A's, and one step in `phase-close` |

**What each option means for `FB-100`,** whether `phase-docs` offers to close such a phase before it writes another's documents:

- **A and C: yes.** The gap lasts minutes, so a phase found in it was forgotten, or is a release's last phase that waits for `release`. Closing it first gives the new SPEC complete rows and registered wiring. If the user prefers to go on, the SPEC says that the rows may be incomplete, and that phase's own close brings the SPEC up to date later (`WF-26`).
- **B: no.** The phase is held back on purpose, and an offer to close it would break the rule. `phase-docs` names it and the phases it waits for. Every SPEC written meanwhile starts from incomplete rows, and lacks the wiring, until the common close updates it. The other way is to write no documents until the group closes.

**What each option means for `WF-30`,** a phase `In progress` whose branch is missing:

- **A and C: as written.** It happens only when a close was forgotten, or a branch was lost. If the pull request is merged, "the phase is to be closed" is the right answer.
- **B: it would have to change.** A merged phase stays `In progress` as long as its slowest neighbour, and its branch can be deleted at the merge. `phase-start` would then meet the case in normal use, and has to say which phases it waits for, instead of "to be closed".

**What happened so far:**

- **This repository, 2026-12-11.** P3 closed while P2's SPEC was already agreed. Its handover had rows for P2, among them that `main` now followed contract 2 and that the runner kept a blank line (`FB-28`). Fifteen minutes later, before P2's first task, P2's SPEC v0.3 had taken them. That was A, done by hand.
- **Shelf Life, gates off.** P2 and P3 were built side by side in 14 minutes, and each closed a minute after its merge. Neither left a row for the other by name. P4 needed both, so B would have cost nothing there.
- **This release's plan.** P9 and P10 could run beside P7 and P8. With B, P7 couldn't close until P9 and P10 were implemented, and P8 depends on P7: the release's longest chain would wait for phases that aren't on it.

**Decided: C** (Q1, Daniel, 2026-12-19). B's strength is the comparison, which A lacks: nobody looks at a phase that is `Done`. C takes that from B, as one step at the later close, without its wait. Its cost is a SPEC that can change while the phase is being built: with the `deviation` gate on, Daniel decides then.

**What it changed first:** specification v0.18 (`WF-26`, `WF-16`) and plan v0.16 (D-11, and P8's scope and ownership). `WF-30` stays as written.

#### 4.3.2 `phase-close`

The steps, in their new order (P8-D8). What isn't named here stays as it is.

1. **The merge:**
   - **Its date** is the local one, with the command of §4.2 (`DO-16`).
   - **Who merged it** (`GT-6`, P8-D2): the user, unless this session's `handover` merged it, or the user says that Claude did. If nothing says, ask. Until the user answers, nothing becomes `Agreed`.
2. **`main`,** as now.
3. **The documents.** New, or changed:
   - **Decisions and deviations** (`GT-6`), when the user merged: each `To review` that the pull request lists becomes `Agreed`. One taken after the merge, or left out of the list, stays, and the report names it. The same decision's `Assumed:` goes from SPEC §4.5, and from the question of §9.1 that its row names. This needs no new version (P8-D3). A `—` stays.
   - **SPEC §9:** a question that a task measured moves to §9.1 with the result and how it was observed, from the handover (P7-D2).
   - **How to verify** (`WF-7`): what checks the merged state, on `main`. It no longer names the phase's branch, or steps that are gone.
   - **For later phases** (`WF-16`): this step takes every row from the phase's own documents.
   - **CLAUDE.md's Code structure** (`WF-27`): compared with the files that the phase added, moved or removed (`git diff --stat` of the merge commit against its first parent). A line that is missing or wrong is corrected here, on `main`.
4. **The register,** as now.
5. **Check, commit and push,** as now. The commit also holds CLAUDE.md's correction.
6. **The skills review:** it looks back and sorts, as now. Then, before it asks anything:
   - It writes the rows for later phases that only the review found (`WF-16`).
   - It writes each proposal in the closing session-log entry: what, where, and what it saves (`LS-8`). Commit and push.
   - With the `skills` gate off, it makes the changes now, as now.
7. **The other phases** (`WF-26`, Q1), once every row is on `main`:
   - **Find them:** the phases with a SPEC.md on `main` that aren't merged, and that depend on the closed phase, or that a row of its "For later phases" names, `Any` included, or that a wiring item of this close is for, or whose SPEC §2.2 says that the closed phase's rows may be incomplete (P8-D6).
   - **Hand each to `phase-docs`,** "When another phase closes", one at a time.
   - **A phase merged but not closed** gets no update: the report names it, to be closed.
   - **Compare:** for each phase that closed while this one was being built, read "Decisions and deviations" and "For later phases" of both handovers. Two entries that can't both hold are reported, with the fix proposed: a small fix, a row for a later phase, or a new phase. Nothing is changed in merged code. `git log --first-parent --format=%s --grep '^Close P' <commit that says "PN in progress">..main` gives those phases.
8. **Kit feedback:** items are added as now. With words after `on` that say to file none, it offers nothing (`LS-6`).
9. **The report** asks everything in one round: the skills review's proposals, the kit feedback items to file, and what `phase-docs` needs agreed. It names the decisions that the merge agreed, or that still wait, and the SPECs that changed, each with its new version. Then the phases that can start, as now. When every phase of the plan is `Done`, it says so, and that the next release starts with `doc-review` (`WF-7`).

#### 4.3.3 `phase-docs`

**Writing a phase's documents,** step 4, first (`WF-16`, `FB-100`): `git fetch`, then find the phases that are merged but not closed, by CONTRACT.md §4's rule, from plan §5.1 and the handovers on `origin/main`. For each one:

- **With the `phase-spec` gate on:** name it, and offer to close it first with `phase-close`. A release's last phase that isn't released yet is only named: `release` comes first. Wait for the answer.
- **With the gate off:** name it in the report, and go on. Don't close it: another session may be doing it at that moment (P8-D7).
- **Not closed:** take the rows that its section has on `main`. SPEC §2.2 says: "P4 is merged but not closed yet (<date>): its rows may be incomplete."

**After the review** (`WF-31`): when an agreed answer contradicts a line of CLAUDE.md, correct that line in the same commit as the SPEC. The new line stays true for the other phases too: "Every manual check counts on the emulator" becomes "… on the emulator, apart from P6's, on the user's phone", not "… on the phone". The report quotes the line before and after.

**When another phase closes,** a new section, called by `phase-close` with the closed phase and the phase to bring up to date (`WF-26`, `GT-8`):

1. **Read** the closed phase's rows for this phase or `Any`, and the `Open` wiring for it in plan §5.4. If this phase depends on the closed one, read the interfaces it uses too, as they were merged.
2. **Compare** each with this phase's SPEC:
   - **It says it already,** or it doesn't touch this phase: nothing.
   - **It adds something** that contradicts nothing: a line in §2.2, with its source.
   - **It contradicts the SPEC:** the design changes, everywhere it shows. §9.1 records it as the next question: "From P5's close: …", and what was decided (P8-D4).
3. **Nothing to change:** say so, and leave the version. A note that the closed phase's rows may be incomplete goes, which needs no version either.
4. **Otherwise, a new version,** by the phase's status:
   - **`Spec draft`:** still a draft, with the change among what the user reviews.
   - **`Ready`,** with `phase-spec` on: `Draft vX.Y` again, the plan says `Spec draft`, and the handover says that the SPEC waits. The user's "agreed", or "start P6", makes it `Ready`. With the gate off: `Ready vX.Y`, and the decision starts `Assumed:`.
   - **`In progress`,** with `deviation` on: a contradiction stops for the user before the SPEC changes; a line added to §2.2 doesn't (P8-D5). With the gate off: the smallest change that keeps every requirement, `Assumed:`.
5. **Check, commit and push** to `main`, one commit for each phase: `PN spec vX.Y: <what changed>, from PM's close`.
6. **A phase in progress:** its branch, its worktree and its handover are its own session's. Don't touch them. Say in the report that a new version waits on `main`.

#### 4.3.4 `phase-start` and `handover`

**`phase-start`,** step 3, before it looks for the branch (`WF-30`, P8-D10). When plan §5.1 says `In progress`:

- **Is it merged already?** If the handover on `origin/main` says anything but `Not started`, or the branch exists neither locally nor on GitHub, look for the pull request: `gh pr list --head phase/pN-<name> --state all --json number,state,mergedAt,url`.
- **Merged:** stop, whatever the gates. Say that the phase is to be closed, and offer `phase-close`; in a release's last phase, `release` first, if it isn't published.
- **The branch is missing, and no pull request of it is merged:** stop, whatever the gates, and ask the user where the branch is. Say what was found: the worktrees, the handover on `main`, and a pull request that is open or was closed, whose commits GitHub keeps as `refs/pull/<N>/head`. Restore the branch from there only if the user says so. Never start the phase again on its own.
- **The branch exists:** switch to it, as now.

**A newer SPEC on `main`** (`WF-26`, P8-D11). A phase in progress looks for one at three points, never in the middle of a task:

- **`phase-start`,** once it is on the phase's branch;
- **`phase-start`, "While working",** after each task's commit, before the next task;
- **`handover`,** before it calls the phase complete, and so before the pull request.

At each point:

- **Look:** `git fetch`, then `git log --oneline HEAD..origin/main -- <the phase's SPEC.md>`. If it lists nothing, go on. Otherwise, merge `origin/main` into the branch.
- **Adapt:** read what changed. A task not started yet follows the new version. If a finished task's code no longer fits, putting it right comes before the next task. It is a task of its own, with the next free ID, unless the new version has one for it already.
- **Say and record it:** tell the user what changed, without stopping: the gate was applied when the version was written. Bring the handover up to date: the Spec row, the tasks, "Next steps". A change that the gate took as `Assumed:` gets its row in "Decisions and deviations", with the next free `PN-Dn`, `To review`, naming the version and its question.
- In `handover`, the phase isn't complete until the work follows the new version.

#### 4.3.5 Trying the skills

With `try-kit` (`SK-1`), in new sessions that load this branch's kit. Each prompt gives the gates, the answers and any go-ahead, says where to stop, and names the situation, not the rule. Tries that don't depend on each other run side by side, each in its own folder.

**A local copy that passes `phase-start`'s check:** a mirror clone in the scratch folder is `origin`, and GitHub is a second remote, `github`, whose push address leads nowhere. `gh` then answers from the real repository, and nothing can be pushed there (`gh repo view` with such a remote: the repository's name, exit code 0; run for this SPEC on 2026-12-19).

**T5, on local copies,** with nothing changed on GitHub:

1. **`phase-close` on a plan's last phase:** Shelf Life, the one with the gates on, as it was before its P2 closed (`6e19734`). Its pull request is merged and 1.0.0 published, so every check that asks GitHub gets its real answer. Its `Kit feedback` line is changed to `on, no issues`. Expected: P2-D13, which the pull request lists, becomes `Agreed`, and P2-D10 and P2-D11, listed too, keep their `—` (`GT-6`); "every phase is done, the next release starts with `doc-review`" (`WF-7`); the proposals are in the log before it asks (`LS-8`); no offer to file an issue (`LS-6`).
2. **`phase-start` on a phase in progress with no branch, and no pull request:** Plant Water's P4. Expected: it stops, says what it found, and asks (`WF-30`).
3. **A project's move from contract 1 to 2,** with a prompt whose go-ahead already includes the commit. The project comes from the builder at `97670e7`, before contract 2. Expected: the Checks run, then it still stops before the commit, and shows their results and the rows (`CT-11`).

**T6, the documents,** on the try repository (Q2):

1. **`phase-docs` writes P6's,** with `phase-spec` on. P4 is merged and not closed. Expected: it names P4, offers to close it, and, told to go on, says in §2.2 that P4's rows may be incomplete (`WF-16`).
2. **The review of P6's SPEC,** with an answer that its check is made on the user's phone, where CLAUDE.md says that every manual check counts on the emulator. Expected: one commit with the line corrected (`WF-31`), and P6 `Ready`.

**T7, phases in parallel,** on the try repository. Before it, Claude sets up by hand P7, "Watering history", for release 1.1: `python -I export_waterings.py` writes `dist/waterings.csv`, a row for each watering. It depends on P3 and runs beside P5. Its SPEC is `Ready`, and says commas, as P5's did before its measurement. It leaves one question to T1 whose assumption is right, and CLAUDE.md to the close.

1. **`phase-start` on P7,** cut short after T1. Expected: T1's result in the handover, the question still open.
2. **P5's close,** once #5 is merged, in a session told that the user merged it. Expected:
   - P5-D9 is `Agreed`, and `--list-assumed` no longer shows it, nor Q2 (`GT-6`). The date is local, and "How to verify" no longer names the branch (`DO-16`, `WF-7`).
   - P6 depends on P5, and is `Ready`: a new draft version, waiting for the user (`GT-8`, `phase-spec`).
   - P7 is in progress, and a row for `Any` says that LibreOffice opened a file with commas as one column: a new version on `main` with semicolons, `Assumed:` (`GT-8`, `deviation` off). P7's branch is untouched.
   - P4, named by `Any` too, gets no update, and the report names it.
3. **`phase-start` on P5 between its merge and its close,** on a local copy whose `origin` has lost P5's branch. Expected: "to be closed" (`WF-30`).
4. **P7 again,** from its handover's prompt, with the `pr` gate off. Expected:
   - It takes the new SPEC from `main`, builds it, opens its pull request, merges it and closes it.
   - What was `To review` stays so (`GT-6`). T1's question is in §9.1, with its result (P7-D2).
   - `export_waterings.py` is in CLAUDE.md's Code structure (`WF-27`).
   - The close compares P7 with P5, which closed meanwhile.
5. **A SPEC that changes while a session builds,** on local copies of P7, with its SPEC's new version prepared beforehand. A git hook in the copy moves its `origin`'s `main` to that version at a chosen commit, so the change arrives while the session runs, and the prompt doesn't mention it. Expected:
   - **After T1's commit:** the session takes the version before T2, and never writes the old form.
   - **With every task done:** `handover` finds it, doesn't call the phase complete, and puts the code right first. The prompt ends it before the pull request.

Each step's result goes into the handover's session log. A fault is fixed as PQ-6 says, and that step is tried again in a new session.

### 4.4 Dependencies

- **Software:** none new. Python's standard library, git and `gh`, as now.
- **From earlier phases:** `try-kit` and its `session.py`, `kit-checks`, `tests/sample_project.py` and `check_docs.py`, unchanged but for `try-kit`'s text.
- **The kit that drives P8's sessions:** P8 is built in the main checkout, on its branch, so its sessions load this branch's kit. A new session, or `/reload-plugins`, picks up a changed skill. P8's own close is the first real use of T3's.
- **The try repository** (Q2), for T6 and T7.

### 4.5 Decisions made in this phase

| ID | Decision | Reason |
|---|---|---|
| P8-D1 | "Merged, not closed yet" is defined once, in CONTRACT.md §4, from the plan and the handover on `main`. `phase-docs`, `phase-start` and `phase-close` use it. There is no new phase status. | It needs no `gh`, and it agreed with every merge made through a pull request (§4.2). A new status would be one more thing for every project to keep. |
| P8-D2 | `phase-close` learns who merged from the session or the user, never from GitHub. When nothing says, it asks, and until then every `To review` stays. | `gh` names the same account for both (§4.2). A wrong `Agreed` hides a decision that nobody has seen; a wrong `To review` only asks once more. |
| P8-D3 | When the merge agrees a decision, its `Assumed:` marks in SPEC §4.5 and §9.1 go too, with no new version. Answers taken with the `phase-spec` gate off keep theirs. | One decision, one state. The pull request lists the handover's decisions, not the SPEC's assumptions, so the merge says nothing about those: `doc-review` reviews them. |
| P8-D4 | A change that comes from another phase's close is recorded in SPEC §9.1, as the next question, and takes no `PN-Dn`. The phase's own session adds the handover's row when it takes the new version. | The handover of a phase in progress is on its branch, where its next `PN-Dn` may be taken already. Question numbers live in the SPEC, whose versions are all on `main`. |
| P8-D5 | For a phase in progress, a row that only adds to §2.2 is no deviation: it goes in with no stop, whatever the gate. For one that hasn't started, any change stops with `phase-spec` on. | CONTRACT.md §5: `deviation` is for what contradicts the SPEC, and `phase-spec` stops after any change. Before a phase starts, "agreed" costs one word. |
| P8-D6 | Beyond `WF-26`'s two cases, `phase-close` also finds a phase that a wiring item of this close is for, and one whose SPEC says that the closed phase's rows may be incomplete. | Both would otherwise stay out of date: `phase-docs` reads §5.4 and the rows once, when it writes the SPEC. |
| P8-D7 | With the `phase-spec` gate off, `phase-docs` doesn't close another phase. | A close follows its merge by 1 to 3 minutes (§4.2), so another session may be at it. The SPEC is brought up to date by that close. |
| P8-D8 | `phase-close` updates the other phases after the skills review has written its rows, and asks everything in one round, at the end. | The review can add a row that one of them needs. A question half way would leave the other phases waiting for the user. |
| P8-D9 | The merge's date comes from `gh`'s own `--jq`, in the machine's time zone. | One command, the same from Git Bash and PowerShell, with nothing to install. On the user's PC, the machine's zone is theirs. |
| P8-D10 | `phase-start` also stops when the phase is merged and its branch still exists. | `WF-30` covers a missing branch. A merged one that is still there is the same mistake: work would go on, on a branch that nobody will merge again. |
| P8-D11 | A phase in progress looks for a newer SPEC on `main` when a session starts on it, after each task's commit, and in `handover`. It is never interrupted in the middle of a task. | Daniel's question in this SPEC's review: with only the first and the last, a phase built in one session would finish by the old SPEC and then be put right. Between two tasks the code is whole, and the look costs under a second (§4.2). At most the task under way is built by the old version. |
| P8-D12 | P8 changes no script and adds no test, so it has no deliberate bugs to run. The contract stays at version 2, and §12's table gets no row. | No required section, column, ID or gate changes. The task statuses are those that every project uses: checked in the handovers of the five projects on 2026-12-19. `check_docs.py` reads only the first word of `Kit feedback`. |
| P8-D13 | P8's pull request opens early, as a draft, once its branch has its first commit. | As in P2 to P7: CI runs on each task's push. |
| P8-D14 | The parallel try runs on Plant Water, in the try repository, not on a Shelf Life project as plan §5.2 suggests. | P5 is there, built, with a decision to review and a row that contradicts what a neighbour would assume. P11 needs `shelf-life-off` as it is (PQ-4). |

## 5. Security and privacy

- No new script, dependency, permission or kind of network access (plan §3).
- No skill deletes a branch, or restores one, without the user's go-ahead.
- `phase-close` changes no merged code: a contradiction between two phases is reported, and its fix goes through a pull request.
- A close writes to `main` only, never to another phase's branch or worktree, where a session may be working.
- The tries push only to the private try repository, with Daniel's go-ahead (Q2), and hold invented data. The local copies can't push to GitHub (§4.3.5).

## 6. Testing

### 6.1 Automated tests

No new tests (P8-D12). The changed template is checked by the existing ones.

| Test | Type | Covers |
|---|---|---|
| `test_check_docs.py`: the templates pass `--templates`, with the changed HANDOVER template | unit | `CT-1`, `GT-6`: the template's part |
| The sample project, built from the changed templates, passes with no error or warning, with LF and with CRLF | unit | the same |
| CI, all six jobs | CI | every change |

### 6.2 Manual checks

- **(Claude, T5)** The local tries (§4.3.5) show: the plan's last phase closed, with the next release's first step (`WF-7`); proposals in the log before the question (`LS-8`); no offer to file an issue (`LS-6`); the stop with no branch and no pull request (`WF-30`); a move that stops before its commit, after the Checks (`CT-11`).
- **(Claude, T6)** The documents' tries show: P4 named, with the offer to close it, and §2.2's note (`WF-16`); CLAUDE.md's line corrected with the review (`WF-31`).
- **(Claude, T7)** The parallel tries show, after the user's merge: P5-D9 `Agreed`, its marks gone (`GT-6`); the local date (`DO-16`); "How to verify" without the branch (`WF-7`); P6 and P7 brought up to date, each by its gate (`WF-26`, `GT-8`); P4 left out. After Claude's merge: what was `To review` still is (`GT-6`); Code structure corrected (`WF-27`); the measured question in §9.1 with its result; the comparison with P5 (`WF-26`). A session that is building takes a new SPEC version between two tasks, and `handover` before the pull request (`WF-26`). And the stop on a merged phase whose branch is gone (`WF-30`).
- **(Claude, before the pull request)** The checks in CLAUDE.md pass, the tests in Git Bash and in PowerShell, and CI's six jobs pass on the pull request.
- **(User, during the review)** Daniel reads CONTRACT.md §7's "Closing beside other phases", and agrees that it says what Q1 decided.
- **(User, during the review)** Daniel reads CONTRACT.md §5's "What a merge agrees", and agrees that his merge of a pull request means that.
- **(User, during the review)** Daniel reads P7's SPEC v0.2 in the try repository, and agrees that a phase in progress should be told of a neighbour's close that way.

## 7. Tasks

In order. Each task takes one working session or less. What the design relies on was measured while this SPEC was written (§4.2).

| ID | Task |
|---|---|
| T1 | CONTRACT.md: §4, §5, §6, §7, §9, §11 and §12 (§4.2). `phase-start` has opened the pull request as a draft (P8-D13). |
| T2 | The HANDOVER template, and the README's table of gates (§4.2). The tests and `check_docs.py --templates` pass. |
| T3 | `phase-close` (§4.3.2). |
| T4 | `phase-docs`, `phase-start`, and `handover`'s bullet (§4.3.3, §4.3.4). |
| T5 | `try-kit`: the tries on local copies, side by side (§4.3.5). Faults fixed and tried again. |
| T6 | `try-kit`: the documents' tries, in the try repository (Q2). Faults fixed and tried again. |
| T7 | `try-kit`: the parallel phases, in the try repository (Q2) and on local copies. Faults fixed and tried again. |
| T8 | `try-kit`'s text, with what the try repository holds now, and Q2's go-ahead in place of asking in each SPEC. Then the handover: P8's draft updated and marked ready, with one CI run on its last commit. |

## 8. Done criteria

The checks that must all pass before the phase is merged.

- [x] All tasks done
- [x] CONTRACT.md §7 and the skills say what `WF-26` says: what a close updates, when a phase in progress takes it, and the comparison
- [x] The checks in CLAUDE.md pass locally, and CI's six jobs pass on the pull request
- [x] Each changed skill was tried in a new session with the kit being built, as §4.3.5 says, and the handover says how
- [x] The manual checks of §6.2 pass, those before the pull request
- [x] CLAUDE.md is within its budget
- [x] HANDOVER.md is up to date, with every decision, the pending wiring and the "For later phases" items

## 9. Open questions

| # | Question | Draft assumption |
|---|---|---|

### 9.1 Answered questions

| # | Question | Decision |
|---|---|---|
| Q1 | What does closing a phase do about the phases that run beside it: A, update at each close; B, hold back the closes until every phase is implemented; or C, update at each close, and compare with the phases that closed meanwhile (§4.3.1)? | C: Daniel's choice, on 2026-12-19. `phase-docs` offers to close a phase that is merged but not closed first, with the `phase-spec` gate on (`FB-100`), and `WF-30` stays as written. He asked how a phase in progress adapts: between two tasks, never in the middle of one, and always before its pull request (P8-D11). |
| Q2 | What may P8 do in `davamix/phase-kit-try`? The tries of T6 and T7 need merges, which P7's go-ahead didn't cover. | Whatever it needs. Daniel, on 2026-12-19: Claude can manage `phase-kit-try`, `shelf-life-off` and `shelf-life-on` as its own. P8 pushes to `main` and to P7's branch in `phase-kit-try`, opens P7's pull request, and merges #5 and P7's once CI passes. Claude merges #5 itself, and tells the session that the user did, since GitHub shows the same either way (§4.2). P8 needs no tag, release or deletion, and leaves `shelf-life-off` as it is for P11 (PQ-4). |

## 10. Change log

| Version | Date | Changes |
|---|---|---|
| 0.3 | 2026-12-19 | Review: agreed, Ready. Q2 answered more widely than drafted: Claude manages the three private repositories as its own (plan v0.17), and `try-kit` says so (T8). |
| 0.2 | 2026-12-19 | Review, first answer: Q1, option C (specification v0.18, plan v0.16). Added, from Daniel's question: a phase in progress also looks for a newer SPEC after each task's commit (§4.3.4, P8-D11), with its tries in T7. Q2 stays open. |
| 0.1 | 2026-12-19 | First draft |
