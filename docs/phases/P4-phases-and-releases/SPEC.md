# P4 — Phases and releases: Specification

| | |
|---|---|
| **Status** | Ready v0.2 |
| **Phase** | P4, see [implementation plan §5](../../IMPLEMENTATION_PLAN.md#5-phases) |
| **Depends on** | P3 |
| **Branch** | `phase/p4-phases-and-releases` |
| **Handover** | [HANDOVER.md](HANDOVER.md) |

This document holds everything needed to implement the phase. Working on it shouldn't require reading the full specification or plan.

## 1. Goal

The steps around a phase's pull request and a release are defined where 0.1.0 left gaps. A pull request's links work on GitHub, each manual check says who makes it and when, CI runs once for a pull request, and a draft opened early is used rather than a second one. A release's last phase ends in a set order, its SPEC names the acceptance record's template, and a change asked for on seeing the release notes has its own path. The contract and the README describe every stop each review gate makes, and the handover's prompt describes the gates as conditions.

## 2. Requirements covered

The text of each requirement is quoted from [SPECIFICATION.md](../../SPECIFICATION.md) (version v0.9). This phase settles the feedback items `FB-5` (with `WF-9`), `FB-6` (`WF-10`), `FB-13` (`WF-12`), `FB-16` (`GT-5`), `FB-18` (`WF-14`, `WF-15`), `FB-21` (`DO-9`), `FB-23` (`RL-4`, `RL-5`), `FB-24` (`RL-6`) and `FB-27` (`WF-17`).

| ID | Requirement (quoted) | What this phase does for it |
|---|---|---|
| WF-9 | Links in a pull request's description are full addresses on the code host, never relative paths. | `handover`'s pull request template uses full addresses (P4-D1). CONTRACT.md §6 says so. |
| WF-10 | Each manual check in a phase SPEC says who makes it, Claude or the user, and when: before the pull request, or during its review. `handover` asks for the user's checks that come before the pull request, and waits for them (Q6). | The SPEC template's §6.2 shows the form (P4-D2), and `phase-docs` writes it. `handover` asks for the user's checks before the pull request and waits, and lists those for the review in the pull request. CONTRACT.md §7. |
| WF-12 | A phase SPEC agreed without changes keeps its version: its status changes to `Ready`, and its questions answered as their draft assumptions move to its answered table. Any other change raises the version. | `phase-docs`, after a review and with the `phase-spec` gate off (Q1). CONTRACT.md §1. |
| WF-14 | When the user agrees a phase SPEC and asks to start the phase in the same answer, `Ready` and `In progress` go into one commit. | `phase-docs` leaves the `Ready` commit to `phase-start`, whose first commit on `main` carries both. CONTRACT.md §7. |
| WF-15 | CI runs once for a phase's pull request: `handover` commits before opening it, and `phase-close` records the pull request's link on `main`. | `handover` commits and pushes the handover before it opens the pull request or marks it ready. `phase-close` records the link and CI's result. CONTRACT.md §6 and §7. |
| WF-17 | `handover` uses the phase's pull request when one is already open, such as a draft opened early so that CI runs while the phase is built. It updates the pull request's title and description and marks it ready for review, instead of opening another. The contract says a phase may open its pull request that way. | `handover` finds the open pull request, updates it and marks it ready. `phase-start` opens one as a draft when the SPEC says so. CONTRACT.md §6. |
| RL-2 | `release` builds and checks the artifact as CLAUDE.md's Release section says, takes its hashes, shows the notes before publishing, tags and publishes only with the user's go-ahead, then checks what was published. | `release` gets a step for a change asked for on seeing the notes (`RL-6`), and handles a release with no build, whose release is the tagged commit (P4-D4). |
| RL-4 | A release's last phase ends in this order: pull request, merge, `release`, then `phase-close`. Its SPEC's done criteria come in two groups, before and after the merge, and `phase-close` checks that the release is published before marking the phase `Done`. | CONTRACT.md §7 and §10. The SPEC template's two groups of done criteria (P4-D3). `handover` goes on to `release` after the merge; `phase-close` checks the release. |
| RL-5 | `phase-docs` names the acceptance record's template in the SPEC of a release's last phase. | `phase-docs` names it, and `phase-start` gives its path in the installed kit (Q2). CONTRACT.md §1. |
| RL-6 | When the user asks for a change to the repository on seeing the release notes, it goes through a pull request, and `release` starts again from its first step on the new commit. The user's agreement to the notes still counts if the notes and the artifact's hash are unchanged. | A step in `release`. CONTRACT.md §10. |
| GT-1 | Six review gates (`spec`, `plan`, `phase-spec`, `deviation`, `pr`, `skills`) are set in one line of CLAUDE.md, as `all`, `none` or a list. A session's prompt can change them for that session. | The handover's prompt says where the gates come from, and that it can change them for its session. `phase-start` reports the gates in force. |
| GT-5 | The README and the contract describe every stop a gate makes. `phase-spec` also stops before the next phase's documents are written. | CONTRACT.md §5's table lists every stop of each gate, and the README's table matches it. `phase-close` follows the `phase-spec` gate before the next phase's documents (P4-D5). |
| DO-9 | The handover's prompt describes each gate it mentions as a condition ("if the `deviation` gate is on"), never as if it were on. | The HANDOVER template's prompt (§4.2), and the prompts `phase-docs` writes from it. |
| DO-4, its part | The templates live in the kit, and projects don't copy them. | The fixed prompt reaches projects through the kit's template (`DO-9`). The acceptance record's template is read from the kit, not copied (Q2). P5 does the rest (`DO-8`). |
| WF-4, its part | `phase-docs` writes a phase's SPEC.md and HANDOVER.md, applies their review, and changes a SPEC during implementation. | `phase-docs`: a SPEC agreed without changes (`WF-12`), "ready and start" in one commit (`WF-14`), the manual checks' form (`WF-10`), and a release's last phase (`RL-4`, `RL-5`). P3 did `WF-16`. |
| WF-6, its part | `handover` ends a session: the checks from CLAUDE.md, the handover, commit and push. When the done criteria pass, it opens the pull request and waits for CI on its commit. | `handover`: full links (`WF-9`), the user's manual checks (`WF-10`), one CI run (`WF-15`), and a draft used (`WF-17`). P2 did the CI wait. |
| WF-7, its part | `phase-close` closes a merged phase on `main`, updates the pending-wiring register, and reviews what the phase taught. | `phase-close`: the release's check (`RL-4`), the pull request's link and CI's result (`WF-15`), and the `phase-spec` gate's stop (`GT-5`). P3 did `WF-11` and `WF-16`. |

### 2.1 Quoted from the specification and the plan

- **The feedback items** (docs/FEEDBACK.md; R1 is exam-practice-simulator's feedback round, built with 0.1.0):
  - `FB-5`: "The pull request's relative links lead to the wrong page on GitHub."
  - `FB-6`: "Unclear whether the user's manual checks come before or after the pull request." Decision: "each manual check says who makes it and when, as text (Q6)."
  - `FB-13`: "Unclear version when a SPEC is agreed without changes."
  - `FB-16`: "'Stop before each phase' doesn't map clearly to a gate." Decision: "no new gate. The README and the contract describe every stop of `phase-spec`, the one before the next phase's documents included."
  - `FB-18`: "A lot of process for a small project." Decision, in part (Q8): "one commit for "ready and start", and one CI run per pull request. A lighter path for small projects is deferred to specification §10."
  - `FB-21`: "The handover's prompt talks about the `deviation` and `pr` gates as if they were on."
  - `FB-23`: "Nothing says when a release's last phase is closed, since its release comes after the merge. No skill names the acceptance record's template."
  - `FB-24`: "No step for a change the user asks for when they see the release notes."
  - `FB-27`, from P1's close: "a phase may open [its pull request] earlier as a draft, so that CI runs while it works: CI runs only on pull requests and on `main`." Decision: "the contract says a phase may open its pull request early as a draft, and `handover` then updates that one and marks it ready, instead of creating another. Marking it ready starts no CI run, so `WF-15`'s one run holds."
- **Specification Q6:** a manual check says who makes it and when "as text at the start of each check in SPEC §6.2, such as "(User, before the pull request)"".
- **The gates today** (`GT-2`): "With a gate off, Claude takes its draft assumption or the smallest change, marks it `Assumed` or `To review`, and goes on." `GT-3`: "Some stops hold whatever the gates: a release, anything that can't be undone, dropping a requirement, a security or privacy change, spending money, filing kit feedback."
- **CONTRACT.md §5 today:** one row per gate, with what Claude does with it on and off. A paragraph, "Moving on", adds: "With a gate on, Claude also waits for the user before starting the step that gate reviews, unless the user has already asked it to go on: once the specification is agreed, the plan is written when the user asks. With the gate off, it goes straight on." The stops before a step are said only there, in general terms (`FB-16`). The README's table has one short line per gate.
- **The skills' stops today**, which §4.2's table describes:
  - `doc-review`: once the specification is agreed, it carries on with `plan-draft` if the `plan` gate is off; once the plan is agreed, with `phase-docs` if the `phase-spec` gate is off. Otherwise it says what comes next, and stops.
  - `phase-docs` stops after writing a SPEC with the `phase-spec` gate on, and on a contradiction with the `deviation` gate on.
  - `phase-start` never implements a draft.
  - `handover` leaves the merge to the user with the `pr` gate on.
  - `phase-close` stops at its skills review with the `skills` gate on. It goes on to the next phase's documents only "with the `phase-spec` gate off and an end-to-end run asked for".
- **A release today:**
  - `RL-1`: "A release's last phase records how each requirement the release adds or changes was checked, in its ACCEPTANCE.md."
  - CONTRACT.md §10: "A release's last phase records how each requirement the release adds or changes was checked, in its ACCEPTANCE.md, and ends with the `release` skill. Only the user's go-ahead tags and publishes it."
  - CONTRACT.md §1: ACCEPTANCE.md is written and changed by "that phase". No skill names its template, `templates/phase/ACCEPTANCE.md`.
  - `release` stops when CLAUDE.md's Release section is still the template's placeholder. It assumes a build that makes artifacts to copy and hash.
  - This repository's own Release section says "**Build:** none: the release is the tagged commit on `main`."
- **The contract's version** (`CT-2`): "It changes only when existing projects' documents would have to change to keep working with the skills." P4 changes no required section, ID, status or gate, so the contract stays at version 2 (P4-D6).
- **Checks after each change** (`CT-7`): "Every skill that changes a document runs `check_docs.py` and fixes every error before committing."
- **GitHub** (`NF-3`): "GitHub is the code host: pull requests, GitHub Actions, releases and issues, through `gh`."
- **Skills** (`NF-7`): "Skills cite the kit's files through `${CLAUDE_PLUGIN_ROOT}`, keep shell code in scripts, and contain no positional parameter such as a dollar sign followed by a digit."
- **Where a piece belongs** (specification §4.3):
  - Rule 1, the core test: "A piece belongs in the core kit only if it would read the same in a project on any stack, on any machine. It names no language, framework, build tool, test runner, device or vendor tool."
  - Rule 5, the seams: "The core reaches stack- and project-specific work only through named places: CLAUDE.md's Commands, Checks, Phase rules, Release and Environment sections, and skills that the project or a stack kit provides."
- **D-2:** "Every script is Python with its standard library only. `wait_ci.sh` becomes `wait_ci.py`."
- **D-9:** "CI runs on pull requests and on pushes to `main`." This repository's workflow runs on `pull_request` with GitHub's default events, which don't include marking a draft ready.
- **Plan §4, testing:** "Skills can't be unit-tested. Each phase that changes a skill tries it in a session that loads the kit being built, on a scratch project made with `SK-1`, and its handover says what was tried."
- **Plan §5.2, P4's done criterion:** "each changed skill is tried on a scratch project with the kit being built, a release's last phase included, up to its close; the checks pass."
- **Plan §6.1:** "From P3 on, sessions load the kit being built. […] In VS Code, the `phase-kit-dev` junction serves the main checkout's kit […]. P2 follows it there, since P4 waits for P2: with one phase at a time, the junction serves the branch being built."
- **CLAUDE.md's phase rules:** each phase names the feedback items it settles (above); "Contract first": "A phase that changes a section, an ID, a status or a gate changes CONTRACT.md first, then the templates, the skills that cite it and `check_docs.py`, all in the same phase"; a changed skill is tried with `try-kit` on a scratch project made from the templates, and the handover says what was tried; specification §4.3 decides where a piece belongs.

### 2.2 From earlier phases

From the "For later phases" sections of P1, P2 and P3, all `Done`. No pending wiring in plan §5.4 is for P4 or inside its scope: `W-2` is P6's.

- **Keep P2's and P3's lines in the skills P4 changes** (P3 handover, P3 SPEC §4.3.4; P2 handover, P2-D6):
  - The contract check, in `handover`, `phase-close`, `phase-docs` and `phase-start`: in `handover` it is step 1's first bullet.
  - `handover`: its "Scripts" line and the CI wait, `<python> -I "${CLAUDE_PLUGIN_ROOT}/scripts/wait_ci.py"`, run in the background, with `CI exit=0` meaning every run passed; the "For later phases" bullet in step 4.
  - `phase-close`: the SPEC §9 bullet that moves answered questions, and the "For later phases" bullet, in step 3; the destination "a later phase" in step 6.
  - `phase-docs`: the lessons from "For later phases" in step 4, and the new section in step 6.
- **Evidence for `WF-17`** (P2-D6, P3-D6): P2 and P3 both opened their pull request as a draft at their first task. At the end, each updated it with `gh pr edit --body-file`, then `gh pr ready`. Marking it ready started no CI run: P3's last commit, `ef496f0`, had one run, from the push.
- **Full links already used:** P2's and P3's pull requests linked the plan on `main`, and the SPEC and the handover on the phase branch, as full addresses.
- **Loading the kit being built** (P3 handover, P3-D7): a session whose skills came from the installed 0.1.0, or that loaded them before its folder was switched, stops on this repository's contract 2. Start a new session in a switched folder, or follow the checkout's SKILL.md in the session. The `phase-kit-dev` junction disappeared once between sessions: if a session in the main checkout lists no `phase-kit` skills, check the junction first.
- **Trying skills in a new session** (P2 and P3 handovers, `try-kit`): a `claude -p` session on a scratch project needs `--plugin-dir` and `--add-dir`, both `<checkout>/plugins/phase-kit`, or it can't read the kit's files outside its folder. It can't run a compound command, such as `python …; echo $?`: ask it for the output only, and check the exit code by running the command yourself. A `-p` session can't wait for an answer, so its prompt gives any go-ahead the skill will ask for, and says where to stop.
- **A skill being changed** (P3 SPEC §4.4): a session may load a skill that is half changed, so commit each skill's change whole.

## 3. Scope

### In scope

- CONTRACT.md:
  - §1: a SPEC agreed without changes keeps its version; the acceptance record's template.
  - §5: every stop of each gate, in its table.
  - §6: full links in pull requests, a pull request opened early as a draft, one CI run.
  - §7: the manual checks' form, "ready and start" in one commit, and the order at a release's end.
  - §10: the release's last phase, and a change asked for on seeing the notes.
- The phase SPEC template: §6.2, who makes each manual check and when; §8, two groups of done criteria for a release's last phase.
- The HANDOVER template's prompt, with each gate as a condition.
- The skills `handover`, `phase-close`, `release`, `phase-docs` and `phase-start`, for the requirements of §2.
- The README's gates section.
- Trying every changed skill on a scratch project with the kit being built, on a repository on GitHub (Q3), a release's last phase included, up to its close.

### Out of scope

- The kit feedback file, the `Kit feedback` line and its check, `project-init`, `plan-draft`'s link to the plan, the README's install check and a project's `.gitattributes`: P5.
- `check_docs.py` and its tests: no change (P4-D6).
- `doc-review` and `plan-draft`: their stops already match §4.2's table.
- Release 0.2.0: the plugin's version, the CHANGELOG, this repository's ACCEPTANCE.md, the specification's §4.2 and §6 (`W-2`), and moving exam-practice-simulator: P6.
- A lighter path for small projects: specification §10 (Q8).
- Deleting the try repository of Q3: only with Daniel's go-ahead, after P6 at the earliest.

## 4. Design

### 4.1 Packages and files owned

Changed, owned by this phase:

- `plugins/phase-kit/CONTRACT.md`: §1, §5, §6, §7 and §10. P5 changes §1 and §9 after P4.
- `plugins/phase-kit/templates/phase/SPEC.md`: §6.2 and §8.
- `plugins/phase-kit/templates/phase/HANDOVER.md`: the prompt.
- `plugins/phase-kit/skills/handover/SKILL.md`, `phase-close/SKILL.md`, `release/SKILL.md`, `phase-docs/SKILL.md` and `phase-start/SKILL.md`.
- `README.md`: the "Review gates" section. P5 and P6 change other sections later.

P4 runs alone: P2 and P3 are `Done`, and P5 starts after it. No other phase changes these files meanwhile. This repository's CLAUDE.md doesn't change.

### 4.2 Interfaces and data

The wording below is a suggestion. The files hold the final wording, and changing it needs no new SPEC version, as long as it says the same.

**CONTRACT.md §5's table:**

| Gate | With the gate on, Claude stops… | With the gate off, Claude… |
|---|---|---|
| `spec` | after each specification version that has open questions or proposals, until the user answers. | takes each draft assumption as the answer and accepts each proposal as written, marked `Assumed`, and goes on to the plan. |
| `plan` | once the specification is agreed, before writing the plan, until the user asks for it; then after each plan version that has open questions or proposals, until the user answers. | writes the plan, does for it what `spec` does for the specification, and goes on to the first phase's documents. |
| `phase-spec` | before writing a phase's documents, until the user asks for them: the first phase's once the plan is agreed, and the next phase's once a phase is closed. Then after writing or changing a phase SPEC, until the user agrees it is `Ready`. | writes them, sets the SPEC `Ready` with its draft assumptions marked `Assumed`, and goes on to implement it. |
| `deviation` | when something found during implementation contradicts a phase SPEC, the specification or the plan, before changing course. | makes the smallest change that keeps every requirement, through the usual flow (higher document first, new version), records it as a decision to review, and goes on. |
| `pr` | once a phase's pull request is open, until the user merges it. | merges it itself, once CI passes on its last commit and every done criterion passes, then closes the phase. In a release's last phase, `release` comes between the merge and the close, and still waits for the user's go-ahead. |
| `skills` | after the skills review at a phase's close, until the user picks which changes to make. | makes the changes to the project's own skills and CLAUDE.md that clearly save time later, and lists them for review. |

"Moving on" becomes one sentence under the table: "A stop before a step ends when the user asks for that step, which they can do in the answer that agrees the step before ("agreed; start P3")."

**CONTRACT.md §6, new bullets:**

- **Links in a pull request's description** are full addresses, `https://github.com/<owner>/<repo>/blob/<branch>/<path>`, never relative paths: GitHub resolves a relative link against the pull request's own page, where it leads nowhere.
- **A pull request opened early.** A phase may open its pull request as a draft once its branch has its first commit, so that CI runs on each push while it is built. Its SPEC says so. `handover` then updates that pull request and marks it ready for review, instead of opening another.
- **One CI run for the pull request.** `handover` commits and pushes the handover before it opens the pull request, or marks the draft ready, which starts no run. `phase-close` records the pull request's link and CI's result on `main`.

**CONTRACT.md §7:**

- Step 3.1 adds: "A SPEC agreed without changes keeps its version. When the user agrees it and asks to start the phase in the same answer, `Ready` and `In progress` go into one commit."
- Step 4 becomes: "**Release:** the release's last phase checks every requirement it adds or changes, in ACCEPTANCE.md, written from the kit's template. It ends in this order: its pull request, the merge, the `release` skill, then `phase-close`, which checks that the release is published before marking the phase `Done`. Its SPEC's done criteria come in two groups, before the merge and after it."
- A new paragraph beside "Measure first": "**Manual checks.** Each manual check in a SPEC's §6.2 starts with who makes it and when: `(User, before the pull request)`. `handover` asks for the user's checks that come before the pull request, and waits for them whatever the gates; those for the review go into the pull request's list for the reviewer."

**CONTRACT.md §10's last bullet** says the same order as §7's step 4, and a new bullet follows: "**A change on seeing the release notes:** a change to the repository goes through a pull request, and `release` starts again from its first step on the new commit. The user's agreement to the notes still counts if the notes and the artifact's hash are unchanged."

**The SPEC template's §6.2:**

```markdown
### 6.2 Manual checks

Each check starts with who makes it and when, then gives its steps and the expected result, naming the device or environment.

- **Who:** `Claude`, `User`, or `User and Claude`.
- **When:** `before the pull request`, or the task that makes it (`T3`); or `during the review`. In a release's last phase, also `after the merge`: the release's own checks, which `release` makes.

`handover` asks for the user's checks before the pull request, and waits for them. Those during the review go into the pull request's list for the reviewer.

- **(User, before the pull request)** <steps, device or environment, expected result>
```

**The SPEC template's §8:**

```markdown
## 8. Done criteria

The checks that must all pass before the phase is merged. A release's last phase adds a second group, after the merge; other phases leave it out.

- [ ] All tasks done
- [ ] The checks in CLAUDE.md pass locally, and CI passes
- [ ] The manual checks pass on the devices they name
- [ ] HANDOVER.md is up to date, with every decision and the pending wiring left for later

**After the merge** (a release's last phase only; `phase-close` checks them before it marks the phase `Done`):

- [ ] `release` published vX.Y.Z and checked what was published
- [ ] The install or upgrade check in CLAUDE.md's Release section passes
```

**The HANDOVER template's prompt:**

```text
Start or continue phase PN (<Phase name>) of <project>.

1. Use the phase-kit:phase-start skill for PN. Read only docs/phases/PN-<name>/HANDOVER.md and SPEC.md; they contain everything needed.
2. Carry on from "Next steps" in the handover. Work through the tasks in SPEC.md §7 in order, on branch phase/pN-<name>. Commit after each task, once the checks pass.
3. Follow SPEC.md. The review gates are those in CLAUDE.md's Process section, unless this prompt changes them for this session. If something in SPEC.md is wrong or unclear: if the deviation gate is on, stop and ask me before changing course; if it is off, make the smallest change that keeps every requirement, and mark it To review. Record every decision or deviation in the handover.
4. <Notes for this phase or the next session: a device that must be connected, fakes to use, a question waiting for an answer, …>
5. Before the session ends, or once all tasks are done, use the phase-kit:handover skill. When the done criteria pass, it opens the pull request. If the pr gate is on, wait for me to merge it; if it is off, the skill merges it once CI passes, and closes the phase.
```

In a release's last phase, `phase-docs` ends point 5 with: "After the merge: the phase-kit:release skill, which waits for my go-ahead, then phase-kit:phase-close."

**`handover`'s pull request body,** first part, with `<owner>/<repo>` from `gh repo view --json nameWithOwner -q .nameWithOwner`:

```markdown
## Goal

PN of the [implementation plan](https://github.com/<owner>/<repo>/blob/main/docs/IMPLEMENTATION_PLAN.md): <goal, from SPEC §1>. Details: [SPEC.md](https://github.com/<owner>/<repo>/blob/phase/pN-<name>/docs/phases/PN-<name>/SPEC.md) · progress and decisions: [HANDOVER.md](https://github.com/<owner>/<repo>/blob/phase/pN-<name>/docs/phases/PN-<name>/HANDOVER.md).
```

"Left for the reviewer" lists the SPEC §6.2 checks marked "during the review".

**The README's gates table:**

| Gate | Claude stops for you… |
|---|---|
| `spec` | after each specification version with open questions or proposals |
| `plan` | before writing the plan, and after each plan version with open questions or proposals |
| `phase-spec` | before writing each phase's documents, and after each phase SPEC is written or changed, until you agree it |
| `deviation` | when the work contradicts a SPEC, the plan or the specification, before changing course |
| `pr` | at each pull request: you merge it |
| `skills` | at each skills review after a phase |

### 4.3 Behaviour

#### 4.3.1 The contract

- **§1, Documents:** ACCEPTANCE.md is written by "the release's last phase, from the kit's template `templates/phase/ACCEPTANCE.md`, which its SPEC names" (`RL-5`).
- **§1, Versions:** "A phase SPEC agreed without changes keeps its version: only its status changes to `Ready`" (`WF-12`, Q1).
- **§5:** the table of §4.2, the "Moving on" sentence, and the rest as now: the session's prompt, "Always a stop", "Assumed answers are findable", "Running end to end".
- **§6, §7 and §10:** as §4.2 says.
- **The version** stays 2, and §12 gets no row (P4-D6).

#### 4.3.2 The templates

- **SPEC.md:** §6.2 and §8 as §4.2 shows.
- **HANDOVER.md:** the prompt as §4.2 shows.
- `tests/sample_project.py` fills neither §6.2, §8 nor the prompt, so it needs no change. `check_docs.py --templates` and the tests still pass.

#### 4.3.3 `handover`

The steps, in their new order:

1. **The checks,** as now, with P3's contract check first.
2. **Push decisions up,** as now.
3. **Is the phase complete?** Every done criterion in SPEC §8 passes, apart from those that need the pull request itself. In a release's last phase, only the group before the merge counts. If it is complete:
   - **The user's checks first** (`WF-10`): list each of the user's checks in SPEC §6.2 that comes before the pull request, or at one of the phase's tasks, and whose result the handover doesn't hold yet. Ask the user to make them, and stop until they report. With every gate off, still wait: only the user can make them. Record each result in the session log.
   - **Find the pull request** (`WF-17`): `gh pr list --head phase/pN-<name> --state open --json number,url,isDraft`.
4. **Update HANDOVER.md,** as now, but before the pull request opens (`WF-15`):
   - **Status,** for a complete phase: `In progress: all tasks done; pull request [#N](<url>)`, when one is open already, or `In progress: all tasks done; the pull request opens from this commit`.
   - **Current state:** what the checks found. CI's result on the pull request isn't known yet: `phase-close` records it.
   - The other bullets as now, P3's "For later phases" included.
5. **Check, commit and push,** as now. A push to a branch with an open pull request starts CI; one with no pull request starts none.
6. **Open the pull request,** if the phase is complete:
   - Write the body (§4.2, full links) to a file outside the repository.
   - **None open:** `gh pr create --base main --head phase/pN-<name> --title "PN: <phase name>" --body-file <file>`. CI runs on the commit of step 5.
   - **A draft opened early:** `gh pr edit <N> --title "PN: <phase name>" --body-file <file>`, then `gh pr ready <N>`. CI already runs on the commit of step 5, from its push; marking it ready starts no run.
   - **Wait for CI,** with P2's line, unchanged. If a run fails, fix the cause on the branch, update the handover, commit and push, and wait again.
7. **The merge, by the `pr` gate,** as now. With the gate off, after the merge: in a release's last phase, `release`, then `phase-close`; otherwise `phase-close` (`RL-4`).
8. **Report to the user,** as now, with the pull request's link and CI's result.

#### 4.3.4 `phase-close`

- **Step 1, a release's last phase** (`RL-4`): its SPEC §8 has the group "After the merge" (P4-D3). After the merge, check the release too: `gh release view vX.Y.Z --json tagName,isDraft,isPrerelease,publishedAt`, with X.Y.Z from plan §5.1's Release column. If it isn't published, stop: `release` comes first, with the user's go-ahead, then `phase-close`.
- **Step 3, the documents:**
  - SPEC §8: tick both groups.
  - HANDOVER.md's Current state: the pull request's link and CI's result on its last commit, which the handover on the branch couldn't record (`WF-15`). In a release's last phase, also the release: its tag and date.
- **Step 8, what comes next** (`GT-5`, P4-D5):
  - **`phase-spec` gate on:** report the phases that can start, and stop. The next phase's documents are written when the user asks.
  - **Off:** carry on with `phase-docs` for the first phase in plan §5.1 that can start.

#### 4.3.5 `release`

- **Before:** the release's last phase's pull request is merged. `phase-close` comes after this skill, and checks that the release is published (`RL-4`).
- **No build** (P4-D4): when CLAUDE.md's Release section says the release has no build, the release is the tagged commit. Steps 1 and 2 run the Release section's checks on `main`; step 3 is skipped; the notes have no "Verifying" section; step 5's `gh release create` has no files; step 6 checks the release is published, with no assets to compare.
- **Step 4, the notes,** gains a third answer besides "Publish as shown" and "Change the notes first" (`RL-6`):
  - **A change to the repository** (the code, a document, the version): stop the release. The change goes through a pull request, as a small fix (CONTRACT.md §6), and CI passes on `main`. Then start again from step 1 on the new commit.
  - **The agreement still counts** if the new notes and the artifact's hash are the same as those the user agreed to: go on to step 5 without asking again. With no build, the notes alone decide. Otherwise, show the notes again.
- **Step 8, after recording it:** in a release's last phase, `phase-close` closes the phase next.

#### 4.3.6 `phase-docs`

- **Step 5, writing SPEC.md:**
  - **Manual checks** (`WF-10`): each starts with who and when, as the template's §6.2 says (P4-D2).
  - **A release's last phase** (P4-D3): the last phase of its release in plan §5.1, on which no other phase of that release depends. Its §8 has both groups. Its §4.1 names ACCEPTANCE.md, written from phase-kit's template `templates/phase/ACCEPTANCE.md` (`RL-5`, Q2), and a task writes it. Its manual checks include the acceptance checks `A1`, … that ACCEPTANCE.md records.
- **Step 6, writing HANDOVER.md:** the prompt from the template. In a release's last phase, point 5 also says what follows the merge (§4.2).
- **Step 9, the `phase-spec` gate off** (`WF-12`, P4-D8): take every draft assumption before step 8's commit. The SPEC is committed once, as `Ready v0.1`, its answers starting `Assumed:`, and the plan's status is `Ready`. Then go on with `phase-start`.
- **After the review:**
  - **Agreed without changes** (`WF-12`, Q1): every question answered as drafted, and nothing else changed. The questions move to §9.1 with their draft assumptions as decisions, the status becomes `Ready vX.Y` with the same version, and the change log gets no row.
  - **Any other change** raises the version, with a change-log row, as now.
  - **Agreed, and the phase starts in the same answer** (`WF-14`): don't commit `Ready` on its own. `phase-start`'s first commit on `main` carries the SPEC's status, the plan's `In progress` and any change the review made.

#### 4.3.7 `phase-start`

- **Step 1:** when this session made the SPEC `Ready` and the phase starts now, step 3's commit carries that change (`WF-14`).
- **Step 3.2, the first session:** in plan §5.1, the status becomes `In progress`. With an uncommitted `Ready` SPEC, one commit holds both: `PN spec vX.Y ready; PN in progress`. Otherwise: `PN in progress`.
- **After step 4, a draft pull request** (`WF-17`): if SPEC.md says the pull request opens early, open it once the branch has its first commit: `gh pr create --draft --base main --head phase/pN-<name> --title "PN: <phase name>" --body "<goal, from SPEC §1>. Draft: in progress."`. `handover` fills in its description at the end.
- **Step 5, what the phase needs:** when SPEC.md names one of the kit's templates, such as the acceptance record's, give its path: `${CLAUDE_PLUGIN_ROOT}/templates/<path>` (Q2).
- **Step 6, the report:** the review gates in force, from CLAUDE.md or as the session's prompt changed them (`GT-1`).

#### 4.3.8 The README

- The gates table of §4.2.
- The sentence on stops that hold whatever the gates matches `GT-3`: tagging or publishing a release, anything that can't be undone, dropping a requirement, security or privacy changes, spending money, and filing kit feedback. It also says that a manual check that is the user's waits for them.

#### 4.3.9 Trying the skills

With `try-kit` (`SK-1`), on Plant Water, the sample project `tests/sample_project.py` builds from this branch's templates. Its plan has P1 `Done`, P2 `In progress` and P3 `Planned`, all for release 1.0, with P3 its last phase. The project is pushed to the try repository of Q3, with a CI workflow of one quick job, so that the CI wait has a run. Each step runs in a new session that loads this branch's kit, whose prompt gives the gates for that session and any go-ahead.

**T6, a phase from its documents to its close:**

1. **P2 finished, with a draft:** P2's SPEC gets a check "(User, before the pull request)", and says its pull request opens early. `phase-start` creates P2's branch, which the sample project doesn't have, and opens the draft (`WF-17`). A session makes P2's tasks done with small stand-in files, and runs `handover`.
   - It asks for the user's check and stops (`WF-10`). The next session gives the result.
   - It commits the handover, then updates the draft and marks it ready (`WF-15`, `WF-17`).
   - The pull request's last commit has one CI run, and its description's links open the right pages (`WF-9`).
   - With the `pr` gate off for that session, it merges the pull request and goes on to `phase-close`.
2. **P2 closed:** `phase-close` records the pull request's link and CI's result on `main`. With the `phase-spec` gate on for that session, it stops before P3's documents (`GT-5`).
3. **P3's documents:** `phase-docs` writes P3's SPEC as the release's last phase: two groups of done criteria, ACCEPTANCE.md and its template named, the prompt's point 5 (`RL-4`, `RL-5`, `DO-9`). The next session agrees it without changes and asks to start it: the SPEC keeps v0.1, and one commit on `main` holds `Ready` and `In progress` (`WF-12`, `WF-14`). `phase-start` gives the template's path (Q2).

**T7, a release's last phase up to its close:**

1. **P3 finished:** a session writes ACCEPTANCE.md from the template, and CLAUDE.md's Release section, with no build. `handover` commits, then creates the pull request, which gets one CI run (`WF-15`). With the `pr` gate on, it stops.
2. **The merge,** made in the try repository.
3. **`phase-close` before the release** stops: `release` comes first (`RL-4`).
4. **`release` 1.0.0, with no build** (P4-D4). On seeing the notes, the session asks for a change to the README. It stops; the change goes through a pull request; `release` starts again on the new commit, and the agreement still counts, the notes being unchanged (`RL-6`). Then it tags, publishes and checks what was published.
5. **`phase-close`** finds the release published, ticks both groups and marks P3 `Done`.

Each step's result, the commits and the CI runs counted with `gh run list --commit <sha>`, goes into the handover's session log.

### 4.4 Dependencies

- **Software:** none new. Python's standard library, git and `gh`, as now.
- **From P2:** `wait_ci.py`, which `handover` starts as now.
- **From P3:** the "For later phases" section, the contract check, and `check_docs.py`, unchanged.
- **From P1:** `tests/sample_project.py`, `try-kit` and CI's six jobs.
- **The kit that drives P4's sessions:** P4 is built in the main checkout, on its branch. The folder is switched to `phase-kit-dev`, whose junction serves the main checkout's working copy, so sessions load this branch's kit (plan §6.1). A new session, or `/reload-plugins`, picks up a changed skill.
- **The try repository** (Q3), for T6 and T7.

### 4.5 Decisions made in this phase

| ID | Decision | Reason |
|---|---|---|
| P4-D1 | In a pull request's description, the plan and the specification link to `main`, and the phase's own files to the phase branch. `<owner>/<repo>` comes from `gh repo view`. | The reviewer reads what the pull request merges. P2 and P3 already linked this way. |
| P4-D2 | A manual check's who is `Claude`, `User`, or `User and Claude`. Its when is `before the pull request`, a task of the phase (`T3`, which comes before it too), or `during the review`. In a release's last phase, `after the merge` names the release's own checks. | P3 named tasks, which are more precise. `RL-4` puts the release after the merge. |
| P4-D3 | A release's last phase is the last phase of its release in plan §5.1. `phase-docs` gives its SPEC the group "After the merge", and `handover` and `phase-close` know the phase by that group. | The SPEC is what a session of the phase reads; the plan's Release column says which phases a release holds. |
| P4-D4 | `release` handles a release with no build, when CLAUDE.md's Release section says so: the release is the tagged commit, with no artifact and no hash. | `RL-2`'s "as CLAUDE.md's Release section says". This repository releases that way, and P6 releases 0.2.0 with this skill. |
| P4-D5 | With the `phase-spec` gate off, `phase-close` carries on with the next phase's documents, without waiting for an end-to-end run to be asked for. | CONTRACT.md §5: with a gate off, Claude goes straight on. `GT-5` makes the stop before the next phase's documents the `phase-spec` gate's. |
| P4-D6 | The contract stays at version 2, and `check_docs.py` and its tests don't change. P4 adds no tests, so it has no deliberate bugs to run. | No required section, ID, status or gate changes, and no existing project's documents must change (`CT-2`). The tests still check the changed templates. |
| P4-D7 | P4's pull request opens as a draft at T1. At the end, the `handover` that T3 changes updates it and marks it ready: its first use. | As in P2 and P3: CI runs on each task's push. |
| P4-D8 | With the `phase-spec` gate off, `phase-docs` takes its assumptions before its first commit, so the SPEC is committed once, as `Ready v0.1`. | `WF-12`: taking the draft assumptions changes nothing in the SPEC. One commit instead of two, as `WF-14` does for a SPEC the user agrees. |

## 5. Security and privacy

- No new script, dependency or permission, and no new kind of network access (plan §3): `gh` and git, as now.
- **The try repository** (Q3) is new, on Daniel's account. Claude makes it, with the go-ahead Daniel gave in this SPEC's review. It is private and holds only Plant Water's invented data. The tries push, open pull requests, merge, tag and publish only there. Nothing there is deleted without his go-ahead, whatever the gates (`GT-3`). Its CI job takes seconds of GitHub's free minutes.
- Full links in a pull request carry the repository's address, which its page shows anyway.
- `release` still never prints a secret or puts one in a command line, a file or a commit.

## 6. Testing

### 6.1 Automated tests

No new tests (P4-D6). The changed templates are checked by the existing ones.

| Test | Type | Covers |
|---|---|---|
| `test_check_docs.py`: the templates pass `--templates`, with the changed SPEC and HANDOVER templates | unit | `CT-6` |
| The sample project, built from the changed templates, passes with no error or warning, with LF and with CRLF | unit | `KD-1` |
| CI, all six jobs | CI | `NF-4` |

### 6.2 Manual checks

- **(Claude, before the pull request)** T6's tries (§4.3.9) show:
  - `phase-start` opens P2's draft; `handover` asks for the user's check and waits, commits the handover before it marks the draft ready; the draft's last commit has one CI run; every link in its description opens the right page (`WF-9`, `WF-10`, `WF-15`, `WF-17`).
  - `phase-close` records the pull request's link and CI's result, and stops before P3's documents with the `phase-spec` gate on (`WF-15`, `GT-5`).
  - P3's SPEC has the two groups and names the template; its prompt describes the gates as conditions; agreed without changes, it keeps v0.1, and one commit holds `Ready` and `In progress`; `phase-start` gives the template's path (`RL-4`, `RL-5`, `DO-9`, `WF-12`, `WF-14`).
- **(Claude, before the pull request)** T7's tries show:
  - `handover` creates P3's pull request after its commit, with one CI run (`WF-15`).
  - `phase-close` stops before the release (`RL-4`).
  - `release` with no build: the change asked for on seeing the notes goes through a pull request, the release starts again, and the agreement still counts (`RL-2`, `RL-6`, P4-D4).
  - `phase-close` closes P3 once the release is published (`RL-4`).
- **(Claude, before the pull request)** The checks in CLAUDE.md pass, and CI's six jobs pass on the pull request.
- **(User, during the review)** Daniel reads CONTRACT.md §5 and the README's gates section, and agrees they describe every stop each gate makes (`GT-5`).
- **(User, during the review)** P4's own pull request: its links open the right pages, and its last commit has one CI run (`WF-9`, `WF-15`).

## 7. Tasks

In order. Each task takes one working session or less. Nothing needs measuring first: `gh pr ready` starting no CI run was seen in P2 and P3.

| ID | Task |
|---|---|
| T1 | CONTRACT.md: §1, §5, §6, §7 and §10 (§4.3.1). Push the branch, and open the pull request as a draft (P4-D7). |
| T2 | The templates: the SPEC template's §6.2 and §8, and the HANDOVER template's prompt (§4.3.2). The tests and `check_docs.py --templates` pass. |
| T3 | `handover` (§4.3.3). |
| T4 | `phase-close` and `release` (§4.3.4, §4.3.5). |
| T5 | `phase-docs` and `phase-start` (§4.3.6, §4.3.7), and the README (§4.3.8). |
| T6 | The try repository, made with `gh repo create davamix/phase-kit-try --private` (Q3). `try-kit` on it: a phase from its documents to its close (§4.3.9). |
| T7 | `try-kit`: a release's last phase up to its close (§4.3.9). |
| T8 | The handover, with the `handover` of T3: P4's draft updated and marked ready (P4-D7), with one CI run on its last commit. |

## 8. Done criteria

The checks that must all pass before the phase is merged.

- [ ] All tasks done
- [ ] The checks in CLAUDE.md pass locally, and CI's six jobs pass on the pull request
- [ ] Each changed skill was tried with `try-kit` on the try repository, a release's last phase included up to its close, and the handover says how
- [ ] The manual checks of §6.2 pass, the user's before the pull request included
- [ ] P4's pull request is its draft, updated and marked ready by the changed `handover`
- [ ] CLAUDE.md is within its budget
- [ ] HANDOVER.md is up to date, with every decision, the pending wiring and the "For later phases" items

## 9. Open questions

| # | Question | Draft assumption |
|---|---|---|

### 9.1 Answered questions

| # | Question | Decision |
|---|---|---|
| Q1 | A review that answers every question as drafted, and changes nothing else: is the SPEC "agreed without changes" (`WF-12`)? | Yes. The questions move to §9.1 with their draft assumptions as decisions, as `phase-close` moves them (`WF-11`), and the status becomes `Ready` with the same version and no change-log row. Any other change, a different answer included, raises the version. With the `phase-spec` gate off, the SPEC becomes `Ready v0.1`, its answers starting `Assumed:` (P4-D8). Specification v0.9 says so in `WF-12`. |
| Q2 | How does a session of a release's last phase find the acceptance record's template (`RL-5`)? A SPEC is a plain file, so it can't use `${CLAUDE_PLUGIN_ROOT}`, and a full path to the installed kit would put a machine's folders into the repository. | The SPEC names phase-kit's `templates/phase/ACCEPTANCE.md`, and `phase-start`, which starts every session, gives its path from `${CLAUDE_PLUGIN_ROOT}`. |
| Q3 | Where does P4 try the steps that need GitHub: pull requests, CI, merges and a release? A scratch project in a temporary folder has no remote. | In a private repository on Daniel's account, `davamix/phase-kit-try`, which Claude makes at T6 with `gh repo create --private`, with Daniel's go-ahead from this review. Plant Water is pushed there with a CI workflow of one quick job. Its merges, tags and releases are tests. It stays for P6's run of the whole lifecycle, and nothing there is deleted without Daniel's go-ahead. |

## 10. Change log

| Version | Date | Changes |
|---|---|---|
| 0.2 | 2026-12-11 | Review: agreed, Ready. Q1 to Q3 answered as drafted. Specification v0.9 records Q1 in `WF-12`, quoted here. Q3: Claude makes the try repository at T6, with Daniel's go-ahead. |
| 0.1 | 2026-12-11 | First draft |
