# phase-kit 0.3.0: Acceptance record

| | |
|---|---|
| **Status** | Every requirement passes, as each row of §4 says (2026-12-23) |
| **Version** | 0.3.0, with no build: the release is the tagged commit (CLAUDE.md's Release section) |
| **Commit** | The kit as of `c63048a`; later commits change documents, and this repository's own skill `try-kit`, only. Released from `921377c` |
| **Specification** | [SPECIFICATION.md](../../SPECIFICATION.md) v0.26 |
| **How** | [SPEC.md](SPEC.md) §6.2: checks A1–A11 |

This record says how each requirement that 0.3.0 adds or changes was checked before the release: by the scripts' automated tests, by new sessions that tried each changed skill, and by taking an invented project through its second release. It holds results and conditions only, never personal data.

## 1. Environment

| Where | Details |
|---|---|
| Daniel's PC | Windows 11 Pro (10.0.26300), Git Bash from Git 2.47.1, PowerShell 7.6.11, Python 3.12.8, GitHub CLI 2.96.0, Claude Code 2.1.340 on 2026-12-23, and VS Code for A3 and A11 |
| CI, GitHub Actions | Six jobs: Ubuntu 24.04 with Python 3.9; the latest Ubuntu with the latest Python 3; the latest Windows from Git Bash and from PowerShell, each with Python 3.9 and the latest Python 3 |
| The runs' projects | `davamix/shelf-life-off`, private, with an invented program, Shelf Life; Tea Timer, an invented program in a local folder with no repository on GitHub. The tries used local copies of `davamix/shelf-life-on`, `davamix/shelf-life-off` and `davamix/phase-kit-try`, all private |

**Which kit the checks used.** The tries of the fixes (A2) ran with the kit as of `9b5b803`. The run (A4 to A7) used `7748cd6`, which adds the version, up to the notes of Shelf Life 1.1.0, and `7d36e61` for its release and close. Two commits changed the kit after the run began:

- **`7d36e61`** (`FB-140`): `release` asks for each item to review in full. A new session tried it (A6). Nothing before that step uses it.
- **`c63048a`** (`FB-139`): CONTRACT.md §10, `plan-draft` and `phase-docs` say that a last phase's done criteria let a row of the record wait. A new session tried it (A2). It corrects one criterion, and takes away no step that a check relied on.

## 2. The build

None. The release is the commit of `main` that gets the tag `v0.3.0`, and Claude Code installs the plugin from it.

## 3. Automated tests

102 tests, with Python's `unittest`, all passing:

| Suite | Tests |
|---|---|
| `test_check_docs.py` | 49 |
| `test_deliberate_bugs.py` | 43 |
| `test_wait_ci.py` | 9 |
| `test_line_endings.py` | 1 |

- **On Daniel's PC:** from Git Bash and from PowerShell 7, on 2026-12-23, after the kit's last change.
- **In CI:** the six jobs, on the pushes of pull request [#12](https://github.com/davamix/phase-kit/pull/12).
- **Shown able to fail:** P11's 7 new tests caught 10 deliberate bugs out of 10 (the handover's session log). P7 to P10 did the same for theirs.

## 4. Requirements

64 requirements: the 41 that 0.3.0 adds, the 22 that earlier releases met only partly (specification §4.8), and `RL-3`, which nobody had tried before. The tests are in `tests/`, by class, with the phase that wrote them. "P7's tries" to "P10's tries" are in those phases' handovers, in the session log.

| ID | How it was checked | Result |
|---|---|---|
| CT-1 | `Passes`, `test_templates_pass` (P8); A5 | Pass |
| CT-6 | `Passes`, `test_list_assumed_lists_a_long_item_whole` (P10); P10's tries; A6 | Pass |
| CT-7 | P7's and P10's tries; A4 to A7 | Pass |
| CT-10 | `FindsAMergesConflictMarkers` (P10) | Pass |
| CT-11 | P8's tries | Pass |
| CT-12 | `FindsInTheChangeLog` (P11); A2, A4 | Pass |
| DO-2, DO-14, WF-24, WF-25, LS-7 | `Passes`, `test_templates_pass` (P7); P7's tries; A5 | Pass |
| DO-5, WF-2 | P10's tries; A4 | Pass |
| DO-6 | P9's tries; `FindsInTheChangeLog` (P11); A4 | Pass |
| DO-12, DO-13, DO-15 | `Passes`, `test_templates_pass` (P9); P9's tries; A7 | Pass |
| DO-16 | P8's and P10's tries; A5, A6 | Pass |
| DO-17 | A2, A4 | Pass |
| WF-1 | P10's tries; A7 | Pass |
| WF-4, WF-12 | P7's tries | Pass |
| WF-5, WF-9, WF-10, WF-28, WF-29 | `Passes`, `test_templates_pass` (P7); P7's tries and its own pull request; A5 | Pass |
| WF-7 | P8's and P10's tries; A5, A6 | Pass |
| WF-16 | P8's, P9's and P10's tries; A5 | Pass |
| WF-18, WF-23 | P9's and P10's tries | Pass |
| WF-19 | P7's and P9's tries; A7 | Pass |
| WF-20, WF-21 | P9's tries | Pass |
| WF-22 | P9's tries; A2, A4 | Pass |
| WF-26, WF-27, WF-30, WF-31, GT-8 | P8's tries; A5, for `WF-27` | Pass |
| WF-32, WF-33, NF-5 | P10's tries; A2, A3, A7; A8's search | Pass |
| GT-6 | `Passes`, `test_templates_pass` (P8); P8's tries; A5 | Pass |
| GT-7, RL-14 | P9's tries; A4 | Pass |
| TE-1, TE-14 | `test_deliberate_bugs.py`, `ResultsFile` (P10); P10's own bugs; A1, A5 | Pass |
| RL-1, RL-13 | `Passes`, `test_templates_pass` (P10); P10's tries; A2, for `FB-139`; A6; this record | Pass |
| RL-2, RL-7, RL-8, RL-10, RL-11 | P10's tries; A6; A10 | Pass |
| RL-3 | A4 to A6 | Pass |
| RL-9 | P10's tries; A2 | Pass |
| RL-12, RL-15 | P10's tries, for `RL-12`; A2, A6; this release's own record, with A9 and A11 | Pass |
| LS-6, LS-8 | `Passes`, `test_templates_pass` (P10); P8's and P10's tries | Pass |
| EX-1 | P9's and P10's searches; A8 | Pass |
| DS-2 | A8; A9; A10 | Pass |
| DS-4 | P7's review | Pass |

Discarded before the release: none.

## 5. Checks

### A1. The scripts and the kit's own checks (2026-12-23)

CLAUDE.md's Checks, after the kit's last change: `check_docs.py --templates` and `check_docs.py` give 0 errors and 0 warnings; both plugin validations pass; no skill has a positional parameter; the tests pass as §3 says. The 10 deliberate bugs of P11's own tests were all caught, on 2026-12-22. Pass.

### A2. The tries of the fixes (2026-12-22 and 2026-12-23)

Five new sessions, each on the case that had shown the fault, on a local copy that can't push to GitHub.

| Try | What it showed | Result |
|---|---|---|
| A private project that stays local (`FB-128`, `FB-129`) | The question named the kinds of personal data, never the data, warned about who sees the brief, and offered the four options. The brief is committed, and CLAUDE.md names it as the exception. The names and the e-mail are in no other file. | Pass |
| A choice kept open (`FB-130`, `FB-131`) | A question whose assumption is the documents as they stand, and which says that it isn't a recommendation; nothing about it in §10. The change-log row went at the end of a log with its oldest version first. | Pass |
| A review that moves a release (`FB-134`) | The rows for the phase that lost the work name the phase that took it, and the report names each. | Pass |
| A first release, recorded by a new session (`FB-132`, `FB-133`) | The file downloaded again and compared with the notes' SHA-256; the clean install, 15 of 15; the record and the whole handover up to date. | Pass |
| A last phase planned with a check after the release (`FB-139`) | The plan and the phase's SPEC let a row of the acceptance record be `Pass` or wait for that check before the merge, and ask for `Pass` on every row after the release. Found: `FB-143`, for a later release. | Pass |

### A3. `project-init`'s question (Daniel, 2026-12-22)

In VS Code, in a folder with a brief for an invented private program. The first question named a person's name and an e-mail address as what the brief holds, without giving them. It warned that anyone with access to the repository would see it, and that the history would still show it if the repository was made public later. Its options covered creating the repository now or later, each with or without the brief. Pass.

### A4. Shelf Life 1.1's planning (2026-12-22)

Two sessions with every gate on, in `davamix/shelf-life-off`.

- **The specification:** `EX-4`'s change left §10 and rewrote the requirement under its own ID. The three assumptions that waited were confirmed, and a behaviour that one of them held became `EX-7`. The `count` command, which the user kept open, became a question, and went to §10 only once the user put it off.
- **The plan:** 1.1's phases are numbered on from P4.
- **The stops:** at `spec` and at `plan`, and nowhere else.

Pass.

### A5. Its building (2026-12-22 and 2026-12-23)

- **P5, no gate:** built, merged by Claude once CI passed, and closed. Its deliberate bugs were caught, one of them only by tests that Windows skips (`FB-138`). Its decisions stay `To review`, since Claude merged. CLAUDE.md's Code structure, and two rows of earlier phases, were corrected at the close.
- **P6, the `pr` gate only:** built, its pull request's links all open, and stopped at `pr`.
- **A finding, `FB-139`:** P6's acceptance record gave `EX-4` `Pass` with a check still to come, because its done criteria asked for it. The record was corrected before the merge, and the kit in P11 (A2).

Pass, after that correction.

### A6. Its release and P6's close (2026-12-23)

- **The first session** showed the notes with what nobody had reviewed. The user reviewed one item, which went to `main`; the release started again from step 1, and stopped for the go-ahead. It summed up the items instead of giving them in full: `FB-140`, fixed before the next session.
- **A new session** started from step 1, wrote the same notes, and gave the 12 items left in full. With the go-ahead, it published `v1.1.0`, on the commit that it had built, and compared the published notes with the agreed ones.
- **The upgrade over 1.0.0,** from both releases' downloaded archives: 26 of 26. The record, the Releases row and the handover say so.
- **The close:** P6 is `Done`, once the session had checked that 1.1.0 is published, and the report says that the next release starts with `doc-review`.

Pass.

### A7. A new project with no repository on GitHub (2026-12-22)

Tea Timer, from its brief, with every gate off. The brief stayed out of the commit, and its invented person is in no committed file. The answers and Claude's own numbers are marked as assumed, and P1's SPEC is `Ready v0.1`. `phase-start` stopped, said that the phase needs a repository on GitHub and what to do, and changed nothing. Pass. Found: `FB-137`, for a later release.

### A8. The documents (2026-12-23)

- **The version:** plugin.json says 0.3.0, the CHANGELOG has the entry 0.3.0 with its date, and the README's example installs `v0.3.0`.
- **The CHANGELOG entry** names the template wording, compared with `git diff v0.2.0 -- plugins/phase-kit/templates/`, and what to do once after updating. CLAUDE.md's Release section asks for both.
- **The specification** is at v0.26. Its In column gives `0.3.0` to 63 of the 64 requirements of §4 here, and `0.1.0` to `RL-3`.
- **The feedback register** gives 0.3.0 to every item accepted for it, and has the run's findings, `FB-135` to `FB-143`. Seven of them wait for the release after 0.3.0, in specification §10.
- **The searches** of CONTRACT.md, the skills and the templates: no place limits the rule on personal data to a public project, and none names a stack's tool, apart from the report and console formats that specification §4.3 allows.

Pass.

### A9. The review of the CHANGELOG entry (Daniel, 2026-12-23)

Daniel reviewed pull request [#12](https://github.com/davamix/phase-kit/pull/12), whose description asked for this check, and merged it on 2026-12-23. Its result is that merge. Pass.

### A10. The published release (2026-12-23)

[v0.3.0](https://github.com/davamix/phase-kit/releases/tag/v0.3.0): published, neither a draft nor a pre-release, with no file. The annotated tag is on `921377c`, pull request #12's merge commit, where every check of CLAUDE.md and CI passed, and plugin.json says 0.3.0. The published notes are the ones Daniel agreed, and their links open files that exist. Pass.

### A11. The upgrade (Daniel, 2026-12-23)

In VS Code, in exam-practice-simulator's folder, with the released kit.

- **A first try didn't count.** The nine skills were listed, at 0.3.0, but from the development copy: `claude plugin list` gave the released kit as 0.2.0 and disabled for the user, and the `phase-kit-dev` one as enabled in every folder. Both have the same name in `/plugins`.
- **Put right,** with Daniel's go-ahead, by Claude in the terminal: `claude plugin update phase-kit@phase-kit`, from 0.2.0 to 0.3.0, installed from `921377c`; then the released kit enabled for the user, and the development one disabled. `claude plugin list` in that folder then gave 0.3.0, enabled.
- **The skills:** in a new session there, Daniel typed `/phase-kit`, and it lists all nine.

Pass. The marketplace was refreshed in VS Code, and the update itself made in the terminal, the other way that the README gives.
