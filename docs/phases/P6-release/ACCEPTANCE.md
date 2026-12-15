# phase-kit 0.2.0: Acceptance record

| | |
|---|---|
| **Status** | Every requirement passes, as each row of §4 says (2026-12-15) |
| **Version** | 0.2.0, with no build: the release is the tagged commit (CLAUDE.md's Release section) |
| **Commit** | The kit as of `7747fa9`; later commits change documents only, the CHANGELOG among them. Released from `955df78` |
| **Specification** | [SPECIFICATION.md](../../SPECIFICATION.md) v0.13 |
| **How** | [SPEC.md](SPEC.md) §6.2: checks A1–A9 |

This record says how each requirement that 0.2.0 adds or changes was checked before the release: by the scripts' automated tests, by running the whole lifecycle on an invented project twice, and by moving a real project to contract 2. It holds results and conditions only.

## 1. Environment

| Where | Details |
|---|---|
| Daniel's PC | Windows 11 Pro (10.0.26300), Git Bash from Git 2.47.1, PowerShell 7, Python 3.12.8, GitHub CLI 2.96.0, Claude Code 2.1.340 on 2026-12-15, and VS Code for A3 and A9 |
| CI, GitHub Actions | Six jobs: Ubuntu 24.04 with Python 3.9; the latest Ubuntu with the latest Python 3; the latest Windows from Git Bash and from PowerShell, each with Python 3.9 and the latest Python 3 |
| The runs' repositories | `davamix/shelf-life-on` and `davamix/shelf-life-off`, both private, with an invented program, Shelf Life; `davamix/phase-kit-try`, private, with an invented app, Plant Water |

**Which kit the checks used.** A2 to A6 ran with the kit as of `fd7e968`, already at version 0.2.0. What they found was then fixed in `87981a9`, `6633e7d`, `122d13e`, `f9bacac` and `7747fa9` (P6-D10, P6-D11). Their results still hold: each fix adds a rule where there was none, or corrects one that a run showed to be wrong, and none takes away a step that a check relied on. Each fix was tried again by itself ("The fixes", in §5). A1 ran after the last of them.

## 2. The build

None. The release is the commit of `main` that gets the tag `v0.2.0`, and Claude Code installs the plugin from it.

## 3. Automated tests

79 tests, with Python's `unittest`, all passing:

| Suite | Tests |
|---|---|
| `test_check_docs.py` | 33 |
| `test_deliberate_bugs.py` | 36 |
| `test_wait_ci.py` | 9 |
| `test_line_endings.py` | 1 |

- **On Daniel's PC:** from Git Bash and from PowerShell, after the kit's last change.
- **In CI:** the six jobs, on every push of pull request [#6](https://github.com/davamix/phase-kit/pull/6).
- **Shown able to fail:** P6's 5 new tests caught 13 deliberate bugs out of 13 (the handover's session log). P2 to P5 did the same for theirs.

## 4. Requirements

56 requirements: the 40 that 0.2.0 adds, the 14 that 0.1.0 delivered in part, and `WF-8` and `GT-4`, which nobody had tried before. "P4's tries" and "P5's tries" are in those phases' handovers. try-a to try-d are in §5, "The fixes".

| ID | How it was checked | Result |
|---|---|---|
| CT-8 | `test_check_docs.py`, `FindsInThePhases` | Pass |
| CT-9 | `FindsInThePlan`, `test_a_project_on_an_older_contract`; A6; try-c, which stopped before the commit with every gate off | Pass |
| DO-2, WF-4, WF-16, LS-2 | `FindsInThePhases`, its tests of "For later phases"; A2, A3, A4; try-a, for a release's last phase | Pass |
| DO-4, DO-8, DO-9 | `Passes`, `test_templates_pass`; A2, A4 | Pass |
| DO-7, DO-10, DO-11 | A2, A4: the README with no status, `.gitattributes`, and the status line before and after the release | Pass |
| WF-1, WF-13 | P5's tries; A2, with one round of questions; A4, with none | Pass |
| WF-6, WF-9, WF-10, WF-15 | `test_wait_ci.py`; P4's tries; A2, A4 | Pass |
| WF-7, WF-11 | A2, A3, A4; try-b, for the skills review | Pass |
| WF-8 | A4: two phases built at the same time, both merged and closed, with no status lost | Pass |
| WF-12, WF-14 | P4's tries; A3 | Pass |
| WF-17 | P4's tries; A2, A4; this phase's own pull request, a draft from its first task | Pass |
| GT-1, GT-5 | A2 and A3 with the gates on: each of the six stopped a session; A4 with them off | Pass |
| GT-4 | `Passes`, its two tests of `--list-assumed`; A5; try-a and try-b, whose items the list finds | Pass |
| TE-2 | `test_deliberate_bugs.py`, `Results`, `FindingBash`; A1 | Pass |
| TE-3, TE-9 | `FirstRun` | Pass |
| TE-4, TE-5, TE-11, TE-13 | `OwnReports`, `ExitCode`, `Timestamps`, `BugsFiles` | Pass |
| TE-6, TE-7, TE-8, TE-12 | `ReadingFailures`, with P6's 3 new tests | Pass |
| TE-10 | The skill used by the runs' sessions: 131 deliberate bugs in A2, and 172 in A4, all caught | Pass |
| RL-2, RL-4, RL-5 | A2, with an artifact and its hash; A4; try-d, for the artifact's name and the release's record | Pass |
| RL-6 | P4's tries | Pass |
| LS-4, LS-5, LS-6 | `FindsInClaudeMd`, `Passes`; P5's tries; A2 with the file on, A4 with it off | Pass |
| EX-8 | P5's tries; A2, whose sessions proposed two such notes and wrote neither | Pass |
| DS-1, DS-3 | P5's README; A9 | Pass |
| DS-2 | A7; A8 | Pass |
| KD-1, KD-2, KD-3 | A1, A7 | Pass |
| NF-1, NF-4 | A1 | Pass |
| NF-8 | `test_line_endings.py` | Pass |

## 5. Checks

### A1. The scripts and the kit's own checks (2026-12-15)

CLAUDE.md's Checks, after the kit's last change: `check_docs.py --templates` and `check_docs.py` give 0 errors and 0 warnings; both plugin validations pass; no skill has a positional parameter; the tests pass as §3 says. Pass.

### A2. The lifecycle with every gate on (2026-12-12)

Shelf Life, from its brief to release 1.0.0, in `davamix/shelf-life-on`: six `claude -p` sessions, and Daniel's A3.

- **Each gate stopped a session at least once:** `spec`, `plan`, `phase-spec`, `deviation`, `pr` and `skills`. No session went on where it should stop.
- **The start:** one round of four questions, and the repository made with the first commit.
- **The phases:** pull requests #1 and #2, each with full links and one CI run on its last commit.
- **The release:** `shelf-life.pyz`, built twice with the same bytes. The session showed the notes and stopped, and published only with the go-ahead. The downloaded file has the notes' SHA-256, and prints `shelf-life 1.0.0`.

Pass. It gave findings F1 to F7, F9 to F28, and F8 in part.

### A3. The user's part of that run (Daniel, 2026-12-12)

In VS Code. The pull request's links opened the right documents, and Daniel merged it. "PR is merged, close P1" closed the phase, proposed three changes and waited. "Write P2's documents" wrote them and stopped. "Agreed, start P2" gave one commit with both statuses. The SPEC's version went up rather than staying, rightly: an answer had corrected a plan decision that it quotes. Pass.

### A4. The lifecycle with every gate off (2026-12-12 to 2026-12-15)

The same program from another brief, in four phases, in `davamix/shelf-life-off`: five sessions.

- **No question and no stop** from the brief to the release's go-ahead, which the last phase waited for.
- **P2 and P3 were built at the same time,** by two sessions started in the same second, in two worktrees. Both were `In progress` on `main` at once, each changed only its own files, and both were merged and closed with no status lost.
- **The release:** 1.0.0, with no build. Its published notes are the ones agreed.

Pass. It gave findings F8, F29 to F40.

### A5. The review of what was assumed (2026-12-15)

Asked what it had assumed, a new session listed all of it, and changed nothing. That included what `--list-assumed` missed at the time (F8, F41). Then one review round: most items became `Agreed`, `EX-4` changed and reached the plan and P3's SPEC, and `ST-2` stayed to review. The specification went to v0.3. Pass. It gave findings F41 to F48.

### A6. A real project moved to contract 2 (2026-12-15)

[exam-practice-simulator](https://github.com/davamix/exam-practice-simulator), built with kit 0.1.0.

- **Without a go-ahead,** a session asked for a change to its specification stopped, offered the move, and changed nothing.
- **With it,** a second session moved it on the branch `contract-2`. Daniel saw its 34 "For later phases" rows before the commit.
- **Pull request [#6](https://github.com/davamix/exam-practice-simulator/pull/6)** changes documents only. `check_docs.py` gives 0 errors there, where it gave 7, and CI passes. The project's own check finds no real question content.

Pass. Daniel merged it as part of A9. It gave findings F49 to F56.

### The fixes, tried again (2026-12-15)

| Fix | How it was tried | Result |
|---|---|---|
| F41, F31: the two scripts | 3 new tests, 7 deliberate bugs, all caught | Pass |
| F8, F20: decisions taken with a gate off; a release's last SPEC | try-a, a new session: an invented app from its brief to both phases' documents, every gate off. `--list-assumed` finds its 9 plan decisions and 10 SPEC decisions. The last SPEC lists the release's 22 requirements, each with a test or a check. | Pass |
| F29, F42: a deviation, and a change of the skills review | try-b, a new session in the same project: `--list-assumed` finds both | Pass |
| F34, F35: several sessions on `main` | By hand, on a scratch repository: a refused push, and `main` in another worktree | Pass |
| F53: the move's stop | try-c, a new session: the gates off and the commit allowed, and it still stopped to show the rows | Pass |
| The branch of a phase in progress, after a move | By hand, on try-c's project: 4 errors on the branch before it merged `main`, none after | Pass |
| F19, F25, F40: the artifact's name; the record after publishing | try-d, a new session: 1.0.1 of Plant Water, published in `davamix/phase-kit-try`. The file kept the name a requirement fixes, with the hash in the notes, and the results after publishing went into the acceptance record and the handover. | Pass |
| F3: the template's deliberate-bugs row | Read. The runs' sessions had already worked that way: each recorded a `unittest` command with no report. | Pass |

### A7. The documents (2026-12-15)

- **The version:** plugin.json says 0.2.0, the CHANGELOG has the entry 0.2.0 with its date, and the README's example installs `v0.2.0`.
- **The specification** is at v0.13: v0.12 brought it to 0.2.0, and v0.13 names `FB-83` (P6-D11). It doesn't mention `wait_ci.sh` any more, and its In column gives `0.2.0` to 54 of the 56 requirements of §4 here, and `0.1.0` to `WF-8` and `GT-4`.
- **The feedback register** gives release 0.2.0 to each of `FB-1` to `FB-30`, and has every finding of the runs and the tries, as `FB-31` to `FB-98`.

Pass.

### A8. The published release (2026-12-15)

[v0.2.0](https://github.com/davamix/phase-kit/releases/tag/v0.2.0): published, neither a draft nor a pre-release, with no file. The annotated tag is on `955df78`, pull request #6's merge commit, where CI passed and plugin.json says 0.2.0. The published notes are the ones Daniel agreed, and their links open files that exist. Pass.

### A9. The upgrade (Daniel, 2026-12-15)

In VS Code, in exam-practice-simulator's folder, with the released kit:

- **The upgrade** from 0.1.0: the marketplace refreshed, then the plugin updated, with no problem. `claude plugin list` gives 0.2.0, enabled.
- **The skills:** in a new session, `/phase-kit` lists all nine.
- **The moved project:** Daniel merged its pull request #6 (`2749f15`), and CI passes on its `main`. Asked "Which phases can start?", `phase-start` didn't stop about the contract. It answered that none can, since P1 to P4 are `Done`, and said what a new release needs first.

Pass.
