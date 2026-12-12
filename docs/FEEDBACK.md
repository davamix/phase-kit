# phase-kit — Feedback register

| | |
|---|---|
| **Status** | Round R1 and FB-25 to FB-30 triaged and agreed |
| **Last updated** | 2026-12-12 |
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

## 3. Outside the kit

Lessons from the same rounds that belong to another layer (specification §4.3), noted here so they aren't lost:

| From | Lesson | Goes to |
|---|---|---|
| R1, the project's CLAUDE.md | Claude's Bash tool turns `\\` into `\` in heredocs, and `\u` escapes into characters: write such files with the Write or Edit tool. | User level, `~/.claude/CLAUDE.md` on Daniel's PC |
| R1, the project's CLAUDE.md | VS Code can start a shell in `f:\` instead of `F:\`, where `npx vitest` fails. | User level, as a note for Vitest projects |
| R1, the project's CLAUDE.md | Vitest and Playwright write JUnit reports only with their reporter options, and browser tests need normal waits under deliberate bugs. | The project's Commands; a web stack kit if a second web project comes |
