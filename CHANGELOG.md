# Changelog

## 0.4.0 — 2026-12-24

A licence, and a kit that keeps to its own projects. Triaged in the feedback register as `FB-144` and `FB-145`. Contract version 2, unchanged: existing projects keep working as they are.

- **Licence:** the kit is under the MIT licence. The documents it writes in your project belong to your project, and need no notice.
- **In a project that isn't built with the kit,** one whose CLAUDE.md has no Kit line, the seven skills that need a phase-kit project say so and stop, changing nothing. Each skill's description says which projects it is for, so that words such as "wrap up the session" or "release version 1.2" no longer start one elsewhere. This matters when the kit is installed for all your projects. `project-init` starts projects, as before. `deliberate-bugs` works in any project when you ask for it, and leaves the documents of one that isn't the kit's alone.
- **What the kit runs, writes and sends** is listed in [the plugin's own README](plugins/phase-kit/README.md#what-it-runs-writes-and-sends), new in this release, with three examples and what to do when something goes wrong.
- **[A privacy statement](PRIVACY.md) and [a security contact](SECURITY.md):** the kit collects nothing, and a vulnerability can be reported in private.
- **An icon** for the plugin.
- **Template wording you may want to copy** into an existing project: none. No template changed.
- **Once after updating:** nothing.

## 0.3.0 — 2026-12-23

What building and releasing 0.2.0 showed, and 0.3.0's own tries: mostly steps that nobody had defined, triaged in the feedback register as `FB-40` to `FB-134`, `FB-139` and `FB-140`. Contract version 2, unchanged: existing projects keep working as they are.

- **Starting a project:** `project-init` works with nobody to answer, and reports the defaults it took. A brief file stays out of a public project's repository; a private one keeps it only if you say so, once you've been told what personal data it holds. No project's repository gets personal data or secrets, and CLAUDE.md says where they go instead. A requirement's Source says who decided its numbers, and the report lists the texts Claude worded for you to read. A project needs its repository on GitHub before P1, and `phase-start` stops without it.
- **Reviews:** `doc-review` adds a requirement for a behaviour you confirmed, moves the worked example's data with a limit, and searches the plan and the handovers for what it changes, the rows of a phase that loses work included. A change for a release not planned yet waits in §10. A question about the specification that a review of the plan opens goes there first. A choice you keep open becomes a question with no recommendation. `plan-draft` keeps the phases that the specification fixes.
- **Writing and building a phase:** quick measurements while a SPEC is written, questions that wait for a task's measurement, and each result says how it was observed. Each task's commit updates the handover. A check made another way has its place, and a decision moved into the SPEC keeps its row. A pull request links SPEC.md on `main`, and the documents are checked after a SPEC's review.
- **Closing a phase:** your merge agrees the decisions that the pull request lists. A close brings the SPECs of other phases up to date, so a `Ready` one can become a draft again, and compares the phase with those closed meanwhile. It corrects CLAUDE.md's Code structure and the rows for later phases that its work made untrue, writes its proposals down before it asks, and gives dates in your time zone and CI's result with its commit. `phase-start` stops on a merged phase or a missing branch, and a phase in progress takes a newer SPEC from `main` between two tasks.
- **Releases:** a last phase's done criteria let the acceptance record wait for the checks made after the merge. Before your go-ahead, `release` shows whether the version fits, and each item that nobody has reviewed, in full; a new session shows the notes again. After your go-ahead, the tag's commit and the published notes are checked, each check that the acceptance record waits for is made from the published release, and the handover says that the release is out. A first release is tried as a clean install.
- **`check_docs.py`** finds a merge's conflict markers, checks a change log's order and its newest version, and lists each assumed item whole. **`deliberate_bugs.py`** writes its results to `results.txt` too.
- **Template wording you may want to copy** into an existing project:
  - **CLAUDE.md:** the Git section's rule against personal data and secrets, for every project, with where they go instead, and without the kit feedback file; the repository's line, created before P1; the line above Commands, which run from the repository's root; no stack's tool in the deliberate-bugs row.
  - **The specification:** the Source list, which says who decided what a requirement says; §4.4, whose data is the only data the repository shows; §6, whose first column a project without screens renames; §10's introduction, on what waits for a release's planning; "Newest first." above the change log.
  - **The plan:** the examples of shared files; "Newest first." above the change log.
  - **A phase SPEC:** §4.3, where a measured result says how it was observed; §9, where a question waits for the task that measures it; "Newest first." above the change log.
  - **The handover:** each task's commit updates it, in its introduction and the prompt's second step; a task's statuses; the legends of "Decisions and deviations", "Pending wiring" and "For later phases".
  - **The acceptance record:** `Waits for An`, a line for the requirements discarded before the release, and no personal data in any repository.
  - **The brief:** what happens to a brief saved as a file.
- **Once after updating:** ask for a review of the assumptions ("What did you assume?"). A decision that your merge agreed before 0.3.0 can still say `To review`.

## 0.2.0 — 2026-12-15

The first feedback round: the 24 problems that the first project built with the kit found, and 16 more found while building this release. Contract version 2.

- **Contract 2:** each HANDOVER.md has a "For later phases" section, which `handover` and `phase-close` fill and `phase-docs` reads. A project on contract 1 is offered the move, as CONTRACT.md §12 says, and moved only with your go-ahead, after you have seen what goes into the section.
- **Deliberate bugs on Windows, with results to trust:** the runner finds Git Bash (or the Bash that `PHASE_KIT_BASH` names), runs the command once before any bug, counts only the reports of each bug's own run, shows the first line of each failure, tells a file that didn't load from a failing test, reads `unittest`, keeps accented letters on Windows, and exits 0 only if every bug was caught. `--by-exit-code` is for checks without tests, such as a type check.
- **`wait_ci.py`** replaces `wait_ci.sh`: no shell needed, with `--interval` and `--timeout`.
- **`check_docs.py`** warns about a question left open in a `Done` phase, names the way to move an older project, checks CLAUDE.md's `Kit feedback` line, and reads a table row with a backslash in code.
- **Phases:** each manual check says who makes it and when, and `handover` waits for yours. Pull requests have full links and one CI run, and can open early as a draft. A SPEC agreed without changes keeps its version, and "agreed, start it" is one commit.
- **Review gates:** CONTRACT.md §5 and the README list every stop of each gate, the one before the next phase's documents included. What Claude decides with a gate off can always be found: the plan's and a SPEC's decisions start with `Assumed:`, and `check_docs.py --list-assumed` lists them with the rest.
- **Phases in parallel:** CONTRACT.md §6 says what to do when a push to `main` is refused, and when another worktree has `main`.
- **Releases:** a release's last phase ends with its merge, then `release`, then `phase-close`. That phase's SPEC lists every requirement of the release, with what shows it. `release` handles a project with no build, a file whose name must not change, and a change you ask for on seeing the notes, and it records the checks made after publishing.
- **Starting a project:** one question about the repository, never the kit's own; a README with no status to go out of date; a `.gitattributes`; a status line in CLAUDE.md that names releases, not documents. Notes about one machine are proposed for `~/.claude/CLAUDE.md`.
- **Kit feedback:** a project can keep a file of what it finds wrong with the kit, on by default. `phase-close` offers to file its items as issues, only with your go-ahead.
- **The kit's repository** is built with the kit: a specification, a plan, a feedback register, and tests run in CI on Linux and Windows.

## 0.1.0 — 2026-12-07

First version, for testing on a new project. Contract version 1.

- **CONTRACT.md:** the documents, their required sections, IDs, statuses, git rules, lifecycle and releases in one place, generalised from workout-timer and pills-reminder.
- **Review gates** (`spec`, `plan`, `phase-spec`, `deviation`, `pr`, `skills`), set in CLAUDE.md and changeable per session. With a gate off, Claude takes its draft assumption and marks it `Assumed` or `To review`; `doc-review` lists them for a later review.
- **CLAUDE.md budget** (12 KB): CLAUDE.md holds only what every session needs; lessons for one layer or a few phases go into project skills. `check_docs.py` warns above the budget, and `phase-close` proposes what to move.
- **Pending-wiring register,** plan §5.4: `phase-close` registers each phase's items as `W-n` and marks those it completes, and `phase-docs` reads the register instead of every handover.
- **`check_docs.py`:** checks a project, or the kit's templates, against the contract, and lists what was assumed.
- **Skills:** `project-init` and `plan-draft` (new); `doc-review`, `phase-docs`, `phase-start`, `handover`, `phase-close`, `deliberate-bugs` and `release`, generalised from pills-reminder. `deliberate-bugs` now runs any test command, reading JUnit XML or TRX reports, and keeps a file's line endings. `phase-close` sorts lessons by who needs them, and proposes kit feedback as GitHub issues.
- **Templates:** specification, plan, phase SPEC, HANDOVER, ACCEPTANCE, CLAUDE.md and a brief.
