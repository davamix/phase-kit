# phase-kit — Feedback register

| | |
|---|---|
| **Status** | Release 0.2.0 (2026-12-15) delivers round R1, FB-25 to FB-39 and FB-83. FB-76 rejected; the rest of FB-40 to FB-98, from P6, to triage |
| **Last updated** | 2026-12-15 |
| **Rounds** | R1 |

This register takes every problem that projects find in the kit ([specification](SPECIFICATION.md) `KD-2`). Items arrive from projects' kit feedback files (`LS-5`), from issues on this repository, or from work on the kit itself. Each gets an ID, `FB-n`, which is never reused, and is triaged here: its group, the decision, the requirements it becomes, and the release that delivers it. Accepted items become requirements in the specification through `doc-review`, and the plan's phases cover them (`KD-3`).

**Groups,** as in specification §4.7:

- **Core fault:** wrong on any stack and any machine.
- **Process gap:** the lifecycle has no step for it.
- **Environment:** a core assumption that one machine or operating system exposed. Fixed in the core; notes about the machine go to the user level (specification §4.3, rule 7).
- **Stack:** a core assumption that one stack exposed. Fixed in the core; the stack's own knowledge goes to a stack kit or the project.
- **Wording:** onboarding, templates or documentation.
- **Idea:** a change of approach, not a fault.

**Decisions:** `Accept` (as suggested), `Accept, changed` (another fix, with the reason), `Defer` (to specification §10), `Reject` (with the reason), `Not the kit` (and where it goes instead). A decision that depends on an open question names it.

## 1. Rounds

| Round | Project | Kit | Source | Items | Triaged |
|---|---|---|---|---|---|
| R1 | [exam-practice-simulator](https://github.com/davamix/exam-practice-simulator) | 0.1.0, contract 1, `deb130c` | [PHASE_KIT_FEEDBACK.md](https://github.com/davamix/exam-practice-simulator/blob/main/docs/PHASE_KIT_FEEDBACK.md) | KF-1 to KF-24 | 2026-12-10 |

## 2. Items

| ID | From | Problem | Group | Decision | Requirements | Release |
|---|---|---|---|---|---|---|
| FB-1 | R1 KF-1 | `deliberate_bugs.py` starts a bare `bash`, which on Windows is WSL's launcher, so no test runs. `wait_ci.sh` has the same risk when started from PowerShell. | Environment | Accept, changed: on Windows, find Git Bash from `git --exec-path`, with a variable to override it; rewrite the CI wait in Python, so it needs no shell at all. | `NF-1`, `TE-2`, `WF-6` | 0.2.0 |
| FB-2 | R1 KF-2 | A command that always fails counts as catching every bug. | Core fault | Accept | `TE-3` | 0.2.0 |
| FB-3 | R1 KF-3 | A report from the previous run can be credited to the next bug. A fast runner showed it. | Core fault | Accept | `TE-4` | 0.2.0 |
| FB-4 | R1 KF-4 | The runner exits 0 whatever the result. | Core fault | Accept | `TE-5` | 0.2.0 |
| FB-5 | R1 KF-5 | The pull request's relative links lead to the wrong page on GitHub. | Core fault | Accept | `WF-9` | 0.2.0 |
| FB-6 | R1 KF-6 | Unclear whether the user's manual checks come before or after the pull request. | Process gap | Accept: each manual check says who makes it and when, as text (Q6). | `WF-10` | 0.2.0 |
| FB-7 | R1 KF-7 | No step for a SPEC question that a measurement answers, and the checker misses a question left open in a `Done` phase. | Process gap | Accept | `WF-11`, `CT-8` | 0.2.0 |
| FB-8 | R1 KF-8 | The README's status goes out of date. | Process gap | Accept, changed: the README has no status of its own and links to plan §5.1, so no skill has to keep it current. | `DO-7` | 0.2.0 |
| FB-9 | R1 KF-9 | Kit feedback is collected only at a phase's close, and only as issues. | Process gap | Accept, changed: an optional kit feedback file, on by default, that any skill adds to. | `LS-5`, `LS-6` | 0.2.0 |
| FB-10 | R1 KF-10 | No `.gitattributes`, so line endings change on Windows. | Environment | Accept, changed: LF for every file of the kit. Projects get only `* text=auto` and `*.sh text eol=lf`, because a blanket LF breaks `.bat` and `.cmd` files; P1 or a stack kit adds the stack's rules. | `NF-8`, `DO-10` | 0.2.0 |
| FB-11 | R1 KF-11 | Vitest's and Playwright's test names start with "ts". | Stack | Accept: when a report's class name is a file path, keep the file's name. | `TE-8` | 0.2.0 |
| FB-12 | R1 KF-12 | A bug that only the compiler can catch can't count as caught. | Stack | Accept: a mode where the command's exit code alone decides, only together with the first run of `TE-3`. | `TE-9` | 0.2.0 |
| FB-13 | R1 KF-13 | Unclear version when a SPEC is agreed without changes. | Process gap | Accept | `WF-12` | 0.2.0 |
| FB-14 | R1 KF-14 | The specification template links to the plan before it exists. | Core fault | Accept | `DO-8` | 0.2.0 |
| FB-15 | R1 KF-15 | The brief's "Repository" section is easy to misread, and `project-init` asks about it twice. | Wording | Accept | `WF-13` | 0.2.0 |
| FB-16 | R1 KF-16 | "Stop before each phase" doesn't map clearly to a gate. | Process gap | Accept, changed: no new gate. The README and the contract describe every stop of `phase-spec`, the one before the next phase's documents included. | `GT-5` | 0.2.0 |
| FB-17 | R1 KF-17 | Adding the marketplace looks like installing the plugin. | Wording | Accept | `DS-3` | 0.2.0 |
| FB-18 | R1 KF-18 | A lot of process for a small project. | Idea | Accept in part (Q8): one commit for "ready and start", and one CI run per pull request. A lighter path for small projects is deferred to specification §10. | `WF-14`, `WF-15` | 0.2.0 |
| FB-19 | R1 KF-19 | `phase-docs` misses what earlier phases left for later in their SPEC and session log. | Process gap | Accept, changed: a "For later phases" section in each handover, which `handover` adds to and `phase-close` completes, and which `phase-docs` reads (Q7). A new required section, so contract 2. | `WF-16`, `CT-9` | 0.2.0 |
| FB-20 | R1 KF-20 | A test file that doesn't load counts as a caught bug. | Stack | Accept, changed to a generic rule: a failed case whose name is its class name, or a file path, isn't a test. The skill says to build a test's state inside the test. | `TE-7`, `TE-10` | 0.2.0 |
| FB-21 | R1 KF-21 | The handover's prompt talks about the `deviation` and `pr` gates as if they were on. | Core fault | Accept | `DO-9` | 0.2.0 |
| FB-22 | R1 KF-22 | A test that fails for another reason, such as a timeout, counts as catching the bug. Slow browser tests showed it. | Core fault | Accept | `TE-6`, `TE-10` | 0.2.0 |
| FB-23 | R1 KF-23 | Nothing says when a release's last phase is closed, since its release comes after the merge. No skill names the acceptance record's template. | Process gap | Accept | `RL-4`, `RL-5` | 0.2.0 |
| FB-24 | R1 KF-24 | No step for a change the user asks for when they see the release notes. | Process gap | Accept | `RL-6` | 0.2.0 |
| FB-25 | phase-kit, P1 spec review | `deliberate_bugs.py` restores a Python file byte for byte, yet Python can go on running the bug's code. Its bytecode cache in `__pycache__` checks only the source's size and its modification time in whole seconds. When a bug keeps the file's size and the test run takes under a second, the bug's bytecode is still used after the restore: by the next bug on that file, and by the project's own later test runs. A probe showed both on Windows with Python 3.12. | Stack | Accept: each write of the file, the bug and the restore, lands in a later whole second than the one before. Putting back the original modification time instead would leave `make`-style builds with the bug's code. | `TE-11` | 0.2.0 |
| FB-26 | phase-kit, P1 T8 | `deliberate_bugs.py` misreads Python's `unittest`. A failed `unittest` run ends with `FAILED (failures=1)`, which matches the runner's pattern for pytest's `FAILED <test>` line, so every bug is "caught by (failures=1)". `unittest` writes no JUnit report, so the runner can't name its tests at all. Shown in P1's T8, which used a wrapper printing `FAILED <test id>` instead (P1-D8). | Stack | Accept: a summary line is never read as a test, and the runner reads `unittest`'s `FAIL:` and `ERROR:` lines as one of its common console formats; a test module that didn't load counts as a file (`TE-7`). The `kit-bugs` project skill then needs no wrapper. | `TE-12` | 0.2.0 |
| FB-27 | phase-kit, P1 close | The `handover` skill always creates the pull request, but a phase may open it earlier as a draft, so that CI runs while it works: CI runs only on pull requests and on `main` (`WF-6`), as P1's T5 did. The skill should then find that pull request, update its description, and mark it ready for review. | Process gap | Accept: the contract says a phase may open its pull request early as a draft, and `handover` then updates that one and marks it ready, instead of creating another. Marking it ready starts no CI run, so `WF-15`'s one run holds. | `WF-17` | 0.2.0 |
| FB-28 | phase-kit, P3 T7 | `deliberate_bugs.py` keeps a blank line that follows a `--- new` block as part of the new text. The `deliberate-bugs` skill says blank lines between blocks are ignored, but the code ignores them only outside a block. A bug that replaces part of a line then splits the line in two, and the run counts the syntax error that follows as a catch. In P3's T7, one bug of 14 was "caught" by all 29 tests that way. The bugs file was rewritten without blank lines, and that bug was then caught by the one test meant for it. | Core fault | Accept: a block's text ends at its last line that isn't blank; blank lines inside a block are kept. The skill's comment on blank lines then holds. | `TE-13` | 0.2.0 |
| FB-29 | phase-kit, P5 T3 | `deliberate_bugs.py` shows "(no message)" instead of the first line of a `unittest` failure when the test has a docstring. `unittest` then prints the docstring's first line between the `FAIL:` line and the dashed line that starts the traceback, and `unittest_exception` stops at that dashed line before it reaches the traceback. The bug still counts as caught, but `TE-6`'s first line, which tells a failed check from a timeout, is missing. In P5's T3, 7 of 9 bugs showed it, all caught by the two new tests with docstrings; their logs held the `AssertionError` lines. | Stack | Accept: the runner skips the description that `unittest` prints before the traceback's dashed line, and shows the failure's first line. | `TE-6` | 0.2.0 |
| FB-30 | phase-kit, P5 T8 | CLAUDE.md's status line goes out of date. `project-init` writes "specification draft", `plan-draft` "plan draft", and `release` the release; no skill changes it when the specification or the plan is agreed, or while the phases are built. A project's CLAUDE.md, loaded in every session, then says "plan draft" until its first release. It is what `FB-8` was for the README. Found by a session that tried `plan-draft`; this repository's own line still says "plan v0.2, agreed" with the plan at v0.8. | Process gap | Accept, as for `FB-8`: the line gives no document's status. It says which releases are out and which is being built, and points to plan §5.1. `project-init` and `release` write it, and `plan-draft` no longer does. | `DO-11` | 0.2.0 |
| FB-31 | phase-kit, P6 off-6 (F41) | `check_docs.py` reads a backslash inside a code span as an escape, so `` `\` `` keeps the span open and the rest of the row becomes one cell. A decision `To review` with such a cell drops out of `--list-assumed`, and the checks never read its Review column. | Core fault | Accept: inside a code span a backslash is a backslash, as in GitHub's Markdown. | `GT-4` | 0.2.0 |
| FB-32 | phase-kit, P6 on-3, off-1, off-6 (F8, F29, F42) | What is taken with a gate off isn't all findable: the plan's decisions and a SPEC's own decisions have no mark, a deviation's answer can be written otherwise than `Assumed:`, and a CLAUDE.md change made with the `skills` gate off is only reported in the conversation. `--list-assumed` misses them. | Core fault | Accept: each starts with `Assumed:`, or is a handover decision `To review` (CONTRACT.md §5). | `GT-4` | 0.2.0 |
| FB-33 | phase-kit, P6 A3, off-4 (F20) | A release's last phase reads only its own documents, but its acceptance record needs every requirement of the release with the earlier phases' tests. `phase-docs` didn't say to list them in its SPEC. | Process gap | Accept | `RL-1`, `DO-2` | 0.2.0 |
| FB-34 | phase-kit, P6 off-2, off-3 (F34, F35) | Phases in parallel both push to `main`: one push is refused, and `git switch main` fails when another worktree has `main`. The skills said nothing about either. | Process gap | Accept: CONTRACT.md §6 says what to do, and the skills that push to `main` cite it. | `WF-8` | 0.2.0 |
| FB-35 | phase-kit, P6 off-1 (F31) | On Windows, `deliberate_bugs.py` reads the test command's output as UTF-8, but Python writes it in the ANSI code page: `Pâté` in a failure's first line shows as `P�t�`. | Environment | Accept: the runner reads it in the system's own encoding when it isn't UTF-8. | `TE-6` | 0.2.0 |
| FB-36 | phase-kit, P6 on-1 (F3) | The CLAUDE.md template's deliberate-bugs row asks for a test command that writes JUnit XML or TRX, though the runner reads `unittest`, pytest and dotnet from the console. | Wording | Accept | `TE-12` | 0.2.0 |
| FB-37 | phase-kit, P6 A3 (F19) | `release` step 3 puts the version in the artifact's name, even when a requirement fixes that name. | Core fault | Accept | `RL-2` | 0.2.0 |
| FB-38 | phase-kit, P6 on-6, off-5 (F25, F40) | `release` didn't say where the results of the checks after the merge go, whether the specification's "Last updated" changes with its Releases row, or where the release's session goes in the last phase's handover. | Process gap | Accept: the acceptance record, no new "Last updated", and a session-log entry. | `RL-1`, `RL-2` | 0.2.0 |
| FB-39 | phase-kit, P6 exam-2 (F53) | CONTRACT.md §12: the user's look at the rows was inside step 2, where step 4 goes straight to the commit, and "like a small fix" left open whether the move needs an issue. | Wording | Accept: a stop before the commit, and no issue. | `CT-9` | 0.2.0 |
| FB-40 | phase-kit, P6 on-1 (F1) | `project-init` doesn't say what to do when its round of questions can't be asked, or which Source an answer left to Claude's recommendation gives. | Process gap | To triage | — | — |
| FB-41 | phase-kit, P6 on-1, off-6 (F2) | No rule for the Source of a number Claude adds to a quality the brief asks for in words: off-1's `SN-1` said `Requested` for 7 days that Claude chose. | Process gap | To triage | — | — |
| FB-42 | phase-kit, P6 on-1 (F4) | The specification template's §6 table has a "Screen" column, with no word that a project without screens may rename it. | Wording | To triage | — | — |
| FB-43 | phase-kit, P6 on-2 (F5) | `doc-review` has no rule for a confirmed draft assumption that holds a behaviour no requirement has. | Process gap | To triage | — | — |
| FB-44 | phase-kit, P6 on-2 (F6) | `doc-review` doesn't say whether the worked example's data may change when an answer moves a limit the example shows. | Wording | To triage | — | — |
| FB-45 | phase-kit, P6 on-2 (F7) | `plan-draft` doesn't say what to do when the specification fixes the phases, and the plan template's rules for parallel work name an app's shared files. | Wording | To triage | — | — |
| FB-46 | phase-kit, P6 on-3 (F9) | `doc-review` step 3 names only some of the plan's sections, and doesn't say to search the plan for each answered ID. | Process gap | To triage | — | — |
| FB-47 | phase-kit, P6 on-3, on-4 (F10, F13) | `phase-docs` puts an assumption that a measurement will settle into §9 with the review questions, so the review marks it answered before it is measured, and the answered row can then disagree with the measurement. | Process gap | To triage | — | — |
| FB-48 | phase-kit, P6 on-3 (F11) | `phase-docs` has no rule for a wiring item the plan registered from the start with this phase as its source: the handover template expects `—` as its ID. | Process gap | To triage | — | — |
| FB-49 | phase-kit, P6 on-3 (F12) | A requirement quoted word for word can hold links into the specification, which break in the phase folder. | Wording | To triage | — | — |
| FB-50 | phase-kit, P6 on-4 (F14) | After a SPEC's review, the handover on `main` still says the SPEC waits for its review: no skill updates it there. | Process gap | To triage | — | — |
| FB-51 | phase-kit, P6 on-4 (F15) | The skills' compound commands (`&&`) and worktrees beside the repository don't fit a session limited to one command at a time and to its folder. | Environment | To triage | — | — |
| FB-52 | phase-kit, P6 on-4 (F16) | `deliberate_bugs.py` prints its results only to the console, so a long run's can be cut off; only the logs per bug stay. | Idea | To triage | — | — |
| FB-53 | phase-kit, P6 A3 (F17) | No rule for a user's check made another way than the SPEC says, and accepted: `handover` knows only made, or not made yet. | Process gap | To triage | — | — |
| FB-54 | phase-kit, P6 A3 (F18) | `phase-close` doesn't update the handover's "How to verify", which can still name the phase branch. | Process gap | To triage | — | — |
| FB-55 | phase-kit, P6 A3 (F21) | "Measure first" names one time to measure, the phase's first tasks; what takes minutes can be measured while the SPEC is written. | Idea | To triage | — | — |
| FB-56 | phase-kit, P6 on-5 (F22) | With the `skills` gate on, `phase-close` keeps its proposals only in the conversation, so a later session asked to make them has to rebuild them. | Process gap | To triage | — | — |
| FB-57 | phase-kit, P6 on-5 (F23) | A SPEC's measured result doesn't say how it was observed; a wrong one was found that way. | Process gap | To triage | — | — |
| FB-58 | phase-kit, P6 on-5 (F24) | The acceptance record's template has no result for a check still to come, and no place for a discarded requirement's ID. | Wording | To triage | — | — |
| FB-59 | phase-kit, P6 on-6 (F26) | `phase-close` doesn't say what happens to a decision still `To review` once the pull request is merged. | Process gap | To triage | — | — |
| FB-60 | phase-kit, P6 on-6 (F27) | `release` step 6 doesn't check which commit the tag is on, or that the published notes are the agreed ones. | Core fault | To triage | — | — |
| FB-61 | phase-kit, P6 on-6, off-5 (F28) | `phase-close` step 8 has no case for the plan's last phase, when no phase can start next. | Process gap | To triage | — | — |
| FB-62 | phase-kit, P6 off-1 (F30) | With the gates off, nothing writes the documents of every phase that can start, for parallel sessions; and the worktrees the skills suggest are outside the project's folder. | Process gap | To triage | — | — |
| FB-63 | phase-kit, P6 off-1 (F32) | `handover` updates HANDOVER.md only at a session's end, so a session cut short leaves it out of date. | Process gap | To triage | — | — |
| FB-64 | phase-kit, P6 off-1 (F33) | `phase-close` uses the merge's date, in UTC, beside today's local one: around midnight they differ. | Core fault | To triage | — | — |
| FB-65 | phase-kit, P6 off-2, off-3 (F36) | No skill says who updates CLAUDE.md's Code structure for phases built in parallel. | Process gap | To triage | — | — |
| FB-66 | phase-kit, P6 off-4 (F37) | `release` says "only with the user's go-ahead", and doesn't say that its steps 1 to 4 may run before it. | Wording | To triage | — | — |
| FB-67 | phase-kit, P6 off-5 (F38) | `release` keeps the user's agreement to the notes only across a change to the repository: when the session ends before the go-ahead, the notes go with its scratch folder. | Process gap | To triage | — | — |
| FB-68 | phase-kit, P6 off-5 (F39) | `release` step 7 has no case for a first release, with no earlier release to install it over. | Process gap | To triage | — | — |
| FB-69 | phase-kit, P6 off-6 (F43) | `release` doesn't show the items still to review before the go-ahead. | Process gap | To triage | — | — |
| FB-70 | phase-kit, P6 off-6 (F44) | After a release, a review that changes a requirement for a release not planned yet has no rule: the specification template has no part for it, and a closed phase's SPEC whose answer changes has to raise its version. | Process gap | To triage | — | — |
| FB-71 | phase-kit, P6 off-6 (F45) | A phase question agreed as drafted has nowhere to record the user's agreement, and the Review column's legend doesn't say whether a review turns `—` into `Agreed`. FB-32 settles it for decisions taken with a gate off. | Process gap | To triage | — | — |
| FB-72 | phase-kit, P6 off-6 (F46) | No mark for an item left for a release's planning: it stays `Assumed`, with a note in the change log. | Idea | To triage | — | — |
| FB-73 | phase-kit, P6 off-6 (F47) | `doc-review` has no step for the "For later phases" rows that a review makes out of date. | Process gap | To triage | — | — |
| FB-74 | phase-kit, P6 off-6 (F48) | `--list-assumed` cuts each item at 200 characters, so the user can't review from its output alone. | Core fault | To triage | — | — |
| FB-75 | phase-kit, P6 exam-1 (F49) | The stop for an older contract blocks every change, even one the contract's difference doesn't touch; and a session that can't push can't make the move. | Idea | To triage | — | — |
| FB-76 | phase-kit, P6 exam-1, exam-2 (F50) | CONTRACT.md §12's row for contract 2 doesn't name the `Kit feedback` line that contract 2's checker refuses when it is written by hand. | Wording | Reject: P6-D6, agreed in P6's SPEC review. Only exam-practice-simulator wrote the line by hand, and its move gave it its value. | — | — |
| FB-77 | phase-kit, P6 exam-2 (F51) | No value for "keep the kit feedback file, but file no issue". | Idea | To triage | — | — |
| FB-78 | phase-kit, P6 exam-2 (F52) | CONTRACT.md §12 doesn't say what goes into the rows when every phase is `Done`, or whether what CLAUDE.md says gets a row, and names fewer sources than `phase-close`. | Wording | To triage | — | — |
| FB-79 | phase-kit, P6 exam-2 (F54) | 0.2.0's kit feedback file gives each item its own Kit field; CONTRACT.md §12 doesn't say whether an existing file changes. | Wording | To triage | — | — |
| FB-80 | phase-kit, P6 exam-3 (F55) | CONTRACT.md §6 links the plan and the specification on `main`, which doesn't fit a pull request that changes them on its branch. | Wording | To triage | — | — |
| FB-81 | phase-kit, P6 exam-3 (F56) | CONTRACT.md §12 doesn't say whether CLAUDE.md's Checks run before the move's pull request, or that it is merged only once the newer kit is installed. | Process gap | To triage | — | — |
| FB-82 | phase-kit, P6 try-a, try-c | No path for a project with no GitHub remote: `project-init` accepts a repository created later, but the plan's CI, the handover's prompt, `handover`, `phase-close`, `release` and CONTRACT.md §12 all need pull requests and `gh`. | Idea | To triage | — | — |
| FB-83 | phase-kit, P6 try-c | When a project moves to a newer contract while a phase is in progress on its own branch, that branch's CLAUDE.md still names the older contract, so every skill stops there. CONTRACT.md §12 said only that the branch takes the new section "when it next merges `main`". | Process gap | Accept: §12's last step merges `main` into each such branch. | `CT-9` | 0.2.0 |
| FB-84 | phase-kit, P6 try-c | CONTRACT.md §12 stops before the commit whatever the gates, and doesn't say whether a go-ahead that already includes the commit covers that stop. | Wording | To triage | — | — |
| FB-85 | phase-kit, P6 try-c | A "For later phases" row for a phase whose documents are already written is never read: `phase-docs` reads the rows only when it writes them. | Process gap | To triage | — | — |
| FB-86 | phase-kit, P6 try-a | A phase's documents can be written before the phase it depends on is done, and nothing brings them up to date once it closes: with its gate off, `phase-close` goes straight to `phase-start`. | Process gap | To triage | — | — |
| FB-87 | phase-kit, P6 try-a | Nothing says whether the change log of a SPEC taken as ready with its assumptions mentions them. | Wording | To triage | — | — |
| FB-88 | phase-kit, P6 try-b | For a SPEC changed during implementation, `phase-docs` moves the handover's decision into SPEC §4.5, but doesn't say whether the handover keeps its row, from which the pull request lists what is to review; and it records the decision before the SPEC's new version exists. | Process gap | To triage | — | — |
| FB-89 | phase-kit, P6 try-b | `phase-start` step 4 gives no commit message for the handover's status. | Wording | To triage | — | — |
| FB-90 | phase-kit, P6 try-b | `phase-close` steps 3 and 6 both add rows to "For later phases", and it isn't clear which one owns them. | Wording | To triage | — | — |
| FB-91 | phase-kit, P6 try-b | Neither the CLAUDE.md template's Commands nor `phase-docs` asks for the folder a command runs from. | Wording | To triage | — | — |
| FB-92 | phase-kit, P6 try-b | The commit name "Skills after PN" misleads when the review changes only CLAUDE.md. | Wording | To triage | — | — |
| FB-93 | phase-kit, P6, trying FB-83 | `check_docs.py` passes a document that still has a merge's conflict markers. | Idea | To triage | — | — |
| FB-94 | phase-kit, P6 try-d | `release` gives the form of one entry in the specification's Releases row, but not how to separate two, or what to do when an earlier entry has another form. | Wording | To triage | — | — |
| FB-95 | phase-kit, P6 try-d | The release notes link the acceptance record at the tag, where a check made after publishing can only say that it waits. | Process gap | To triage | — | — |
| FB-96 | phase-kit, P6 try-d | Between `release` and `phase-close`, the last phase's handover still gives `release` as its next step. | Process gap | To triage | — | — |
| FB-97 | phase-kit, P6 try-d | CONTRACT.md §10 keeps a patch version for fixes, and `release` doesn't say whether to check the version asked for against it. | Wording | To triage | — | — |
| FB-98 | phase-kit, P6 try-d | `release` step 8 doesn't run `check_docs.py` on what it records, as `CT-7` asks of every skill that changes a document. | Core fault | To triage | — | — |

## 3. Outside the kit

Lessons from the same rounds that belong to another layer (specification §4.3), noted here so they aren't lost:

| From | Lesson | Goes to |
|---|---|---|
| R1, the project's CLAUDE.md | Claude's Bash tool turns `\\` into `\` in heredocs, and `\u` escapes into characters: write such files with the Write or Edit tool. | User level, `~/.claude/CLAUDE.md` on Daniel's PC |
| R1, the project's CLAUDE.md | VS Code can start a shell in `f:\` instead of `F:\`, where `npx vitest` fails. | User level, as a note for Vitest projects |
| R1, the project's CLAUDE.md | Vitest and Playwright write JUnit reports only with their reporter options, and browser tests need normal waits under deliberate bugs. | The project's Commands; a web stack kit if a second web project comes |
