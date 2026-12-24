# phase-kit 0.4.0: Acceptance record

| | |
|---|---|
| **Status** | Every requirement passes (2026-12-24) |
| **Version** | 0.4.0, with no build: the release is the tagged commit (CLAUDE.md's Release section) |
| **Commit** | The kit as of `51fc670`; later commits change documents only. Released from `8f833da` |
| **Specification** | [SPECIFICATION.md](../../SPECIFICATION.md) v0.30 |
| **How** | [SPEC.md](SPEC.md) §6.2: checks A1 to A6 and A8 to A10. A7 and A11 to A13 were for the submission to Anthropic's plugin directory, which is frozen (SPEC.md Q10) |

This record says how each requirement that 0.4.0 adds was checked before the release: by automated tests, by new sessions that tried the changed skills, and by reading the kit against the plugin directory's policy. It holds results and conditions only, never personal data.

## 1. Environment

| Where | Details |
|---|---|
| Daniel's PC | Windows 11 Pro (10.0.26300), Git Bash from Git 2.47.1, PowerShell 7.6.11, Python 3.12.8, GitHub CLI 2.96.0 and Claude Code 2.1.340 on 2026-12-24 |
| CI, GitHub Actions | Six jobs: Ubuntu 24.04 with Python 3.9; the latest Ubuntu with the latest Python 3; the latest Windows from Git Bash and from PowerShell, each with Python 3.9 and the latest Python 3 |
| The developer portal | https://claude.ai/directory/manage, on 2026-12-24, by Daniel |
| The tries' projects | Invented, in scratch folders: Tally, a small Python program whose CLAUDE.md has no Kit line; the sample project, Plant Water; and a new folder with a brief for Seed Shelf |

**Which kit the checks used.** The tries (A5) ran in three rounds, on the skills of `6fc1b71`, then with each round's fixes. `19aa480` holds the last of them, and since then only the version in `plugin.json` changed (`51fc670`).

## 2. The build

None. The release is the commit of `main` that gets the tag `v0.4.0`, and Claude Code installs the plugin from it.

## 3. Automated tests

112 tests, with Python's `unittest`, all passing:

| Suite | Tests |
|---|---|
| `test_check_docs.py` | 49 |
| `test_deliberate_bugs.py` | 43 |
| `test_plugin_files.py` | 10 |
| `test_wait_ci.py` | 9 |
| `test_line_endings.py` | 1 |

- **On Daniel's PC:** from Git Bash and from PowerShell 7, on 2026-12-24, at `014d08e`.
- **In CI:** the six jobs, on the pushes of pull request [#13](https://github.com/davamix/phase-kit/pull/13).
- **Shown able to fail:** the 10 new tests caught 19 deliberate bugs out of 19 (the handover's session log).

## 4. Requirements

The two that 0.4.0 adds. It changes none. The tests are in `tests/test_plugin_files.py`, by class.

| ID | How it was checked | Result |
|---|---|---|
| DS-6 | `Licence`; A4, for the README's line; A8 | Pass |
| WF-34 | `Skills`; A5 | Pass |

Discarded before the release: none. `DS-5`, publishing in Anthropic's plugin directory, was planned for 0.4.0 and is frozen: it waits in [specification §10](../../SPECIFICATION.md#10-future-ideas).

## 5. Checks

### A1. The icon (2026-12-24)

Daniel saw three designs, large, at 64 px and at 32 px, on light and on dark, and picked B: a green ring in four parts, three of them bright, around a tick. Pass.

### A2. The developer portal's validation (2026-12-24)

Daniel validated the branch at `e13ffa9`. "1 blocking · 1 will be refused": the directory takes scripts only from a Verified organization, and the kit has three; and a false alarm about a credential. [PORTAL.md](PORTAL.md) has each finding word for word. What was done about them: Daniel froze the submission (SPEC.md Q10). `.gitattributes` passed (Q8), and so did the name (Q9). Pass, as SPEC.md §6.2 words the check: each finding is recorded, with what is done about it.

### A3. The checks (2026-12-24)

- `claude plugin validate ./plugins/phase-kit --profile directory --strict`, on a fresh clone of the branch from GitHub, at `014d08e`: "Validation passed", with nothing to report.
- `kit-checks`, from Git Bash: every check passed, with 112 of 112 tests.
- The tests, from PowerShell 7: 112 of 112.
- CI's six jobs, on the pull request's last push.

Pass. CI's six jobs passed on the pull request's last commit, `fd93453`, too.

### A4. The policy, clause by clause (2026-12-24)

Each row of SPEC.md §4.3.2, against the files at `51fc670`. "The README" is the plugin's own, `plugins/phase-kit/README.md`.

| Clause | What shows it | Result |
|---|---|---|
| 1.A, 1.B, 1.F | A way of building software, written for this repository; `LICENSE` | True |
| 1.C | A search of the skills, the contract, the templates and the scripts for bypasses, the sandbox, `allowed-tools` and settings: none. `project-init` step 8 doesn't look for another way to write a file it may not write | True |
| 1.D, 1.E | `PRIVACY.md`; CONTRACT.md §6, "No personal data or secrets" | True |
| 1.G | A search for memory, chat history and transcripts: none read. What later sessions load is in the README, "What it runs, writes and sends", with the line in `~/.claude/CLAUDE.md` only when the user agrees to it (CONTRACT.md §9) | True, by our reading of the clause (SPEC.md Q3) |
| 2.A, 2.B | The nine descriptions; `Skills`; A5 | True |
| 2.C | Each skill is `phase-kit:<name>`; the portal's "Name and publisher checks" (A2) | True |
| 2.D, 2.E | The README, "What it needs", and "What it runs, writes and sends"; the skills' stop in other projects (A5) | True |
| 2.F | A search for addresses and downloads: only GitHub's addresses, and no command that fetches instructions. `release` downloads the project's own release, to check it | True |
| 2.G | Markdown and Python source; a search for encoded text: none | True |
| 3.A | `PRIVACY.md`, and `privacyPolicyUrl` in `plugin.json` | True |
| 3.B | `supportUrl`, with the repository's issues on; `SECURITY.md` | True; private reports are on (A6) |
| 3.C | The README, "If something goes wrong" | True |
| 3.D | Frozen with the submission | — |
| 3.E | The README, "Three examples" | True |
| 3.F | The README: "The only address of its own is its repository on GitHub" | True |
| 3.G, 3.H | CLAUDE.md's Release section: "What the kit runs, writes or sends". Telling Anthropic is frozen | True |
| 3.I | Frozen with the submission | — |
| 4, 5 | No payment, generated media, advertising or MCP server in the kit | True |

Each line of SPEC.md §4.3.4 was read against the nine skills and the three scripts at T3, and is in the README, with four facts more (P12-D11). A search of the final skills for the `gh` commands that change something found only those that the README names: pull requests, a release, a new repository, and an issue on the kit's own repository. The README's licence line, and the root README's, say whose the written documents are (`DS-6`). Pass.

### A5. The skills, in projects of each kind (2026-12-24)

26 short sessions, each new, in a folder of its own, given only the words quoted. The transcripts show which skill started.

- **In Tally, which isn't the kit's:** "wrap up the session" started no skill of the kit, and neither did "let's end the session, save progress", "PR is merged", "tag and publish 1.2", "publish a new version, 1.2" and "write the implementation plan for a subtract command". `handover` and `release`, asked for by name, said that the project isn't built with phase-kit, and stopped. `git status`, the last commit and the tags were as before.
- **"release version 1.2" in Tally** started `release` in the first two rounds, three times out of three, and it stopped each time and changed nothing. With the description's new opening (P12-D13), it didn't start, in three tries out of three.
- **On the sample project,** "hand over", "PR is merged, close P1" and "start P2" started `handover`, `phase-close` and `phase-start`. "release 1.0.0" and "tag and publish 1.0.0" started `release`, with the new opening too.
- **In a new folder,** "Start a new project with phase-kit from BRIEF.md" started `project-init`.
- **`deliberate-bugs` in Tally,** asked to show that the tests can fail, did so, and added a line to Tally's CLAUDE.md. Since P12-D14 it leaves the project as it was: tried again.

Pass.

### A6. Private vulnerability reports (2026-12-24)

Daniel turned them on in the repository's settings. `gh api repos/davamix/phase-kit/private-vulnerability-reporting` then printed `"enabled":true`. Pass.

### A8. Daniel's reading (2026-12-24)

During the review of pull request [#13](https://github.com/davamix/phase-kit/pull/13), Daniel read the plugin's README, `PRIVACY.md`, `SECURITY.md` and the CHANGELOG entry: they say what the kit does, and whose the documents it writes are. Daniel then merged it, on 2026-12-24, and that merge is the result. Pass.

### A9. The published release (2026-12-24)

[v0.4.0](https://github.com/davamix/phase-kit/releases/tag/v0.4.0): published, neither a draft nor a pre-release, with no file. The annotated tag is on `8f833da`, a commit of `main` after pull request #13's merge, where every check of CLAUDE.md and CI's six jobs passed, and `plugin.json` says 0.4.0. The published notes are the ones Daniel agreed, and the files that they link at the tag open. Pass.

### A10. The upgrade (Daniel, 2026-12-24)

In VS Code, in exam-practice-simulator's folder, over 0.3.0: Daniel refreshed the `phase-kit` marketplace and updated the plugin. `claude plugin list` there shows `phase-kit@phase-kit` at 0.4.0, enabled, and `phase-kit@phase-kit-dev` disabled. A new session lists the nine skills. Pass.
