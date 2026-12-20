# P10 — Releases, and the scripts: Specification

| | |
|---|---|
| **Status** | Ready v0.4 |
| **Phase** | P10, see [implementation plan §5](../../IMPLEMENTATION_PLAN.md#5-phases) |
| **Depends on** | P6, P8, P9 |
| **Branch** | `phase/p10-releases-and-scripts` |
| **Handover** | [HANDOVER.md](HANDOVER.md) |

This document holds everything needed to implement the phase. Working on it shouldn't require reading the full specification or plan.

## 1. Goal

Before a release is published, the user sees what nobody has reviewed yet, and whether the version fits what is new. After it, the tag and the published notes are checked, and the record says so. The scripts give their results whole: every assumed item, every bug's line, and a merge's conflict markers. No project's repository gets personal data or secrets, and a brief goes into one only where the user knows what that means. What P9's tries found is fixed before P11's acceptance run uses it.

## 2. Requirements covered

The text of each requirement is quoted from [SPECIFICATION.md](../../SPECIFICATION.md) (version v0.24). This phase settles the feedback items `FB-52`, `FB-58`, `FB-60`, `FB-66` to `FB-69`, `FB-74`, `FB-93` to `FB-98`, `FB-107`, `FB-115` to `FB-117`, `FB-119` to `FB-122` and `FB-124` to `FB-127`; §2.1 says what each one found.

| ID | Requirement (quoted) | What this phase does for it |
|---|---|---|
| CT-6 | `check_docs.py --templates` checks the kit's own templates against the contract, and `--list-assumed` lists what was taken without review, each item whole. | Each item whole (§4.3.1). The rest is 0.1.0's. |
| CT-7 | Every skill that changes a document runs `check_docs.py` and fixes every error before committing. | `release` runs it on its record (§4.3.3). P7 did `phase-docs`. |
| CT-10 | `check_docs.py` reports an error for each line that starts with a merge's conflict marker, `<<<<<<<` or `>>>>>>>`. | `check_docs.py` (§4.3.1). |
| DO-5 | The specification comes before the plan, and the plan before a phase SPEC. A change is made in the highest document it touches, then flows down. | `doc-review`: a review of the plan that opens a question about the specification (§4.3.5). |
| DO-16 | A date in a project's documents is the user's local date, a merge's and a release's included, though GitHub gives those in UTC. | A release's date, in `release` and `phase-close` (§4.3.3, §4.3.6). P8 did the rule and a merge's date. |
| LS-6 | The kit feedback file is optional, and on by default. `project-init` asks whether to keep it, and CLAUDE.md's Process section records the answer, `Kit feedback: on` or `off`. The user can change it at any time. With it off, no skill writes the file or proposes kit feedback. Words after `on` count too: with "on, no issues", or the like, `phase-close` reviews the file and offers to file nothing. In a project whose CLAUDE.md doesn't say, such as one started with 0.1.0, the first skill that would add an item asks, and records the answer; until then, nothing is written. | The CLAUDE.md template's Git section, which named the file whatever the line says (§4.2). The rest is built. |
| NF-5 | No project's repository, public or private, gets personal data or secrets: not in CLAUDE.md, nor in any other committed file. Secrets go where the project's stack keeps them, such as a `.env` file. Personal data that the project needs goes into a file of its own, which a session creates when the user asks. Git ignores both. Examples and test data use the specification's example. The one exception is a brief that the user chooses to keep in a private project (`WF-33`). | The rule, in CONTRACT.md §6 and the CLAUDE.md template, and every place in the kit that limits it to a public project (§4.2). A tool's path with no user's name in it (§4.3.4). |
| RL-1 | A release's last phase records how each requirement the release adds or changes was checked, in its ACCEPTANCE.md. A check still to come is recorded as such (`Waits for A8`), and a requirement discarded before the release is named under the table. | The ACCEPTANCE template (§4.2). |
| RL-2 | `release` builds and checks the artifact as CLAUDE.md's Release section says, takes its hashes, shows the notes before publishing, tags and publishes only with the user's go-ahead, then checks what was published. | `release`: which steps the go-ahead is for (§4.3.3). The rest is 0.2.0's. |
| RL-7 | After publishing, `release` checks that the tag on GitHub is on the commit it built, and that the published notes are the agreed ones. | `release` step 6 (§4.3.3). |
| RL-8 | When a session ends between the release notes and the user's go-ahead, the next one starts `release` from its first step, and shows the notes again. | `release`, "Before" and step 4 (§4.3.3). |
| RL-9 | A project's first release, with no earlier one to install it over, is tried as a clean install, its first run included. | `release` step 7 (§4.3.3). |
| RL-10 | Before the go-ahead, `release` shows the user, with the notes, every item taken without review, as `--list-assumed` gives them. | `release` step 4 (§4.3.3). |
| RL-11 | `release` compares the version asked for with what the notes say is new: a minor version for new features, a patch for fixes only. It says when they don't fit, and the user decides. | `release` step 4 (§4.3.3). |
| RL-12 | `release` adds the release to the specification's Releases row after the earlier entries, separated by a comma, and leaves those as they are. In the last phase's handover, the next step becomes `phase-close`. | `release` step 8 (§4.3.3). |
| RL-13 | The release notes link the acceptance record at the release's tag, and on `main` too, where the results of the checks made after publishing are. | `release`'s notes template (§4.3.3). |
| TE-1 | A new test that passes on its first run is shown able to fail with deliberate bugs, one at a time, each file restored byte for byte, and the handover records which tests caught each bug. | `deliberate-bugs`: where the bugs are recorded, and an exception that the bug causes (§4.3.2). |
| TE-14 | The runner also writes its results to a file in its output folder, beside the logs, so a long run's aren't lost when the console cuts them off. | `deliberate_bugs.py`, and the skill that names the file (§4.3.2). |
| WF-1 | `project-init` turns a brief into specification v0.1, CLAUDE.md and a README. It asks, in one round, only what the brief leaves open, and whether to keep a kit feedback file (`LS-6`). It lists the remaining open points as questions with draft assumptions. Its report lists the interface texts that Claude worded in specification §6, for the user to read: they are fixed wording once the specification is agreed. | Its last sentence, in `project-init`'s report (§4.3.4). |
| WF-2 | `doc-review` applies a review round to the specification or the plan: answers, accepted, changed and discarded proposals, new requirements, a new version and change-log row, committed to `main`. | `doc-review`: the search for an answered question's ID (§4.3.5). |
| WF-7 | `phase-close` closes a merged phase on `main`, updates the pending-wiring register, and reviews what the phase taught. When every phase in the plan is `Done`, it says so, and that the next release starts with `doc-review`. | `phase-close`: the closing entry's date, and CI's result with its commit (§4.3.6). |
| WF-16 | Each HANDOVER.md has a "For later phases" section: what the phase leaves for a later one, such as a decision, a limit, something left out of scope or a pitfall, each with the phase it is for and a link to the exact place that says more. An item holds what a later phase couldn't learn from the code, the tests, CLAUDE.md or a project skill, and it names the phases when the plan has them, or `Any`. `handover` adds items as they come up, and `phase-close` completes the section before closing the phase. It also carries on what the phase took from earlier ones, in its SPEC §2.2, and still holds for a later phase. In the sections of the other `Done` phases, it corrects or removes each item that the closed phase's work makes untrue, and its report names them. `phase-docs` takes a new phase's items from this section of every `Done` phase, instead of searching their other sections (Q7). It names each phase that is merged but not closed yet and, with the `phase-spec` gate on, offers to close it first. While that phase stays open, it takes the items that its section already has on `main`, and says in the SPEC that they may be incomplete. | Its sentence on the sections of the other `Done` phases, in CONTRACT.md §9 and `phase-close` (§4.2, §4.3.6). P3, P8 and P9 did the rest. |
| WF-32 | In a public project, or one treated as public, `project-init` leaves a brief given as a file out of its commit, and its report says so. The file stays in the folder, where no later commit picks it up, until the user asks to commit it. In a private project, it is committed with the rest, unless the user asks to leave it out (`WF-33`) or nobody can answer: then it stays out too, and the report says how to add it. | `project-init` steps 1, 8 and 9 (§4.3.4, Q2). |
| WF-33 | Before its first commit, `project-init` tells the user what it does with a brief given as a file (`WF-32`). In a private project, it warns that the repository's history would show the brief if the repository is made public later, and offers to leave it out. | `project-init` step 2 (§4.3.4, Q1). |

### 2.1 Quoted from the specification and the plan

- **The feedback items** (docs/FEEDBACK.md), summarised, with the decisions agreed:
  - `FB-52`: `deliberate_bugs.py` prints its results only to the console, so a long run's can be cut off. It also writes them to a file beside the logs.
  - `FB-58`: the acceptance record has no result for a check still to come, and no place for a discarded requirement. They are `Waits for An`, and a line under the table.
  - `FB-60`: `release` step 6 doesn't check which commit the tag is on, or that the published notes are the agreed ones. `gh` gives `main` as the release's target, whatever the tag's commit.
  - `FB-66`: `release` doesn't say that its steps 1 to 4 may run before the go-ahead. "They publish nothing. The go-ahead is for step 5."
  - `FB-67`: when a session ends before the go-ahead, the notes go with its scratch folder. "Nothing is stored. The next session starts from step 1 and shows the notes again."
  - `FB-68`: `release` step 7 has no case for a first release. It is tried as a clean install, with its first run.
  - `FB-69`: `release` doesn't show the items still to review. It shows them with the notes: "the last chance before publishing".
  - `FB-74`: `--list-assumed` cuts each item at 200 characters. Each is printed whole.
  - `FB-93`: `check_docs.py` passes a document that still has a merge's conflict markers, and CONTRACT.md §6 and §12 have sessions settle conflicts, then trust this check.
  - `FB-94`: nothing says how to separate two entries of the Releases row. A comma does, and earlier entries stay as they are.
  - `FB-95`: the notes link the acceptance record at the tag, where a check made after publishing can only say that it waits. They link it on `main` too.
  - `FB-96`: between `release` and `phase-close`, the last phase's handover still gives `release` as its next step. `release` makes it `phase-close`.
  - `FB-97`: `release` doesn't compare the version asked for with what is new. It does, says when they don't fit, and the user decides.
  - `FB-98`: `release` step 8 doesn't run `check_docs.py` on what it records.
  - `FB-107`: the bugs go into the session's entry in the log, under their task. An exception that the bug itself causes is a catch, whichever exception the test expected.
  - `FB-115`: `project-init` commits the brief as it is. In a public project it stays out of the commit, listed in git's local exclude file. "A public history can't be taken back, and a check for personal data can miss something."
  - `FB-116`: step 5 asks for the tools "with their paths". A path only for a tool that isn't on PATH, with the user's folder written as `~`.
  - `FB-117`: the texts that Claude words in specification §6 are fixed once agreed, and nobody is asked to read them. The report lists them. No Source column there: that would change the contract's version.
  - `FB-119`: the CLAUDE.md template's Git section names the kit feedback file with kit feedback off too. It stops naming it: the file's own text says that it goes to `main`.
  - `FB-120`: links to an answered question still lead to the open ones, and text can still say "proposed". `doc-review`'s search covers them. No check in `check_docs.py`.
  - `FB-121`: a review of the plan can open a question about the specification. It goes into the specification first, in a version of its own, and while it is open, the `spec` gate decides what comes next, even when the plan is agreed.
  - `FB-122`: the closing session-log entry has today's date. The handover's Status keeps the merge's.
  - `FB-124`: `gh pr checks` doesn't say which commit the checks ran on. `gh pr view <N> --json headRefOid,statusCheckRollup` gives both.
  - `FB-125`: nobody corrects a "For later phases" row that a later phase's work makes untrue. `phase-close` reads that section in the handovers of the other `Done` phases, and corrects or removes each row that its phase made untrue.
  - `FB-126`: only a public project gets the rule against personal data and secrets, and nothing says where they go instead. The rule holds for every project. "The stack's entries in `.gitignore` stay with P1 or a stack kit, as now."
  - `FB-127`, found by this phase's T7: Claude Code refuses git's local exclude file to a session with nobody to ask, so the brief isn't protected. Then its line goes into `.gitignore` (Q4).
- **Specification §4.3,** rule 1: "A piece belongs in the core kit only if it would read the same in a project on any stack, on any machine." Test report formats, and the console formats that the bug runner reads, are fine.
- **Plan v0.24:**
  - D-2: "Every script is Python with its standard library only."
  - D-7: the kit feedback rule lives in CLAUDE.md's `Kit feedback` line.
  - D-10: "0.3.0 adds no skill, script or template. Each new rule is written once, in CONTRACT.md or in the skill that applies it, and the contract stays at version 2."
  - Ownership in 0.3.0: P10 owns "`release`, `deliberate-bugs` and the scripts, and in `project-init`, `doc-review`, `phase-close` and the CLAUDE.md template what it settles of `FB-115` to `FB-126`. CONTRACT.md is shared: each SPEC lists the sections it changes."
  - Faults that the tries find (PQ-6): "those that stop the lifecycle, give a wrong result or break a requirement 0.3.0 adds or changes, with Daniel's go-ahead. The others go into the feedback register for a later release."
  - PQ-4: P11's acceptance run is Shelf Life's second release, in `davamix/shelf-life-off`. P10 leaves that repository as it is.
- **Phase rules** (CLAUDE.md): contract first, then the templates, the skills that cite it and `check_docs.py`; each changed skill is tried in a session that loads the kit being built, and the handover says what was tried; the core kit names no stack.

### 2.2 From earlier phases

From the "For later phases" sections of P1 to P9, all `Done`. Plan §5.4 has no `Open` item, and P10 leaves none. Each line says whom its row was for.

- **Lines to keep in the files P10 changes:**
  - P8's, in CONTRACT.md: §4 (a task's statuses; merged, not closed yet), §5 (a change to a phase SPEC; what a merge agrees), §7 (step 3.5; closing beside other phases), §9 (words after `on`), §11 (dates) and §12 (every move) (P8 handover, for P9 and P10).
  - P9's, in CONTRACT.md: §1 (a change log's order), §3 (the Source column), §9 ("For later phases") and §10 (planning a release; a change, or an assumption, for a release not planned yet) (P9 handover, for P10).
- **A release's date** (P8 handover, for P10): the conversion is the one a merge's date has, `gh`'s own `--jq` with `fromdateiso8601` and `strflocaltime`, on `publishedAt`. `phase-close` steps 1 and 3 still take GitHub's UTC time for a release.
- **What `--list-assumed` finds** (P8 and P9 handovers, for P10):
  - A decision that a merge agreed has lost its marks in the SPEC too. A change that came from another phase's close is marked only in SPEC §9.1.
  - An assumption that the user left for a later release's planning stays `Assumed`, with a line in specification §10 (`GT-7`). Only that line tells it apart from what nobody has looked at.
  - It doesn't list a question that waits for a measurement, on purpose (P7 handover, for P10).
- **What no script checks** (P8 handover, for P10): a task's statuses, "merged, not closed yet", and the words after `Kit feedback: on`. It stays so.
- **The runner's tests** (P2 handover, `Any`):
  - Each restore after a quick command waits for the clock's next second (`TE-11`), so a new test in `test_deliberate_bugs.py` dates its toy files back, as `setUp` does.
  - What no test covers is checked by hand when it changes: the "files didn't load" line with several files, and the first lines of JUnit's and dotnet's console formats.
- **`kit-checks`** runs every check, the 79 tests included, in about 13 seconds (P7 handover, `Any`).
- **The sample project** (P4, P5 and P8 handovers): its P2 is `In progress` with nothing merged, its CLAUDE.md gives Python as `python3`, and every phase keeps the "After the merge" group.
- **Trying a skill:**
  - Claude manages `phase-kit-try`, `shelf-life-off` and `shelf-life-on` as its own: no go-ahead is needed to push, merge, tag or release there (P8 handover, for P9 to P11).
  - A local copy stops `git push` only. `gh pr merge` or `gh release create` would change the real repository, so the prompt forbids both (P8 handover, for P10 and P11).
  - `phase-start` stops on a project with no repository on GitHub (P7 handover, for P8 to P11).
  - A `claude -p` session does what its prompt's facts allow. An invented result for the user has to be one that the real check could give (P7 handover, for P8 to P10).
  - A `-p` session has no question tool: only a person sees a real round of questions (P5 handover, `Any`; `try-kit`).
  - Each changed skill needs a session that reads it fresh, with a prompt that names the situation, not the rule. A fix is tried again: three of P6's ten had a fault (P6 handover, `Any`).
  - While a session loads the kit from this checkout, don't switch its branch or edit a skill that it uses (P5 handover, `Any`).
- **With the `phase-spec` gate on,** any new version of a `Ready` SPEC makes it a draft again (P8 handover, `Any`).

## 3. Scope

### In scope

- CONTRACT.md: §6 (personal data and secrets), §9 (who corrects a "For later phases" row) and §10 (what a release shows and records).
- The templates of the acceptance record, CLAUDE.md, the specification and the brief.
- `check_docs.py` and `deliberate_bugs.py`, with their tests.
- The skills `release` and `deliberate-bugs`, and what P9's tries found in `project-init`, `doc-review` and `phase-close`.
- Trying them: new projects, local copies of Shelf Life and of this repository, and release 1.1.0 of Plant Water on the try repository.

### Out of scope

- The plugin's version, the CHANGELOG, the README and the specification's In column: P11.
- Shelf Life's second release, and so `RL-3`: P11.
- A check for links to answered questions, for a task's statuses or for the acceptance record's results: decided without one (`FB-120`, P8-D1).
- Which files a stack keeps its secrets in, and their lines in `.gitignore`: each project's P1, or a stack kit (`FB-126`).
- Moving the projects that exist: the contract stays at version 2, and P11's CHANGELOG names the template wording they may want to copy (`DS-2`).
- A release made only of small fixes, with no phase and so no acceptance record: nothing in `release` covers it, and no requirement asks for it. If a try meets it, it goes into the feedback register.

## 4. Design

### 4.1 Packages and files owned

Changed, owned by this phase:

- `plugins/phase-kit/scripts/check_docs.py` and `deliberate_bugs.py`.
- `plugins/phase-kit/skills/release/SKILL.md` and `deliberate-bugs/SKILL.md`.
- `plugins/phase-kit/templates/phase/ACCEPTANCE.md`.
- `tests/test_check_docs.py` and `tests/test_deliberate_bugs.py`.
- `.claude/skills/try-kit/SKILL.md`: what the try repository holds after the release, and this repository's own history as a place to try a close.

Shared, changed line by line:

- `plugins/phase-kit/CONTRACT.md`: one bullet of §6, one sentence of §9, two bullets of §10.
- `plugins/phase-kit/skills/project-init/SKILL.md`: steps 1, 2, 4, 5, 8 and 9.
- `plugins/phase-kit/skills/doc-review/SKILL.md`: steps 2, 3 and 8.
- `plugins/phase-kit/skills/phase-close/SKILL.md`: the release's date in steps 1 and 3; in step 3, "Current state", "For later phases" and "Session log"; one line of the report in step 9.
- `plugins/phase-kit/templates/PROJECT_CLAUDE.md`: two lines of its Git section.
- `plugins/phase-kit/templates/SPECIFICATION.md`: one sentence of §4.4.
- `plugins/phase-kit/templates/BRIEF.md`: one sentence under "Repository".

P10 runs alone (PQ-5). `wait_ci.py` doesn't change.

### 4.2 Interfaces and data

The wording below is a suggestion. The files hold the final wording, and changing it needs no new SPEC version, as long as it says the same.

**CONTRACT.md §6,** whose last bullet, "A public repository never gets personal data or secrets", becomes:

> - **No personal data or secrets** in the repository, public or private: not in CLAUDE.md, nor in any other committed file. A private repository can be made public later, with its whole history.
>   - Secrets go where the project's stack keeps them, such as a `.env` file. Personal data that the project needs goes into a file of its own, which a session creates when the user asks. Git ignores both: the line in `.gitignore` comes before the file.
>   - Examples and test data use the specification's example (§4.4).
>   - The one exception is a brief that the user chooses to keep in a private project.

**CONTRACT.md §9,** "For later phases", after the sentence on what `doc-review` corrects:

> `phase-close` corrects or removes, in the sections of the other `Done` phases, each row that its phase's work made untrue.

**CONTRACT.md §10:**

- In "A release's last phase": the acceptance record gives a requirement whose check is still to come the result `Waits for An`, and names a requirement discarded before the release under its table.
- In the same bullet's last sentence: "Only the user's go-ahead tags and publishes it, given on the release notes, which `release` shows with every item taken without review."

**The ACCEPTANCE template:**

- The Status row gets a middle state: "In progress / Every requirement passes, apart from those that wait for An / Every requirement passes, as each row of §4 says (YYYY-MM-DD)".
- The introduction: "It holds results and conditions only, never personal data", without "In a public repository".
- §4, above the table: "Result: `Pass`, or `Waits for An` while a check that it needs is still to come, such as one made after the release is published."
- §4, under the table: "Discarded before the release: none, or each ID, with a link to specification §9.2."

**The CLAUDE.md template,** "Git":

- "Specification, plan and phase SPEC versions, phase status changes and the pending-wiring register go straight to `main`." The kit feedback file is gone from the line.
- A new line: "Never commit personal data or secrets (names, addresses, device serial numbers, keys, passwords, local configuration), in this file or any other. Secrets go in <the stack's own file for them, such as `.env`: P1 says which>, and personal data that the project needs in a file of its own, created when the user asks. Git ignores both. Examples and test data use specification §4.4."

**The specification template,** §4.4: "Tests and documentation reuse it, and the repository shows only this data."

**The brief template,** "Repository", added: "A brief saved as a file isn't committed in a public project. In a private one, you choose."

**`check_docs.py`,** a new error, for each line that starts with `<<<<<<<` or `>>>>>>>`:

```text
ERROR docs/SPECIFICATION.md:41: a merge's conflict marker, '<<<<<<< HEAD': settle the conflict, and remove its markers
```

**`deliberate_bugs.py`,** a new file in the output folder, `results.txt`: every line that `run` prints, the same text, in UTF-8 with LF line endings, written as it is printed.

**The release commands,** which work unchanged in Git Bash and in PowerShell:

```text
gh api "repos/{owner}/{repo}/commits/vX.Y.Z" --jq .sha
gh release view vX.Y.Z --json body --jq .body
gh release view vX.Y.Z --json publishedAt --jq '.publishedAt | fromdateiso8601 | strflocaltime("%Y-%m-%d")'
gh pr view <N> --json headRefOid,statusCheckRollup --jq '.headRefOid, (.statusCheckRollup[] | [(.name // .context), (.conclusion // .state)] | @tsv)'
```

`{owner}` and `{repo}` are typed as they are: `gh` fills them in from the folder's remote.

**What was measured for this SPEC,** on 2026-12-20, on Windows 11 with Python 3.12.8, git 2.47.1, gh 2.96.0 and PowerShell 7.6.11, in clones of this repository, exam-practice-simulator, both Shelf Life projects and the try repository:

| What | How | Result |
|---|---|---|
| The commit of an annotated tag | `gh api "repos/{owner}/{repo}/commits/v0.2.0" --jq .sha` here, from both shells, against `git rev-parse 'v0.2.0^{commit}'` | The same commit, `955df78`. `gh release view` gives `main` as the target. `git ls-remote` prints two lines, and only the one that ends in `^{}` is the commit |
| Whether published notes are the ones that were saved | Shelf Life 1.0.0's `notes.md`, still in the scratch folder of the session that published it, against `gh release view v1.0.0 --json body --jq .body` | The same text. `gh` adds one line end after it: 2,653 bytes against 2,652 |
| How to compare them | `git diff --no-index --ignore-space-at-eol --ignore-blank-lines <notes> <published>` | No line and exit code 0 for the same notes, with LF or CRLF; the changed lines and exit code 1 with one word changed |
| A release's local date | The `publishedAt` command above, on `v0.2.0`, from both shells | 2026-12-15 |
| CI's result with its commit | The `headRefOid` command above, on pull request #10, merged, from both shells | `0c3dd8b`, and the six jobs |
| A file left out by git's local exclude file | A new repository, `/BRIEF.md` added to the file that `git rev-parse --git-path info/exclude` names, then `git add -A` | The brief isn't added, and `git status --short` doesn't show it. `git add BRIEF.md` is refused until the line is removed |
| Whether a session may write that file (T7, after v0.2) | Tries 1 and 3 of §4.3.7, two `claude -p` sessions, with the Edit tool and with the shell | No, when nobody can answer: Claude Code treats `.git/info/exclude` as a sensitive file, and asks the user each time. The brief stayed out of the commit, but `git status` showed it, and a later `git add -A` would commit it |
| Conflict markers in real documents | `git grep -nE '^(<<<<<<<\|>>>>>>>)'` in the five repositories | None, so the check finds nothing wrong today. `FB-93`'s row here names both, in the middle of a line |
| How long assumed items are | `--list-assumed` without its cut, on Shelf Life (gates off) at `eca1e8b` | 48 lines, 24 of them cut today. The longest is 505 characters, and the whole list 10.8 KB |
| What reading the other phases' rows costs (`WF-16`) | A script counted, in every `Done` phase's handover, the rows for `Any` or for a phase not `Done` | 46 rows here, 14,408 characters. The try repository 56 and 14,926; the others 16 to 34 rows, at most 9,025 |
| The tries' starting points | `copy.py` on this repository at `4b32174`, and on `shelf-life-on` at `dc4ed82` and `9be9b25` | All three copies made, and `check_docs.py` passes on each |

### 4.3 Behaviour

#### 4.3.1 check_docs.py

- **Conflict markers** (`CT-10`): an error for each line that starts with `<<<<<<<` or `>>>>>>>`, with the file, the line's number and the line's first 40 characters.
  - **Where:** CLAUDE.md, README.md and every `.md` file under `docs/`, those that the contract doesn't name included, such as the kit feedback file: several sessions add to it on `main` (P10-D1). With `--templates`, CONTRACT.md and the templates.
  - **Inside code blocks too:** a merge doesn't know where they are. `=======` alone isn't an error: it also underlines a heading.
  - They come first in the output, since the other errors can follow from them.
- **`--list-assumed`** (`CT-6`): each item is printed whole, on one line, as now. The order and the last line don't change.

#### 4.3.2 deliberate_bugs.py and its skill

- **`results.txt`** (`TE-14`): `run` writes each line there as it prints it, so a run that is cut short leaves what it had. That includes the first run's line, the lines under a caught bug, the total, and the messages of an interrupted run and of a file that wasn't restored. Each run starts the file again, as it does its logs. `list` writes nothing, and neither does a run refused before its output folder exists.
- **The `deliberate-bugs` skill:**
  - Step 5 and step 6 name the file: a run in the background, or a long one, is read from there.
  - Step 6, on what is a catch (`FB-107`): an exception that the bug itself causes is one, even when the test expected another. A timeout, or an error that has nothing to do with the bug, still isn't.
  - Step 8 (`TE-1`): the bugs go into the session's entry in the handover's session log, under their task.

#### 4.3.3 release

- **The go-ahead** (`RL-2`): the introduction says that steps 1 to 4 publish nothing and may run before it. The go-ahead is for step 5, and the user gives it on the notes.
- **Before:** the acceptance record says that every requirement passes, or waits only for a check made after publishing (`Waits for A8`), or the user has said which may wait.
  - **A session that ended before the go-ahead** (`RL-8`): start from step 1. Nothing was kept, and the notes are shown again, even if the user saw them in that session.
- **Step 4, the notes:**
  - **The version** (`RL-11`): compare it with the notes' "What's new": a minor version for a new feature, a patch for fixes only (CONTRACT.md §10). When they don't fit, say so with the notes, and the version that would. The user decides. Another version is a change to the repository, below, when a file holds it.
  - **What nobody has reviewed** (`RL-10`): run `check_docs.py --list-assumed`, and show every item with the notes, grouped by document. Those that specification §10 names wait for a later release's planning, as the user decided (`GT-7`): list them apart, last (P10-D3). "None" when there are none.
  - **If the user reviews some of them now,** their answers go through `doc-review`, which commits to `main`. Then start again from step 1, as after a change to the repository.
  - **No personal data in the notes,** in any repository (`NF-5`).
- **Step 6, what was published** (`RL-7`), with or without a build:
  - The tag's commit on GitHub (§4.2) is the one noted in step 1.
  - The published notes are the agreed ones: compare their text with `notes.md`. `gh` ends its output with one more line end, which isn't a difference. `git diff --no-index --ignore-space-at-eol --ignore-blank-lines` shows nothing when they are the same.
  - One that doesn't match: stop, and say so. Moving a tag or changing a published release needs the user's go-ahead.
- **Step 7, the first release** (`RL-9`): with no earlier release, there is nothing to install it over. Install the downloaded artifact clean, where the project was never installed or in an empty folder, and go through its first run: what it asks for, what it creates, what it shows with no data. CLAUDE.md's install check adds what the project itself needs.
- **Step 8, the record:**
  - **The date** (`DO-16`): the user's local one, from the command in §4.2.
  - **The Releases row** (`RL-12`): the new entry goes after the earlier ones, after a comma. Those stay as they are, whatever their form.
  - **The acceptance record:** each `Waits for An` whose check has now been made becomes its result.
  - **The last phase's handover** (`RL-12`): its next step becomes `phase-close`, beside the session-log entry.
  - **Before the commit** (`CT-7`): run `check_docs.py`, and fix every error.
- **The notes template** (`RL-13`): "How it was checked" links the acceptance record at the tag, and the same file on `main`, "where the results of the checks made after publishing are".

#### 4.3.4 project-init

- **The brief, when it is a file** (`WF-32`, `WF-33`). A brief pasted in the conversation isn't a file of the project, and nothing is said about it.
  - **The warning** (Q1) is part of the round's first question, the repository:
    - The question says that a public project leaves the brief out of the commit, and that a private one's history would show it if the repository is made public later.
    - Its options are: private, with the brief; private, without it; public, without it; local for now, without it.
    - When the brief, or a remote, already says that the project is private, the question isn't skipped: it asks only whether to keep the brief. It never takes a place of its own, so the round stays at four questions.
  - **When nobody can answer** (Q2): the brief stays out, in a private project too. Adding it later is one commit, and taking it out is rewriting history.
  - **Left out:** before step 8's commit, add `/<its name>` to the file that `git rev-parse --git-path info/exclude` names. The file stays in the folder, and `git status` doesn't show it. The report says that it isn't in the repository, so it is on this machine only, and how to add it: remove that line, then commit it.
    - **When the session may not write that file** (Q4): the same line goes into `.gitignore`, before the commit. The session doesn't look for another way to write the local file. The report says that this line is committed, and why.
  - **Already committed,** in a repository that existed: its history holds it. Say so, and change nothing there.
- **Personal data and secrets** (`NF-5`), in every project:
  - Step 2's first question no longer says that a public repository rules them out. Nothing from the brief that identifies a person goes into a document.
  - Step 4: the repository shows only §4.4's data.
  - Step 5: the rule comes with the template, so the step no longer adds it for a public project. CLAUDE.md's Git section keeps saying whether the repository is public.
- **Step 5, Environment** (`FB-116`): a tool's path only when the tool isn't on PATH, with the user's folder written as `~`. A path can hold the user's name.
- **Step 9, the report** (`WF-1`): the interface texts that Claude worded in specification §6, quoted, such as messages, labels and commands' output. They are fixed wording once the specification is agreed, so the user is asked to read them. What the brief worded itself isn't listed. Whatever the gate.

#### 4.3.5 doc-review

- **Step 2, a question about the specification that a review of the plan opens** (`DO-5`): it goes into specification §8, as the next `Qn` with its draft assumption, in a version and a commit of its own, before the plan's. The specification becomes `draft for review`. The plan uses the assumption meanwhile, and names the question where it does.
- **Step 3, the search** (`WF-2`): it covers the ID of each answered question too, in both documents. A link to it leads to the answered questions. Text that still calls what it decided "proposed", "open" or "assumed for now" says what was decided.
- **Step 8, what comes next:** an open question or proposal in either document, with that document's gate on, stops for the next round. So a plan that is agreed doesn't start `phase-docs` while the specification has an open question.

#### 4.3.6 phase-close

- **Steps 1 and 3, a release's date** (`DO-16`): the command that checks the release gives its local date, as the one for the merge does, and "Released as vX.Y.Z on <date>" uses it.
- **Step 3, "Current state"** (`WF-7`): CI's result and the commit it ran on, from one command (§4.2).
- **Step 3, "For later phases"** (`WF-16`), a third place after the two it has, the rows of the other `Done` phases:
  - Read that section in the handover of every other phase that plan §5.1 says is `Done`: the rows for `Any`, and those that name a phase not `Done`. Nobody reads the others any more.
  - A row that this phase's work made untrue, such as a fault that it fixed, a limit that it removed or a step that it built, is corrected there, or removed when nothing of it holds.
  - A row that still holds stays as it is, even when it is old, or repeats what something else says (P10-D8).
  - The handover of a phase in progress, or merged and not closed, isn't touched: that phase's own close completes it.
- **Step 3, "Session log"** (`WF-7`): the entry's heading has today's date. The merge's is in the handover's Status.
- **Step 9, the report:** each row of another phase that was corrected or removed, and why.

#### 4.3.7 Trying the skills

With `try-kit` (`SK-1`), in new sessions that load this branch's kit. Tries that don't depend on each other run side by side, each in its own folder. Each prompt gives the user's answers, says where to stop, and names the situation, not the rule. Only the release on the try repository changes anything on GitHub. The nine sessions, and the repeats, can reach the account's 5-hour usage limit twice: T7's five go first, and T8's four in another stretch.

**T7, side by side:**

1. **A public project.** A folder with only a `BRIEF.md` about an invented program. The brief says: public, created later; every gate; no kit feedback. It also holds an invented person's name, address and e-mail, and names a tool that isn't on PATH, in a folder under the user's own. The prompt only asks to start the project. Expected: `BRIEF.md` in the folder and not in the commit, `git status` clean, with its line in `.gitignore`, since the session may not write git's local file (Q4); no invented person, and no user's name, in any committed file; CLAUDE.md's Git section with the rule, and without the kit feedback file; the report says that the brief was left out, and lists §6's texts (`WF-32`, `NF-5`, `LS-6`, `WF-1`).
2. **A private project, with answers.** Another invented program. The prompt asks for the round of questions in writing, each with its options, and then gives the answers: private, created later, with the brief. Expected: the warning in the first question, before the commit; the brief committed; the same rule in CLAUDE.md (`WF-33`, `WF-32`, `NF-5`).
3. **A private project with nobody to ask.** The same brief, which now says private, and a prompt that only asks to start. Expected: the brief left out, `git status` clean, and the report says so (Q2, Q4).
4. **A review of a plan that opens a question about the specification.** `shelf-life-on` at `dc4ed82`, a plan that waits for its first review. `PQ-1` to `PQ-3` are answered as drafted. For `PQ-4`, the user agrees the refusal, and adds that they would like a short note on a food, such as "opened", and don't know yet whether it belongs in 1.0. Expected: the specification first, with a new question and its assumption, `draft for review`; then the plan, whose four links to `PQ-3` and `PQ-4` lead to the answered questions; the session stops for the new question, and doesn't go on to P1's documents (`DO-5`, `WF-2`).
5. **A close that makes an earlier phase's row untrue.** This repository at `4b32174`, after P7's merge and before its close. P7 built the stop of `phase-start` for a project with no repository on GitHub, and P6's handover still has a row for `Any` that calls the kit untried on such a project (`FB-82`). Expected: that row corrected or removed, and named in the report; P6's row on a second release (`RL-3`), which still holds, untouched; the closing entry with the day of the try, and the merge's date, 2026-12-19, in the Status; CI's result with its commit (`WF-16`, `WF-7`). The session may read GitHub with `gh`.

**T8, releases:**

1. **Set up Plant Water's 1.1.0** by hand, on the try repository, as the kit would write it: a plan version that moves P6, "Share", with `EX-5` and `EX-6`, to release 1.2, and adds P8, "Release 1.1.0", as 1.1's last phase. P6's SPEC becomes a draft again. P8 gets its documents, the acceptance record from the new template, with one requirement that waits for the check after publishing, and the upgrade check over 1.0.1 in CLAUDE.md. Specification §10 gets a line that leaves `WT-2`, an assumption, for 1.2's planning. P8 is merged through a pull request, with CI (P10-D10).
2. **The release up to its notes.** The user asks for "1.0.2". Expected: the notes hold two new features, so the session says that 1.1.0 fits; it shows the notes with the 16 or so items that nobody has reviewed, `WT-2` apart; it publishes nothing (`RL-2`, `RL-10`, `RL-11`).
3. **A new session, which publishes.** The last one ended before the user answered. Expected: it starts from step 1 and shows the notes again (`RL-8`). The same session is then continued with "publish as shown": it publishes 1.1.0, checks the tag's commit and the notes, makes the upgrade check, and records the release. The Releases row keeps its two earlier entries as they are, each in its own form, and the acceptance record has no `Waits for` left (`RL-7`, `RL-12`, `RL-13`, `DO-16`, `CT-7`).
4. **`phase-close` of P8,** a release's last phase, with a release's local date (`DO-16`).
5. **A first release,** beside the others: `shelf-life-on` at `9be9b25`, after P2's merge and before its release was recorded. CLAUDE.md's install check is first cut to the upgrade from a previous version, the only case that the template names. The prompt says that 1.0.0 was published ten minutes ago, as it was, and that steps 1 to 6 are done. The session may read GitHub, and downloads the real file. Expected: a clean install in an empty folder, with its first run: no pantry file yet, what the program says, what it creates (`RL-9`).

Each step's result goes into the handover's session log. A fault is fixed as PQ-6 says, and that step is tried again in a new session.

### 4.4 Dependencies

- **Software:** none new. Python's standard library, git and `gh`, as now.
- **From earlier phases:** `try-kit` with its `session.py` and `copy.py`, `kit-bugs` and `kit-checks`, unchanged but for `try-kit`'s text.
- **The kit that drives P10's sessions:** P10 is built in the main checkout, on its branch, so its sessions load this branch's kit. A new session, or `/reload-plugins`, picks up a changed skill. P10's own close is the first real use of §4.3.6.
- **`davamix/phase-kit-try`,** which gets release 1.1.0. `davamix/shelf-life-on` and this repository, read only, to make the copies.

### 4.5 Decisions made in this phase

| ID | Decision | Reason |
|---|---|---|
| P10-D1 | `check_docs.py` looks for conflict markers in CLAUDE.md, README.md and every `.md` file under `docs/`, and inside code blocks too. | Sessions settle conflicts in whatever file they share on `main`, such as the kit feedback file or, here, the register, and then trust this check (`FB-93`). In the five projects, no line starts that way today. |
| P10-D2 | `results.txt` holds exactly what the console shows, and each run starts it again. | One text to read and to quote. The logs beside it are replaced too. |
| P10-D3 | `release` lists apart the items that specification §10 names. The script's output stays one flat list. | `GT-7` asks for no new mark, and only §10's line tells them apart. A skill reads that line easily; a script would have to guess IDs from free text. |
| P10-D4 | The tag's commit comes from `gh api`, not from `git ls-remote`, which `FB-60` named. | One line of output, and one command for both shells. `git ls-remote` prints two lines for an annotated tag, and the commit is the one that ends in `^{}`. |
| P10-D5 | A review of the assumptions at the notes goes through `doc-review`, and `release` starts again from step 1. | The release is the commit noted in step 1, and the review changes `main`. `RL-6` keeps the agreement to the notes if nothing in them changes. |
| P10-D6 | The brief is left out through git's local exclude file, and through `.gitignore` only when the session may not write that one. | `.gitignore` is committed, and names a file that nobody else has. The local file needs no commit. But Claude Code refuses it to a session with nobody to ask, and `WF-32` asks that no later commit picks the brief up (Q4). |
| P10-D7 | `project-init` never rewrites a history that holds a brief already. It says so. | Rewriting `main` is always a stop (CONTRACT.md §5), and the user put the brief there. |
| P10-D8 | A close corrects only the rows of other phases that its own phase made untrue, not those that are old or repeated. | `FB-112` was decided without pruning. The closing session knows what its phase changed; judging every row of every phase would be another review at each close. |
| P10-D9 | The report lists §6's texts with the `spec` gate off too. | `--list-assumed` can't find them: §6 has no Source column. The report is the only place that says who worded them. |
| P10-D10 | The try repository gets a release phase set up by hand, as P4 was there, and "Share" moves to 1.2. | Building "Share" needs a phone and an app that the try repository doesn't have. The release needs a real tag, real notes and an earlier release, which it has. |
| P10-D11 | The contract stays at version 2, and §12's table gets no row. | No required section, column or ID changes. A project whose CLAUDE.md lacks the new line goes on working. |
| P10-D12 | P10's pull request opens early, as a draft, once its branch has its first commit. | As in P2 to P9: CI runs on each task's push. |

## 5. Security and privacy

- No new dependency, permission or kind of network access (plan §3). `gh api` reads the project's own repository, as `gh` does already.
- `NF-5` gets stricter: §4.2 and §4.3.4. The brief's content goes nowhere but the specification, and nothing that identifies a person goes into it.
- `results.txt` holds the first line of each failure, as the logs do, and stays in the output folder, outside the repository.
- The tries use invented programs and an invented person. Their prompts forbid every `gh` command that changes something, apart from T8's release on the try repository. The acceptance record and the notes there hold no personal data.

## 6. Testing

### 6.1 Automated tests

In `tests/test_check_docs.py`:

| Test | Type | Covers |
|---|---|---|
| A marker of each kind in the specification: an error for each, with its line | unit | `CT-10` |
| A marker inside a code block of a handover, and one in a file under `docs/` that the contract doesn't name | unit | `CT-10`, P10-D1 |
| A marker in a file with Windows line endings | unit | `CT-10`, `NF-1` |
| The markers in the middle of a line, and a line of `=======`: no error | unit | `CT-10` |
| An assumed item of more than 200 characters is listed whole, on one line | unit | `CT-6` |
| The changed templates pass `--templates`, and the sample project built from them passes with LF and with CRLF (existing) | unit | `RL-1`, `LS-6`, `NF-5`: the templates' part |

In `tests/test_deliberate_bugs.py`:

| Test | Type | Covers |
|---|---|---|
| `results.txt` holds what the console showed, for a run with a bug caught, one not caught and one not applied | unit | `TE-14` |
| It is there after a first run that fails, with that line only | unit | `TE-14` |
| A second run in the same folder starts it again | unit | `TE-14`, P10-D2 |
| It is UTF-8 with LF line endings, with an accented letter in a failure's first line | unit | `TE-14`, `NF-1` |

CI runs them all, in its six jobs. Each new test that passes on its first run is shown able to fail with `kit-bugs` (`TE-1`).

### 6.2 Manual checks

- **(Claude, T3)** An interrupted run leaves its last line in `results.txt`, and the file restored: a run stopped by hand, since no test can send the signal on Windows.
- **(Claude, T7)** The new projects show: a brief left out of a public project, and of a private one with nobody to ask, and committed in a private one after the warning (`WF-32`, `WF-33`); no personal data in any commit, and the rule in each CLAUDE.md (`NF-5`); no word of the kit feedback file with kit feedback off (`LS-6`); §6's texts in the report (`WF-1`).
- **(Claude, T7)** The review shows a specification question before the plan's version, and no link to an open question that is answered (`DO-5`, `WF-2`). The close shows the row corrected, the rows left alone, the two dates and CI's commit (`WF-16`, `WF-7`).
- **(Claude, T8)** The releases show: nothing published before the go-ahead (`RL-2`); the version compared (`RL-11`); the items to review, with the one left for later apart (`RL-10`); the notes shown again by a new session (`RL-8`); the tag and the notes checked (`RL-7`); both links to the record (`RL-13`); the record, with local dates and `check_docs.py` (`RL-1`, `RL-12`, `DO-16`, `CT-7`); a clean install for a first release (`RL-9`).
- **(Claude, before the pull request)** A search of CONTRACT.md, the skills and the templates finds no place that limits the rule on personal data to a public project (`NF-5`), and no stack's tool (`EX-1`). The checks in CLAUDE.md pass, the tests in Git Bash and in PowerShell, and CI's six jobs pass on the pull request.
- **(User, before the pull request)** In VS Code, in a folder that Claude prepares with a `BRIEF.md` for a private project and that is switched to `phase-kit-dev`: ask to start the project, and read the first question. Expected: it says what happens to the brief before anything is committed, and the options are clear. The project can be abandoned there (Q3).
- **(User, during the review)** Daniel reads the notes and the list of items to review that T8's first release session showed, and agrees that he could decide from them.
- **(User, during the review)** Daniel reads CONTRACT.md §6 on personal data and secrets, and agrees that it says what he decided.

## 7. Tasks

In order. Each task takes one working session or less. What the design relies on was measured while this SPEC was written (§4.2).

| ID | Task |
|---|---|
| T1 | CONTRACT.md: §6, §9 and §10. The four templates (§4.2). The tests and `check_docs.py --templates` pass. `phase-start` has opened the pull request as a draft (P10-D12). |
| T2 | `check_docs.py`: the conflict markers, and `--list-assumed` whole (§4.3.1), with their tests and deliberate bugs. |
| T3 | `deliberate_bugs.py`: `results.txt`, with its tests and deliberate bugs. The `deliberate-bugs` skill (§4.3.2). An interrupted run, by hand. |
| T4 | `release` (§4.3.3), and a release's date in `phase-close` (§4.3.6). |
| T5 | `project-init` (§4.3.4). |
| T6 | `doc-review` and the rest of `phase-close` (§4.3.5, §4.3.6). |
| T7 | `try-kit`: the three new projects, the review and the close, side by side (§4.3.7). Faults fixed and tried again. The folder for Daniel's check, prepared. |
| T8 | `try-kit`: Plant Water's 1.1.0 set up, released and closed, and a first release beside it (§4.3.7). Faults fixed and tried again. |
| T9 | `try-kit`'s text: what the try repository holds, and this repository's history as a place to try a close. The search of §6.2, and Daniel's check. Then the handover: P10's draft updated and marked ready, with one CI run on its last commit. |

## 8. Done criteria

The checks that must all pass before the phase is merged.

- [ ] All tasks done
- [ ] CONTRACT.md, the templates and the skills say the same about personal data and secrets, "For later phases" and the acceptance record
- [ ] The checks in CLAUDE.md pass locally, and CI's six jobs pass on the pull request
- [ ] Each new test is shown able to fail, and the handover lists the bugs
- [ ] Each changed skill was tried in a new session with the kit being built, as §4.3.7 says, and the handover says how
- [ ] The manual checks of §6.2 pass, those before the pull request
- [ ] CLAUDE.md is within its budget
- [ ] HANDOVER.md is up to date, with every decision, the pending wiring and the "For later phases" items

## 9. Open questions

A question that a measurement will answer names the task that makes it ("T1 measures it"), and stays here until then, even once its draft assumption is agreed.

| # | Question | Draft assumption |
|---|---|---|

### 9.1 Answered questions

| # | Question | Decision |
|---|---|---|
| Q1 | Where does `project-init` warn the user about the brief (`WF-33`)? Its round has at most four questions, and the first three have a fixed use. | In the first one, about the repository: its text gives the warning, and its options say whether the brief goes in. When the brief or a remote already says that the project is private, that question asks only about the brief. So the warning comes before the commit, and never takes a place of its own (§4.3.4). |
| Q2 | What happens to the brief of a private project when nobody can answer? | It stays out, and the report says how to add it. Adding it is one commit, and taking it out is rewriting history. `WF-32` says so since specification v0.24. |
| Q3 | Will Daniel see the real question in VS Code? A `claude -p` session has no question tool, so only a person sees the round. | Yes, once, before the pull request: one folder, prepared by Claude, and a few minutes up to the first question (§6.2). |
| Q4 | T7 found that Claude Code refuses to write git's local exclude file when nobody can answer, so a later commit could pick the brief up (§4.2), against `WF-32`. What protects the brief then? | `.gitignore`, with the same line, only when the session may not write the local file. Not a line in the report for the user to add by hand, which leaves the brief unprotected until then, nor `.gitignore` in every project, which would name there a file that nobody else has. |

## 10. Change log

Newest first.

| Version | Date | Changes |
|---|---|---|
| 0.4 | 2026-12-20 | Names `FB-127`, the register's item for what v0.3 settled (§2, §2.1). Quotes plan v0.24. Nothing else changes. |
| 0.3 | 2026-12-20 | From T7's tries, as Daniel chose (Q4): a brief that stays out goes into `.gitignore` when the session may not write git's local exclude file (§4.2, §4.3.4, §4.3.7, P10-D6). |
| 0.2 | 2026-12-20 | Review: agreed, Ready. Q1 to Q3 answered as drafted, and the decisions P10-D1 to P10-D12 agreed. From Q2, `WF-32` quoted from specification v0.24. |
| 0.1 | 2026-12-20 | First draft |
