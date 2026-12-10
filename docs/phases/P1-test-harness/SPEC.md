# P1 — Test harness: Specification

| | |
|---|---|
| **Status** | Ready v0.4 |
| **Phase** | P1, see [implementation plan §5](../../IMPLEMENTATION_PLAN.md#5-phases) |
| **Depends on** | — |
| **Branch** | `phase/p1-test-harness` |
| **Handover** | [HANDOVER.md](HANDOVER.md) |

This document holds everything needed to implement the phase. Working on it shouldn't require reading the full specification or plan.

## 1. Goal

The kit's scripts and documents are checked automatically on every pull request and every push to `main`, on Linux and on Windows from Git Bash and from PowerShell. The checks cover what 0.1.0's scripts do today, so that P2 and P3 can change them safely. A Windows checkout of the kit keeps LF line endings, and a project skill builds a scratch project to try the kit on.

## 2. Requirements covered

The text of each requirement is quoted from [SPECIFICATION.md](../../SPECIFICATION.md) (version v0.6). This phase also settles the kit's part of the feedback item `FB-10`; its project part, `DO-10`, is P5's.

| ID | Requirement (quoted) | What this phase does for it |
|---|---|---|
| NF-4 | The kit's scripts have automated tests, run in CI on Windows and on Linux before each release. | Tests for `check_docs.py` and `deliberate_bugs.py`, and the CI workflow that runs them. `wait_ci.sh` gets its tests in P2, which rewrites it in Python. |
| NF-8 | The kit's own scripts and text files keep LF line endings in every checkout, Windows included. | `.gitattributes`, the files renormalised, and a test that fails on a carriage return in any text file of the checkout. |
| KD-1 | The kit's repository follows its own contract: this specification, a plan, phase folders in `docs/phases/`, and a CLAUDE.md in the template's form, all checked by `check_docs.py`. | CI runs `check_docs.py` on this repository and on the templates. |

### 2.1 Quoted from the specification and the plan

- **Windows first** (specification `NF-1`): "every script and skill works on Windows 11 from Git Bash and from PowerShell, as well as on macOS and Linux. A script that runs a project's command finds its shell explicitly, never by a bare name the system may resolve to another program." `deliberate_bugs.py` doesn't do this yet: it starts a bare `bash`, which on Daniel's PC is WSL's launcher (`FB-1`). P2 fixes it; P1 only measures what CI's Windows runners do.
- **Dependencies** (`NF-2`): "The scripts need only Python 3.9 or later with its standard library, git, and the GitHub CLI". The tests follow the same rule (plan §3).
- **Test data** (`NF-5`): "A public project gets no personal data or secrets. Examples and test data use its specification's example." The sample project here uses an invented plant-watering app.
- **Test evidence** (`TE-1`): "A new test that passes on its first run is shown able to fail with deliberate bugs, one at a time, each file restored byte for byte, and the handover records which tests caught each bug."
- **D-8:** "The tests live in `tests/` at the repository's root, outside the plugin, so installs don't carry them. They build every project they need in temporary folders, from the kit's templates, with invented data."
- **D-9:** "CI runs on pull requests and on pushes to `main`: the template check, this repository's check, the tests and the search for positional parameters. `claude plugin validate` stays a local check." The runners don't have the Claude Code CLI.
- **Plan §4, testing strategy:** "Skills can't be unit-tested. Each phase that changes a skill tries it in a session that loads the kit being built, on a scratch project made with `SK-1`, and its handover says what was tried."
- **Plan §6.1:** "From P3 on, sessions load the kit being built. Once this repository follows contract 2, the installed 0.1.0 stops on it (`CT-3`). […] The way to load the kit being built in the VS Code extension is measured in P1; in the CLI it is `claude --plugin-dir ./plugins/phase-kit`."
- **Plan §7, SK-1:** "`try-kit`: Builds a scratch project from the kit's templates in a temporary folder, and runs the kit being built on it: the checker, a skill's steps, a deliberate-bugs run. Every phase that changes a skill or a script uses it."
- **Plan §5.4, W-1:** "If P1 measures that a bare `bash` isn't Git Bash on GitHub's Windows runners, the `deliberate_bugs.py` tests that start a shell are marked as expected to fail on Windows. P2 finds Git Bash (D-3) and removes the marks."
- **The scripts today** (release 0.1.0): `check_docs.py` checks a project, or with `--templates` the kit's templates, against CONTRACT.md, and `--list-assumed` lists what was taken without review; it exits 1 on an error. `deliberate_bugs.py run <bugs> <out> '<command>'` applies each bug, runs the command with `bash -c`, restores the file byte for byte, and prints one line per bug and a total; `list <bugs>` lists the bugs.

### 2.2 From earlier phases

None: P1 is the plan's first phase. What it builds on is 0.1.0's own testing, done by hand in a Linux cloud session when the kit was written (2026-12-07):

- **`check_docs.py`:** a sample project built from the templates passed, and 14 deliberate breakages were each found: a renamed heading, a repeated requirement ID, a requirement no phase covers, an unknown Source, a discarded requirement still listed, a phase in progress without its folder, a dependency on an unknown phase, a wiring item for an unknown phase, a wiring status that isn't valid, a contract version that doesn't match, a wiring ID missing from the register, a Review value that isn't valid, a repeated task ID, and a table with the wrong columns. Also a gate that doesn't exist, CLAUDE.md over its budget, and a phase folder the plan doesn't list. The same project with Windows line endings passed.
- **`deliberate_bugs.py`:** a small pytest project, with a file in Windows line endings: bugs caught by name from a JUnit report, one not caught, one not applied, one that broke the syntax, and an interrupted run, each file restored byte for byte.

These checks were never saved. P1 makes them permanent, without pytest.

## 3. Scope

### In scope

- Measuring, on GitHub's runners, which program a bare `bash` starts from Python on Windows, and whether `setup-python` still installs Python 3.9, which the runners no longer have pre-installed (Q1).
- Measuring, with Daniel on his PC, how the VS Code extension can load the kit from a checkout of this repository.
- `tests/`: a sample project builder, test helpers, and tests for `check_docs.py`, `deliberate_bugs.py` and line endings.
- `.github/workflows/ci.yml`.
- `.gitattributes`, and the files renormalised.
- `SK-1`, the `try-kit` project skill.
- CLAUDE.md's Skills, Commands, Checks and Code structure.

### Out of scope

- Any change to what the scripts do: `deliberate_bugs.py` and the CI wait are P2's, `check_docs.py` is P3's.
- Tests for `wait_ci.sh`: P2 replaces it with `wait_ci.py`, and tests that.
- Tests for skills: they can't be unit-tested; `SK-1` is how phases try them.
- `claude plugin validate` in CI (D-9).
- A `.gitattributes` for projects: P5 (`DO-10`).

## 4. Design

### 4.1 Packages and files owned

New:

- `tests/support.py`: helpers shared by the tests.
- `tests/sample_project.py`: builds the sample project, as a module and as a command.
- `tests/test_check_docs.py`, `tests/test_deliberate_bugs.py`, `tests/test_line_endings.py`.
- `.github/workflows/ci.yml`.
- `.gitattributes`.
- `.claude/skills/try-kit/SKILL.md`.

Shared files changed:

- `CLAUDE.md`: the Skills list (`try-kit`), the Commands table (the tests, the sample project), the Checks (step 4 becomes the tests), and the Code structure (`tests/`, `.github/workflows/`, `.claude/skills/`).
- Every text file, renormalised by `.gitattributes`. Files committed from Linux already have LF, so this should change nothing; T6 checks it.

### 4.2 Interfaces and data

**`tests/sample_project.py`**

```python
def build(root: pathlib.Path, *, crlf: bool = False) -> pathlib.Path:
    """Writes the sample project into root, which must be empty or not exist, and runs `git init` there.
    Returns root. With crlf=True, every Markdown file gets Windows line endings."""
```

As a command: `python3 -I tests/sample_project.py <folder>`. It refuses a folder that exists and isn't empty, and prints the folder it wrote.

**`tests/support.py`**

```python
KIT: pathlib.Path                          # plugins/phase-kit
def script(name: str) -> pathlib.Path      # plugins/phase-kit/scripts/<name>
def run_script(name: str, *args: str, cwd: pathlib.Path, timeout: int = 120) -> subprocess.CompletedProcess
    # runs [sys.executable, "-I", script(name), *args] in cwd, with text output, never raising on exit codes
def edit(path: pathlib.Path, old: str, new: str) -> None
    # replaces old, which must occur exactly once, keeping the file's line endings
```

**Running the tests:** `python3 -I -m unittest discover -s tests -v`, from the repository's root, on every system. Each test builds what it needs in its own `tempfile.TemporaryDirectory()`.

**CI** (`.github/workflows/ci.yml`): one job, `checks`, on `pull_request` and on `push` to `main`, with `permissions: contents: read`. Its matrix:

| `os` | `shell` | Python |
|---|---|---|
| `ubuntu-24.04` | `bash` | 3.9 |
| `ubuntu-latest` | `bash` | latest 3.x |
| `windows-latest` | `bash` (Git Bash) | 3.9, latest 3.x |
| `windows-latest` | `pwsh` | 3.9, latest 3.x |

The runners no longer have Python 3.9 pre-installed: `setup-python` downloads it at the start of those jobs (Q1). On Linux, only Ubuntu 24.04 still has it: `ubuntu-latest` is Ubuntu 26.04, whose oldest Python is 3.10 (Q3).

Steps, each with the matrix's shell: `actions/checkout`, `actions/setup-python`, then:

1. `python -I plugins/phase-kit/scripts/check_docs.py --templates`
2. `python -I plugins/phase-kit/scripts/check_docs.py`
3. `python -I -m unittest discover -s tests -v`
4. In the Bash jobs only: `! grep -n '\$[0-9]' plugins/phase-kit/skills/*/SKILL.md`

### 4.3 Behaviour

#### 4.3.1 The sample project

The same project as 0.1.0's hand test: *Plant Water*, an invented app that reminds you to water your plants. It follows contract 1 and passes `check_docs.py` with no error and no warning:

- **Specification:** areas `PL` (plants) and `WT` (watering), plus `NF-1` from the template; each Source value once (`Requested`, `Agreed`, `Proposed`, `Assumed`); an open question `Q2`, an answered `Q1` whose decision starts `Assumed:`, and a discarded `PL-4`.
- **Plan:** decisions `D-1` and `D-2`; phases `P1` (`Done`), `P2` (`In progress`, depends on P1) and `P3` (`Planned`); coverage of every requirement, with a range; wiring `W-1` (`Done (P2)`) and `W-2` (`Open`); skill `SK-1`.
- **Phases:** folders for P1 and P2, each with SPEC.md (`Ready v0.2`, a decision `PN-D1`) and HANDOVER.md (a decision `PN-D2` marked `To review`, and its pending wiring).
- **CLAUDE.md:** from the template, with the gates `spec, plan, pr`.

`--list-assumed` lists four items: `PL-3`'s Source, `Q1`'s decision, and each phase's handover decision marked `To review`.

#### 4.3.2 Errors `check_docs.py` must find

Each test builds the sample project, makes one change, runs the checker, and expects its exit code and a line naming the problem:

| Change | Expected |
|---|---|
| A specification heading renamed (`## 4. Concepts` → `## 4. Ideas`) | Error, missing heading |
| A requirement ID repeated | Error, used twice |
| A Source that isn't one of the four | Error |
| A discarded ID still listed as a requirement | Error |
| A requirement added that no phase covers | Warning, not covered |
| A phase `In progress` without its folder | Error, folder doesn't exist |
| A dependency on a phase that isn't in §5.1 | Error |
| A wiring item for a phase that isn't in §5.1 | Error |
| A wiring status that isn't `Open`, `Done (PN)` or `Dropped` | Error |
| The plan's Kit row on another contract version | Error, contract version |
| A handover's wiring ID that isn't in plan §5.4 | Error |
| A handover's Review value that isn't valid | Error |
| A task ID repeated in a SPEC | Error |
| A SPEC table's columns swapped | Error, columns |
| A review gate that doesn't exist | Error, unknown gate |
| CLAUDE.md over its budget | Warning, budget |
| A phase folder that §5.1 doesn't list | Warning |

Plus: the templates pass `--templates`; the sample project passes, also with Windows line endings; `--list-assumed` lists the assumed items; an error gives exit code 1, and warnings alone give 0.

#### 4.3.3 What `deliberate_bugs.py` does today

A toy repository, made in a temporary folder by the test: `src/plants.py`, written with Windows line endings, and a stand-in test runner, `run_tests.py`, using only the standard library. The runner imports `plants`, runs a few named checks, writes a JUnit XML report to `reports/junit.xml` with a `<failure>` for each check that fails, and exits 1 if any did. The test command is `python -I -B run_tests.py`, with Python's path quoted, since `run` starts it with `bash -c`. `-B` keeps Python from writing bytecode: otherwise a bug that keeps the file's size could run stale code (`FB-25`, which P2 fixes as `TE-11`). The output folder given to `run` is outside the toy repository. The tests cover only behaviour that P2 keeps:

| Case | Expected line |
|---|---|
| A bug a check catches | `caught by <class> > <check>; restored` |
| A bug no check catches | `NOT CAUGHT; restored` |
| A bug whose old text isn't in the file exactly once | `not applied (…); restored` |
| A bug for a file that doesn't exist | `not applied (no file …); restored` |
| A file with Windows line endings | Bug applied, file restored byte for byte, still CRLF |
| `list` | one line per bug: its ID, a tab, its file |
| A bugs file with a repeated ID, or a `--- new` without its `--- old` | Refused, with a message |
| Any run | Every file in the toy repository byte for byte as before, apart from the stand-in runner's own report in `reports/`; no `.original` file left in the output folder |

#### 4.3.4 Line endings

`tests/test_line_endings.py` lists the files git tracks (`git ls-files`) and fails if any text file contains a carriage return. A file counts as text if it has no NUL byte. On Windows, this proves `NF-8` for the checkout CI made.

#### 4.3.5 `try-kit` (`SK-1`)

A project skill, `.claude/skills/try-kit/SKILL.md`, with the description: "Try the kit being built, from this checkout, on a scratch project: build the sample project in a temporary folder, then run a changed script on it, or follow a changed skill's steps there. Use when a phase changes a script or a skill, before its handover." Its steps:

1. Build the sample project outside the repository: `python3 -I tests/sample_project.py <scratch>/try-kit` (`python` on Windows).
2. **A changed script:** run it from this checkout on the scratch project, as a project would.
3. **A changed skill:** either start a session that loads the kit being built, in the scratch project, as T1 found for VS Code or with `claude --plugin-dir <checkout>/plugins/phase-kit` in the CLI; or, in the current session, follow the skill's SKILL.md from this checkout, reading `${CLAUDE_PLUGIN_ROOT}` as `<checkout>/plugins/phase-kit`.
4. Run `check_docs.py` from this checkout on the scratch project after each step that writes a document.
5. Say in the handover's session log what was tried, how, and what happened.

### 4.4 Dependencies

- Python's standard library only, in the tests too: `unittest`, `subprocess`, `tempfile`, `xml.etree.ElementTree`.
- CI: `actions/checkout@v7` and `actions/setup-python@v7`, GitHub's own actions, in their current major versions (Q3).
- git, on every runner, for `git init` and `git ls-files`.

### 4.5 Decisions made in this phase

| ID | Decision | Reason |
|---|---|---|
| P1-D1 | The tests run the scripts as users do, as subprocesses with `python -I`, and check their output and exit codes. | It tests what users see, on every shell CI uses, and the scripts keep no internal API that tests would pin down. |
| P1-D2 | One sample project, built by `tests/sample_project.py` from the kit's templates, serves both the tests and `try-kit`. | Tests and tries start from the same valid project, and it follows the templates as they change. |
| P1-D3 | CI's matrix: Ubuntu with Bash, and Windows with Git Bash and with PowerShell, each with Python 3.9 and the latest 3.x. | D-9, `NF-1`, and PQ-2's answer. |
| P1-D4 | A test reads every tracked text file and fails on a carriage return. | `NF-8` is about checkouts, and only a Windows checkout can show it. |

## 5. Security and privacy

- The sample project and the toy repository hold invented data only (`NF-5`).
- The workflow reads the repository and nothing else: `permissions: contents: read`, no secrets, only GitHub's own actions.
- The tests write only inside their temporary folders, and `try-kit` only in a scratch folder outside the repository.

## 6. Testing

### 6.1 Automated tests

| Test | Type | Covers |
|---|---|---|
| `test_check_docs.py`: templates and sample project pass, with LF and with CRLF | unit | `KD-1`, `CT-5`, `CT-6` |
| `test_check_docs.py`: each error and warning of §4.3.2 | unit | `CT-5` |
| `test_check_docs.py`: `--list-assumed` | unit | `CT-6`, `GT-4` |
| `test_deliberate_bugs.py`: each case of §4.3.3 | unit | `TE-1`, `TE-2` |
| `test_line_endings.py` | unit | `NF-8` |
| CI, all six jobs | CI | `NF-4`, `NF-1` |

### 6.2 Manual checks

- **(Claude, before the pull request)** Deliberate bugs on the new tests' targets, `check_docs.py` and `deliberate_bugs.py`, with the kit's own runner: each new test is shown able to fail (`TE-1`).
- **(Claude, before the pull request)** CI's six jobs pass on the pull request, and their logs show the Windows jobs ran in Git Bash and in PowerShell.
- **(User, before the pull request)** On Daniel's PC, in VS Code: the kit loads from this checkout as T1 found, and a new session lists its skills when `/phase-kit` is typed.

## 7. Tasks

In order. Each task takes one working session or less. T1 measures what the design relies on.

| ID | Task |
|---|---|
| T1 | Measure. (a) With a throwaway workflow on a probe branch, deleted afterwards: on `windows-latest`, which program a bare `bash` starts from Python, under Git Bash and under PowerShell; and whether `setup-python` installs 3.9 on both runners (Q1). (b) With Daniel, on his PC: how the VS Code extension loads a plugin from a local checkout, without clashing with the installed 0.1.0. Record both in the handover; settle Q1 and Q2, and whether `W-1`'s marks are needed. |
| T2 | `tests/support.py` and `tests/sample_project.py`, with the sample project passing `check_docs.py`. |
| T3 | `tests/test_check_docs.py`: §4.3.2. |
| T4 | `tests/test_deliberate_bugs.py`: §4.3.3, with `W-1`'s marks if T1 found them needed. |
| T5 | `.github/workflows/ci.yml`, and a draft pull request so it runs. The `pr` gate still applies: Daniel merges it once the phase is done. |
| T6 | `.gitattributes`, the renormalisation, and `tests/test_line_endings.py`. |
| T7 | `try-kit` (`SK-1`), and CLAUDE.md's Skills, Commands, Checks and Code structure. |
| T8 | Deliberate bugs on the new tests' targets (§6.2), recorded in the handover. |

## 8. Done criteria

The checks that must all pass before the phase is merged.

- [ ] All tasks done
- [ ] The checks in CLAUDE.md pass locally, and CI's six jobs pass on the pull request
- [ ] The manual checks of §6.2 pass, the user's one included
- [ ] Each new test is shown able to fail, and the handover lists the bugs and the tests that caught them
- [ ] CLAUDE.md is within its budget
- [ ] HANDOVER.md is up to date, with every decision and the pending wiring left for later

## 9. Open questions

| # | Question | Draft assumption |
|---|---|---|

### 9.1 Answered questions

| # | Question | Decision |
|---|---|---|
| Q1 | Do GitHub's runners still offer Python 3.9? | Not pre-installed: since 2026-01-12 the runner images have no Python 3.9, and 3.12 is Windows' default ([runner-images #13468](https://github.com/actions/runner-images/issues/13468)). CI keeps 3.9 and the latest 3.x, as PQ-2 decided: `setup-python` downloads 3.9, and T1 checks that it installs on both runners. If it doesn't, those jobs use the oldest Python offered, the handover says so, and PQ-2 is reopened in the plan. |
| Q2 | How does the VS Code extension load the kit from a checkout? | Measured with Daniel on 2026-12-10, extension 2.1.341. The extension has no setting for a folder's plugins, and its process wrapper setting is for the whole machine. What works: **once per PC,** a marketplace named `phase-kit-dev`, outside the repository (`F:\Development\phase-kit-dev`), whose `.claude-plugin/marketplace.json` lists `phase-kit` at `./plugins/phase-kit`, a junction to the checkout's `plugins/phase-kit`. It is added in `/plugins`, on the Marketplaces tab. **In each project that loads the kit being built,** from its folder: `claude plugin enable phase-kit@phase-kit-dev --scope local` (`install` the first time on a PC) and `claude plugin disable phase-kit@phase-kit --scope local`. They write the folder's gitignored `.claude/settings.local.json`, and every other project keeps the installed kit. The `/plugins` dialog can't make this per-project choice: it installs and disables for every project, without asking. Sessions in VS Code and in the terminal read the kit live through the junction, from a new session or after `/reload-plugins`; VS Code's suggestion menu can still show an older description. A session in another worktree loads the kit of the working copy the junction points to. The junction is deleted with `rmdir`, never recursively. |
| Q3 | T1's probe (2026-12-10): `setup-python` installs 3.9.13 on `windows-latest`, but not on `ubuntu-latest`, now Ubuntu 26.04, whose oldest Python is 3.10. Ubuntu 24.04 still has 3.9.25. The probe's logs also warn that `checkout@v4` and `setup-python@v5` target the deprecated Node 20; the current releases are v7.0.1 and v7.1.0. | Agreed with Daniel, instead of Q1's fallback: the Linux 3.9 job runs on `ubuntu-24.04`, the latest-3.x job stays on `ubuntu-latest`, and PQ-2 needs no change; to revisit when GitHub retires that image. CI uses `actions/checkout@v7` and `actions/setup-python@v7`. |

## 10. Change log

| Version | Date | Changes |
|---|---|---|
| 0.4 | 2026-12-10 | Q2 answered by T1(b), with Daniel: a `phase-kit-dev` marketplace whose plugin is a junction to the checkout, enabled per project with the CLI's `--scope local`. No open question left. |
| 0.3 | 2026-12-10 | From T1's probe (Q3): the Linux 3.9 job runs on `ubuntu-24.04`, since Ubuntu 26.04 has no Python 3.9; CI uses `checkout@v7` and `setup-python@v7`. |
| 0.2 | 2026-12-10 | Review: agreed, Ready. Q1 answered: CI keeps Python 3.9, which `setup-python` downloads. Requirements quoted from specification v0.6. The toy repository's test command runs with `-B` (`FB-25`, found in this review), its report folder is left out of the byte-for-byte check, and the output folder is outside it. T5's pull request is a draft. Q2 stays open for T1. |
| 0.1 | 2026-12-10 | First draft |
