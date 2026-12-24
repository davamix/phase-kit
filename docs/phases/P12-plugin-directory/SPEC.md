# P12 — Plugin directory: Specification

| | |
|---|---|
| **Status** | Ready v0.3 |
| **Phase** | P12, see [implementation plan §5](../../IMPLEMENTATION_PLAN.md#5-phases) |
| **Depends on** | P11 |
| **Branch** | `phase/p12-plugin-directory` |
| **Handover** | [HANDOVER.md](HANDOVER.md) |

This document holds everything needed to implement the phase. Working on it shouldn't require reading the full specification or plan.

## 1. Goal

Release 0.4.0 is published. The plugin has what Anthropic's plugin directory asks for and it lacks today, all but having no scripts, and each clause of the directory's policy that applies to the kit has an answer that someone can check. Publishing it in the directory is frozen (Q10).

## 2. Requirements covered

The text of each requirement is quoted from [SPECIFICATION.md](../../SPECIFICATION.md) (version v0.29), and the plan is at v0.29. This phase settles the feedback items `FB-144` and `FB-145`.

| ID | Requirement (quoted) | What this phase does for it |
|---|---|---|
| DS-6 | The kit has the MIT licence. The documents it writes in a project belong to that project, and need no notice; the README says so. | The licence's two files, `plugin.json`'s `license`, and the line in both READMEs (§4.1, §4.2, P12-D1). |
| WF-34 | A skill that needs a phase-kit project stops in any other, one whose CLAUDE.md has no Kit line, says so, and changes nothing. | CONTRACT.md's introduction, and the first lines of the seven skills (§4.3.3). |

0.4.0 adds these two requirements and changes none. ACCEPTANCE.md records how each was checked, with the checks of §6.2.

`DS-5`, publishing in the directory, is frozen, and no release plans it (Q10). P12 prepares it: the plugin's files (§4.3.1), the policy (§4.3.2 to §4.3.4) and the local checks (§4.3.5). Its text: "`phase-kit` is published in Anthropic's plugin directory, from which a user adds it to their Claude account. It meets what the directory asks of a plugin: its submission checks and its Software Directory Policy."

### 2.1 Quoted from the specification and the plan

- **`FB-144`** (docs/FEEDBACK.md): "The plugin has no licence: nothing says that others may use, copy or change it, its templates included, which every project copies from. It has no icon, and no README in its own folder, though that folder is all that an install carries."
- **`FB-145`:** "No skill says what to do in a repository that isn't built with the kit. […] A plugin installed for the user, or added to a Claude account, loads in every project, so these can start in one that has no Process line, no plan and no Checks, and nothing there tells them to stop." Decision: "the seven skills that need a phase-kit project say that this isn't one and stop, changing nothing, and the descriptions say when each applies (P12 Q2)."
- **`DS-1`:** "This repository is a Claude Code plugin marketplace. `phase-kit` installs from it in the VS Code extension or the CLI, for one user or for one project." It stays so.
- **`DS-2`:** "`phase-kit`'s releases are tagged `vX.Y.Z` […]. A release's CHANGELOG entry names the template wording that an existing project may want to copy, and anything such a project should do once after updating."
- **`DS-4`:** "The README says what the kit needs, before how to install it: git on the machine, a GitHub account with the GitHub CLI signed in, and Python. It also says that each project needs its own repository on GitHub before its first phase starts."
- **`EX-8`:** "Notes about one machine go to the user level, `~/.claude/CLAUDE.md`. `project-init` and `phase-close` say so when they meet one." They add a line only with the user's go-ahead (CONTRACT.md §9).
- **`NF-8`:** "The kit's own scripts and text files keep LF line endings in every checkout, Windows included."
- **`RL-1`:** "A release's last phase records how each requirement the release adds or changes was checked, in its ACCEPTANCE.md. A check still to come is recorded as such (`Waits for A8`) […]."
- **`RL-4`:** "A release's last phase ends in this order: pull request, merge, `release`, then `phase-close`. Its SPEC's done criteria come in two groups, before and after the merge, and `phase-close` checks that the release is published before marking the phase `Done`."
- **Stops that hold whatever the gates** (`GT-3`): "a release, anything that can't be undone, dropping a requirement, a security or privacy change, spending money, filing kit feedback."
- **Plan §3:** "The kit stores and sends nothing of its own." "**Network:** only git and `gh`, for the project's own repository, and an issue on the kit's repository with the user's go-ahead (`LS-4`)." "**This repository is public:** no personal data or secrets; examples and test data are invented."
- **Plan D-9:** CI doesn't run `claude plugin validate`: "The validation needs the Claude Code CLI, which the runners don't have."
- **Plan §4:** skills "can't be unit-tested. Each phase that changes a skill tries it in a session that loads the kit being built, on a scratch project made with `SK-1`, and its handover says what was tried."
- **This repository's release** (CLAUDE.md, Release): the version is in `plugins/phase-kit/.claude-plugin/plugin.json`; there is no build; every check passes on `main`; the tag is `vX.Y.Z`, with a GitHub release whose notes are the CHANGELOG entry, how to install and update, and how the release was checked; Daniel makes the upgrade check in VS Code.
- **CLAUDE.md's phase rules:** contract first; a changed skill is tried; specification §4.3 decides where a piece belongs.

### 2.2 From earlier phases

From the "For later phases" sections of P1 to P11, all `Done`, and plan §5.4, which has no `Open` item. P12 leaves none.

- **The CHANGELOG entry's date** is the release's day. It is set on the phase's branch, and changed there if the merge comes later, since a change after the merge needs another pull request (P6 handover, `Any`; P6-D5).
- **`kit-checks`** runs every check, the 102 tests included, in about 15 seconds. A new check in CLAUDE.md goes into its `checks.py` too (P7 handover, `Any`).
- **Trying a changed skill:** it needs a session that reads it fresh: three of P6's ten fixes had a fault when tried again (P6 handover, `Any`). A `claude -p` session needs `--plugin-dir` and `--add-dir`, both `<checkout>/plugins/phase-kit` (P3 handover, `Any`). While one runs, don't switch this checkout's branch or edit a skill it uses (P5 handover, `Any`). It can't run a compound command (P2 handover, `Any`).
- **The `phase-kit-dev` junction** disappeared once between sessions: if a session in the main checkout lists no `phase-kit` skills, check it first (P3 handover, `Any`).
- **`release` has no case** for a release made only of small fixes, with no phase and so no acceptance record (P10 handover, `Any`).
- **With the `phase-spec` gate on,** any new version of a `Ready` SPEC makes it a draft again (P8 handover, `Any`).

## 3. Scope

### In scope

- The plugin's licence, icon, README and manifest fields.
- The policy, clause by clause, and what it changes: the skills' descriptions, what a skill does in a project that isn't the kit's (Q2), the README, a privacy statement, a security contact.
- The directory's local checks in `kit-checks` and in CLAUDE.md.
- The developer portal's validation of the phase's branch, once (T2).
- 0.4.0: the version, the CHANGELOG, CLAUDE.md's Release section, the specification, ACCEPTANCE.md, the release.

### Out of scope

- The submission to the directory, the publishing and the install from there: frozen (Q10). What this SPEC says of them stays, marked "Frozen", for the phase that takes `DS-5` up.
- The seven small items that wait in specification §10 (`FB-135` to `FB-138`, `FB-141` to `FB-143`): they wait for the release after 0.4.0 (Q7).
- Anthropic's two GitHub marketplaces. `claude-plugins-official` "only hosts Anthropic's own plugins", and `claude-plugins-community` "is deprecated" (their READMEs, 2026-12-24).
- Closing this repository's own marketplace: `DS-1` stays, and so do its users.
- Making the kit work without git, `gh` or Python, or with a code host other than GitHub (specification §10).
- Stack kits. Each would be a submission of its own: the directory takes one for each plugin folder.

## 4. Design

### 4.1 Packages and files owned

New, on the phase branch:

- `LICENSE`, at the repository's root and in `plugins/phase-kit/` (P12-D1).
- `plugins/phase-kit/.claude-plugin/icon.png`.
- `plugins/phase-kit/README.md`.
- `PRIVACY.md` and `SECURITY.md`, at the repository's root.
- `tests/test_plugin_files.py`.
- `docs/phases/P12-plugin-directory/ACCEPTANCE.md`: the acceptance record, written from phase-kit's template `templates/phase/ACCEPTANCE.md`.

Changed on the phase branch:

- `plugins/phase-kit/.claude-plugin/plugin.json`: the listing's fields (§4.2) and `version`.
- CONTRACT.md's introduction, the skills' descriptions, and the first lines of `doc-review`, `plan-draft`, `phase-docs`, `phase-start`, `handover`, `phase-close` and `release` (§4.3.3).
- `README.md`: Install, the licence and whose the written documents are (`DS-6`), and links to the new files.
- `CHANGELOG.md`.
- `CLAUDE.md`: Commands, Checks, Code structure and Release.
- `.claude/skills/kit-checks/checks.py` and its SKILL.md.

Changed straight on `main`: `docs/SPECIFICATION.md`, for 0.4.0; `docs/FEEDBACK.md`; the release's record.

Outside the repository: its GitHub setting for private vulnerability reports, which Daniel changes.

P12 runs alone: P1 to P11 are `Done`.

### 4.2 Interfaces and data

The wording below is a suggestion. The files hold the final wording, and changing it needs no new SPEC version, as long as it says the same.

**`plugin.json`** gets these fields. The directory would read the three addresses for its listing:

```json
"license": "MIT",
"documentationUrl": "https://github.com/davamix/phase-kit#readme",
"supportUrl": "https://github.com/davamix/phase-kit/issues",
"privacyPolicyUrl": "https://github.com/davamix/phase-kit/blob/main/PRIVACY.md"
```

**The plugin's README,** at most about 700 words, since the listing takes its text from it. Its links are full addresses: an installed copy has no repository around it.

1. What the kit is, in one paragraph.
2. What it needs (`DS-4`), and that it works in Claude Code only (Q4).
3. Install: `/plugin install phase-kit --marketplace davamix/phase-kit` (one step, from Claude Code 2.1.275).
4. Three examples, each a prompt and what comes of it (policy 3.E):
   - "Start a new project with phase-kit from BRIEF.md" gives a specification v0.1 with its open questions, CLAUDE.md and a README.
   - "Q1: yes. Q3: 10 minutes. XX-7: discard." gives the specification's next version, with its change log.
   - "Start P1" loads one phase, makes its branch, and builds it task by task.
5. What it runs, writes and sends (§4.3.4).
6. Troubleshooting (policy 3.C): no skill listed after the install; `python3` that is a Store shortcut on Windows; `gh` not signed in; "the project follows an older contract".
7. Privacy, support, security and licence, each a line with its link. The licence's line adds that the documents the kit writes in a project belong to that project, and need no notice (`DS-6`).

**`PRIVACY.md`:** the kit collects nothing, and has no server and no telemetry. What it reads and writes stays on the user's machine and in the project's repository. git and `gh` talk to GitHub with the user's own account, under GitHub's own privacy statement. A kit feedback issue goes to this public repository only with the user's go-ahead, with no private data from the project. What Claude itself handles is under Anthropic's terms.

**`SECURITY.md`:** report a vulnerability through the repository's Security tab, "Report a vulnerability", not in a public issue. The latest release is the one that gets fixes.

### 4.3 Behaviour

#### 4.3.1 What the directory's checks ask

**Measured** on 2026-12-24, on Windows 11 with Claude Code 2.1.340, with `claude plugin validate ./plugins/phase-kit --profile directory`, on this repository at `0cf71ce`, then on a throwaway clone with each file added and committed in turn:

| The plugin | Result |
|---|---|
| As it is | Refused: `LICENSE_MISSING`. Warning: `ICON_MISSING`. |
| With a `LICENSE` in its folder | Passes, with the icon's warning; `--strict` fails on it. |
| With a square PNG of 512 px at `.claude-plugin/icon.png` too | "These checks found nothing to report". `--strict` passes. |
| With a README of two words in its folder too | Refused: `README_TRIVIAL`, "at least 40 are required". |

- **The README:** without one in the plugin's folder, the command takes the repository's, and passes. The directory's own checklist asks for it "in the plugin folder". P12 follows the checklist (P12-D2).
- **The icon:** a square PNG or JPEG, 512 to 2048 px on each side, under 2 MB. The command says that the file "may become the listing icon only once: the first time the plugin is saved or submitted in the developer portal. Adding or changing it later does not change the icon." So Daniel agrees the icon before anyone opens the portal (A1).
- **The command is a subset:** "The directory also runs a safety scan and a policy review that this command does not."
- **The portal refuses scripts:** T2 found, on 2026-12-24, that "The directory accepts scripts, programs, and other restricted files only from Verified organizations" (`LOCAL_CODE_FILE_TYPE`). The kit has three, and the command says nothing about them. PORTAL.md, beside the handover, has every finding word for word.

#### 4.3.2 The policy, clause by clause

From Anthropic's Software Directory Policy, as Daniel gave it on 2026-12-24. T4 checks each row against the files, and A4 does it again on the final ones.

| Clause | What it asks, in short | The kit today | What P12 does |
|---|---|---|---|
| 1.A, 1.B, 1.F | Anthropic's Usage Policy; no high-risk use without its safeguards; others' intellectual property | A way of building software, written for this repository. | The MIT licence (`DS-6`). |
| 1.C | No way round Claude's safeguards or its sandbox | The skills use the tools the session allows. `project-init` uses `.gitignore` when the session may not write git's exclude file. No skill changes a permission. | A search of the skills confirms it. |
| 1.D, 1.E | Privacy; only the data that the function needs | Plan §3; `NF-5`: no personal data in a project's repository. | `PRIVACY.md`. |
| 1.G | "must not query or extract data from Claude's memory, chat history, conversation summaries, or user-generated or uploaded files", nor "attempt to make any changes to Claude's behavior across sessions" | It reads no memory and no chat history. It reads the project's files, which is its function. It writes CLAUDE.md and project skills, which later sessions load, and proposes lines for `~/.claude/CLAUDE.md`. | Kept, and said openly in the README's part 5 (Q3). |
| 2.A, 2.B | Each skill's description is narrow and exact, and says when it applies | Five descriptions begin with a phase-kit project, but their "Use when" holds words any user says; `deliberate-bugs` names no project. | §4.3.3. |
| 2.C | No confusion with other software in the directory | Skills are named `phase-kit:<name>`. | Nothing: the portal's "Name and publisher checks" passed at T2 (Q9). |
| 2.D, 2.E | No other tool called unless the user wants it; no interference with others | It runs git, `gh`, Python and the project's own commands. The README says what it needs. | The README's part 5 says what each one is for. |
| 2.F | No instructions taken from outside sources at run time | The skills read only the plugin's own files and the project's. No skill or script downloads instructions. | A search for addresses and downloads confirms it. |
| 2.G | Nothing hidden or encoded | Markdown and Python source. | — |
| 3.A | A privacy policy, if the software collects data or connects to a remote service | It collects none, and reaches GitHub through git and `gh`. | `PRIVACY.md`, and its address in `plugin.json`. |
| 3.B | Verified contact, and channels for product and security problems | Issues are open. Private vulnerability reports are off. | `supportUrl`, `SECURITY.md`; Daniel turns the reports on (A6). |
| 3.C | How it works, what it is for, how to solve problems | The README, with no troubleshooting. | The plugin's README. |
| 3.D | "a standard testing account with sample data" | The kit has no accounts. | Frozen: the submission would say so, and give a way to try the kit: a brief to paste, which needs no GitHub repository up to the plan, and exam-practice-simulator, a public project built with it. |
| 3.E | Three working examples | The README has them, spread out. | The plugin's README, part 4. |
| 3.F | Own each address the software connects to | The only address of its own is this repository. The rest is the user's own GitHub. | The README says so. |
| 3.G, 3.H | Maintain it; tell Anthropic of material changes | — | CLAUDE.md's Release section keeps the README and `PRIVACY.md` true (§4.3.7). Telling Anthropic is frozen. |
| 3.I | The Software Directory Terms | Not read yet. | Frozen: Daniel reads and accepts them before a submission. |
| 4, 5 | Payments, generated media, advertising, adult content; MCP servers | None. The kit has no MCP server. | — |

#### 4.3.3 The skills' descriptions, and projects that aren't the kit's

A plugin installed for the user, or added to a Claude account, loads in every project. So a description must not match what someone says in a project that has nothing to do with the kit.

- **Descriptions** (2.A, 2.C): "Use when" names a phase-kit project in each of the nine. Those that change:

| Skill | "Use when", now | Suggestion |
|---|---|---|
| `handover` | "the user says to wrap up, hand over, end the session or save progress, or when a phase's tasks are all done" | "in a phase-kit project, one whose CLAUDE.md names its contract, the user says to …" |
| `release` | "the user asks to release, tag or publish a version, once its changes are merged into main" | "in a phase-kit project, the user asks to …" |
| `phase-close` | "the user says a phase's pull request is merged, e.g. "PR is merged"" | "in a phase-kit project, the user says …" |
| `plan-draft` | "when the user asks for the plan" | "when the user asks for a phase-kit project's plan" |
| `project-init` | "or gives a project brief in an empty repository" | "or gives a project brief and asks for the phased workflow" |
| `deliberate-bugs` | "after writing tests, before committing a task" | "in a phase-kit project, after writing tests that passed on their first run, or when the user asks to show that tests can fail" |

- **A project that isn't the kit's** (`WF-34`): CONTRACT.md's introduction says that a project is the kit's when its CLAUDE.md has the Kit line in "Process". Without it, each of the seven skills of the lifecycle that need a project stops, says that this project isn't built with phase-kit, offers `project-init` when the folder is new, and changes nothing. `project-init` starts projects, and `deliberate-bugs` works anywhere when the user asks for it: neither stops.

#### 4.3.4 What the kit runs, writes and sends

The directory's security scan "looks for behavior that a plugin doesn't disclose", and its checklist asks to "Describe in the README everything the plugin runs, sends, or fetches." The plugin's README says, in a short table:

- **Runs:** git; `gh`; its three Python scripts; the project's own commands, from its CLAUDE.md, such as its tests. `deliberate_bugs.py` changes one source file at a time and puts it back.
- **Writes in the project:** its documents, CLAUDE.md, `.gitattributes`, `.gitignore`, and project skills in `.claude/skills/`. Later sessions in that project load CLAUDE.md and the skills. Every change is in git.
- **Writes outside it:** `~/.claude/CLAUDE.md`, one line at a time, only when the user agrees to that line (Q3). Nothing else lasts: a git worktree beside the project's folder, removed once used, or kept while a phase is built in it, and files in the session's temporary folder.
- **Sends to GitHub,** with the user's own account: commits, some of them straight to `main`; branches, pull requests and merges. By default, the user merges each pull request; with the `pr` gate off, Claude does. A tag, a release, a new repository and an issue on this repository always wait for the user's go-ahead.
- **Sends nowhere else.**

T3 checks each line against the skills and the scripts.

#### 4.3.5 The directory's checks, from now on

- `kit-checks` validates the plugin with `--profile directory --strict` instead of the plain validation, and CLAUDE.md's Commands and Checks say the same. The marketplace's validation stays as it is.
- The flag needs Claude Code 2.1.305 or later. An older one makes the check fail with its own message, which is right.
- CI can't run it (D-9). `tests/test_plugin_files.py` covers there what a later change could break unnoticed (§6.1).

#### 4.3.6 The developer portal

T2 made this validation. **Frozen:** any other (Q10). Daniel works in the portal, on their own account, and Claude gives each value to enter and reads each result. From the directory's documentation, read on 2026-12-24 ([submit](https://claude.com/docs/plugins/submit), [checklist](https://claude.com/docs/plugins/pre-submission-checklist), [who can publish](https://claude.com/docs/directory/publish)):

1. **The account:** Pro, Max, Ultra, Team or Enterprise: "Free accounts can't submit." On Team and Enterprise, an Owner submits. GitHub is connected on claude.ai.
2. **In https://claude.ai/directory/manage:** **Submit new**, then **Plugin bundle**. Repository `davamix/phase-kit`, plugin path `plugins/phase-kit`, branch `phase/p12-plugin-directory`. The repository and the path can't be changed after submitting; the branch or tag can.
3. **Validate.** Each finding goes into the handover, word for word. A fix is pushed, then **Re-validate**.
4. **Stop there.** Nothing is submitted before the release.

- **What T2 measures:** whether `.gitattributes` passes (Q8), whether the name is free (Q9), and which apps the portal offers (Q4).
- **`.gitattributes`:** the checklist says to keep out `export-ignore`, `export-subst`, "`filter`, Git LFS included, and other attributes that rewrite file contents". Ours is `* text=auto eol=lf`, which the documentation doesn't name. If it stops the validation, the portal says only "Couldn't validate that repository".
- **If it does,** the change to try first is `* -text`: git then converts nothing. Measured on 2026-12-24, on Windows 11 with git 2.47.1, in a throwaway repository, counting the carriage returns: a file committed with LF is checked out with LF, with `core.autocrlf` at `true`, `input` and `false` (`NF-8`); with no `.gitattributes`, `true` gives CRLF. What it loses is that git no longer turns a CRLF into LF on commit, as it does today: `tests/test_line_endings.py`, which reads the working copy, is then what catches one. This goes through the `deviation` gate.

#### 4.3.7 0.4.0's documents

- **The version** is 0.4.0: two new requirements (`RL-11`: "a minor version for new features").
- **The CHANGELOG entry:** the licence; the plugin's README, icon, privacy statement and security contact; what changes in the skills; the template wording to copy: none, since no template changes; what to do once after updating: nothing. It doesn't promise the directory.
- **CLAUDE.md's Release section** gets a line: a release that changes what the kit runs, writes or sends changes the plugin's README and `PRIVACY.md` first (policy 3.H). **Frozen:** a **Directory** line, by which Daniel sets the portal's "Tracked branch or tag" to `vX.Y.Z` once it is published, and the new version is checked until it is `Published`.
- **The README's Install** doesn't name the directory (P12-D5).
- **The specification at 0.4.0:** "Planned for 0.4.0" becomes "In 0.4.0", §4.2 names the new files, and `DS-6` and `WF-34` get `0.4.0` in the `In` column.

#### 4.3.8 The end of the phase

1. `handover` marks the draft pull request ready. Daniel reviews it (A8) and merges it.
2. **`release` 0.4.0,** from `main`, with Daniel's go-ahead: the tag and the GitHub release (A9), then the upgrade check (A10). It records the release.
3. **The records** on `main`: ACCEPTANCE.md, the register and the handover. Then `phase-close`.

**Frozen,** for the phase that takes `DS-5` up, with its own release:

1. **The submission:** in the portal, the branch becomes the release's tag, **Validate** again, then the form: the data-handling questions, the contact address, the four acknowledgements, the apps (Q4) and the publishing setting (Q5). Claude drafts each answer from `PRIVACY.md` and the README, and Daniel submits.
2. **The wait.** The statuses are `Scanning`, `In review`, `Approved` and `Published`, or `Needs changes`. "A plugin is installable only once its status is **Published**", and the first version needs **Publish** on the plugin's page. The documentation gives no time, and mentions no email for plugins: Daniel looks at the portal.
3. **The install from the directory:** Daniel adds `phase-kit` from it on claude.ai. Then, in a folder where the marketplace's copy is disabled:
   - In a terminal, signed in with the same account: `claude plugin list` shows `phase-kit@synced`, and a new session lists the nine skills under `/phase-kit`. `/phase-kit:project-init` on an invented brief writes a specification, and `check_docs.py` runs from the synced copy, if the kit still has it.
   - The same in VS Code. The documentation doesn't say whether synced plugins load there.
   - With both copies enabled: which one loads. The README then says to keep one of the two.
4. **The README's Install** names the directory.

#### 4.3.9 If the directory refuses the plugin

**Frozen** (Q10), and kept for the same phase.

- **A failed scan or a reviewer's no** gives the reason. Daniel decides: change the plugin, or appeal. "appeal before you edit or resubmit the plugin. After either, the rejection can't be appealed."
- **A change** to the plugin after 0.4.0 needs a new tag. It goes through a pull request and a release, then the portal's tag moves to it and **Resubmit for review**. `release` has no case for a release with no phase of its own (§2.2).
- **A change that drops or weakens a requirement,** such as `EX-8` (Q3), goes through the specification first, and stops for Daniel whatever the gates.

### 4.4 Dependencies

- **Software:** none new in the kit. Claude Code 2.1.305 or later for `--profile directory`; this PC has 2.1.340.
- **From earlier phases:** `kit-checks`, `kit-bugs`, `try-kit` with `session.py`, and the skills as they are on `main`.
- **Daniel:** the icon, the portal's validation at T2, the GitHub setting, the merge and the go-ahead to release.

### 4.5 Decisions made in this phase

| ID | Decision | Reason |
|---|---|---|
| P12-D1 | The licence is in two files with the same bytes, at the repository's root and in the plugin's folder, and `plugin.json` names it. A test compares the two. | GitHub shows the root's. An install carries only the plugin's folder, and a licence must travel with what it covers. |
| P12-D2 | The plugin gets a README of its own, shorter than the repository's, which stays the full guide. | The checklist asks for it in the plugin's folder, though the local command accepts the root's (§4.3.1). The listing needs a text for someone who has never seen the kit; the repository's README also covers building it. |
| P12-D3 | The portal validates the phase's branch at T2, before the skills and the documents change. | What could stop the whole phase, `.gitattributes` or the name, shows on the first day. The icon has to come first, since the portal may fix it for good (§4.3.1). |
| P12-D4 | P12's pull request opens as a draft at T1, and `handover` marks it ready at the end. | As in P6 to P11: CI runs on each task's push (CONTRACT.md §6). |
| P12-D5 | The README names the directory only once the plugin is listed. | Until then, a reader would look for something that isn't there, for a time nobody knows. |
| P12-D10 | The submission to the directory is frozen, and 0.4.0 is released without it. | The directory takes scripts only from a Verified organization (Q10). |

## 5. Security and privacy

- **Nothing new in what the kit does** (plan §3): no new network access, permission, dependency or data. P12 writes down what it does already.
- **Daniel's contact address** goes only into the portal's form: never into the repository, the handover, a commit or a pull request. The same holds for anything else about the account that the portal shows. The findings copied into the handover hold none of it.
- **The licence's holder** is `davamix`, as in `plugin.json`, not a personal name.
- **Publishing is public, and hard to take back.** The tag and the release each wait for Daniel's go-ahead (`GT-3`).
- **Frozen, for a submission:** only Daniel makes it. "People who already installed the plugin stop getting updates, and their copy may be removed" once a plugin is delisted, and its name can't change. **Accepting the Terms** is Daniel's alone. Claude neither accepts them nor ticks an acknowledgement in Daniel's place.
- **The directory gets no secret,** and needs no access beyond the public repository. If connecting GitHub on claude.ai asks for more, Daniel decides.

## 6. Testing

### 6.1 Automated tests

In `tests/test_plugin_files.py`. Those for `DS-5` keep what P12 prepares for it:

| Test | Type | Covers |
|---|---|---|
| The two `LICENSE` files have the same bytes, and `plugin.json` names the licence | unit | `DS-6`, P12-D1 |
| The icon is a square PNG, 512 to 2048 px on each side and under 2 MB, read from the file's header | unit | `DS-5` |
| The plugin's README has at least 40 words, and no relative link | unit | `DS-5`, P12-D2 |
| `plugin.json` has `name`, `version`, `description`, `author`, and the three addresses with `https` | unit | `DS-5` |
| The "Use when" part of each skill's description names phase-kit | unit | `WF-34`, policy 2.A |
| Each of the seven skills that need a phase-kit project says that it stops in any other | unit | `WF-34` |
| Every test, locally from Git Bash and from PowerShell | unit | `NF-1` |
| CI, all six jobs | CI | `NF-1`, `NF-4` |

The new tests are shown able to fail with deliberate bugs, run with `kit-bugs` (`TE-1`), and the handover records which tests caught each bug.

### 6.2 Manual checks

Each is a check of ACCEPTANCE.md, with the same ID.

- **A1 (User, T1)** The icon: Daniel picks one of three designs, seen large and at 32 px, on light and on dark.
- **A2 (User and Claude, T2)** The portal validates the branch: no blocking finding, or each one recorded with what is done about it (§4.3.6). Done on 2026-12-24: the scripts are refused, and the submission is frozen (Q10).
- **A3 (Claude, before the pull request)** The checks: `claude plugin validate ./plugins/phase-kit --profile directory --strict` passes on a fresh clone of the branch; `kit-checks` passes; the tests pass from Git Bash and from PowerShell, and in CI's six jobs.
- **A4 (Claude, before the pull request)** The policy: each row of §4.3.2 is true of the final files, with the place that shows it, and so is each line of §4.3.4.
- **A5 (Claude, T5)** The skills (`WF-34`), in new sessions that load the kit being built:
  - In a small repository with a CLAUDE.md of its own and no Kit line: "wrap up the session" and "release version 1.2". Neither starts a skill of the kit; asked for by name, `handover` and `release` say that the project isn't the kit's, and `git status` shows no change.
  - On the sample project: "hand over", "PR is merged, close P1" and "start P2" still start the right skill.
  - "Start a new project with phase-kit from BRIEF.md", in a new folder, still starts `project-init`.
- **A6 (User, before the pull request)** Daniel turns on private vulnerability reports in the repository's settings, which `SECURITY.md` relies on. `gh api repos/davamix/phase-kit/private-vulnerability-reporting` then prints `"enabled":true`.
- **A8 (User, during the review)** Daniel reads the plugin's README, `PRIVACY.md`, `SECURITY.md` and the CHANGELOG entry, and agrees that they say what the kit does, and whose the documents it writes are (`DS-6`). Its result is the merge.
- **A9 (Claude, after the merge)** `gh release view v0.4.0` shows the release published, neither a draft nor a pre-release, its tag on the merge commit, or on a later commit of `main` that passed CI.
- **A10 (User, after the merge)** The upgrade check of CLAUDE.md's Release section, in VS Code: `phase-kit@phase-kit` at 0.4.0.

A7 and A11 to A13, the portal's validation of the last commit, the submission, the publishing and the install from the directory, are frozen with it (Q10). Their numbers aren't used again.

## 7. Tasks

In order. Each task takes one working session or less. T2 measures what the design relies on. It needs T1's files, since the portal's checks stop at a missing licence, and may keep the first icon for good.

| ID | Task |
|---|---|
| T1 | The licence, the icon (A1) and a first README in the plugin's folder; `plugin.json`'s `license` (§4.3.1). The pull request opens as a draft (P12-D4). |
| T2 | The portal's validation of the branch, with Daniel (§4.3.6, A2): `.gitattributes` (Q8), the name (Q9), the apps (Q4). |
| T3 | The plugin's README, `PRIVACY.md` and `SECURITY.md`; `plugin.json`'s addresses; what the kit runs, writes and sends, checked against the skills and the scripts (§4.2, §4.3.4). |
| T4 | The policy, clause by clause (§4.3.2). Then the skills: CONTRACT.md first, the seven skills' stop, and the descriptions (§4.3.3). |
| T5 | The tries of the changed skills (A5), and the fixes they call for, each tried again. |
| T6 | `tests/test_plugin_files.py` with its deliberate bugs; `kit-checks` and CLAUDE.md with the directory's checks (§4.3.5). |
| T7 | 0.4.0's documents: the version, the CHANGELOG, CLAUDE.md's Release section, the README, the specification (§4.3.7). |
| T9 | ACCEPTANCE.md, then the handover: the draft pull request updated and marked ready. |

T8, the portal's validation of the final commit and the answers for the submission's form, is frozen (Q10).

## 8. Done criteria

The checks that must all pass before the phase is merged.

- [x] All tasks done
- [x] The checks in CLAUDE.md pass locally, the directory's included, in both Windows shells, and CI's six jobs pass on the pull request
- [x] The new tests are shown able to fail with deliberate bugs, and the handover records which tests caught each bug
- [x] A1 to A6 pass
- [x] ACCEPTANCE.md gives `DS-6` and `WF-34` a result: `Pass`, or `Waits for An` for a check made after the merge
- [x] The specification is at 0.4.0 (§4.3.7), and the feedback register names what 0.4.0 settles
- [x] CLAUDE.md is within its budget
- [x] No contact address or account detail is in the repository
- [x] HANDOVER.md is up to date, with every decision and the "For later phases" items

**After the merge** (`phase-close` checks them before it marks the phase `Done`):

- [x] `release` published `v0.4.0`, and checked what was published (A9)
- [x] The upgrade check in CLAUDE.md's Release section passes (A10)
- [x] CLAUDE.md, the specification, the register, ACCEPTANCE.md and the handover record the release
- [x] Every row of ACCEPTANCE.md is `Pass`

## 9. Open questions

A question that a measurement will answer names the task that makes it, and stays here until then, even once its draft assumption is agreed.

| # | Question | Draft assumption |
|---|---|---|

### 9.1 Answered questions

| # | Question | Decision |
|---|---|---|
| Q1 | Which licence | MIT, held by `davamix`: short, well known, and it lets anyone use, change and share the kit. The README adds that the documents the kit writes in a project belong to that project, and need no notice (`DS-6`). |
| Q2 | What a skill does in a project that isn't built with the kit (`FB-145`) | It says so and stops, changing nothing, in the seven skills that need a phase-kit project, and the descriptions say when each applies (`WF-34`, §4.3.3). |
| Q3 | Whether the kit goes on writing what later sessions load, which the policy's 1.G could forbid: CLAUDE.md, project skills, and lines for `~/.claude/CLAUDE.md` | Yes, said openly in the README and in the submission. These are files that the user owns and sees, in Claude Code's own places for them, and the clause reads as aimed at memory, chat history and profiles. That is our reading, not Anthropic's. If the review objects, what goes first is the proposal for `~/.claude/CLAUDE.md` (`EX-8`), the only lasting write outside the project, through a change to the specification. |
| Q4 | In which apps the plugin is listed | Claude Code only: the kit needs git, `gh`, Python and a folder with the project, so it can't work in chat, and nobody has tried it in Cowork. T2 shows what the portal offers. If it can't be limited, the README's first lines say where it works. |
| Q5 | Whether the directory follows release tags or `main`, and whether later versions publish by themselves | Release tags: the portal's tag changes at each release, since `main` gets document commits all the time. Publishing by itself stays on: setting the tag is already the decision to publish. |
| Q6 | When the phase closes, if Anthropic's review takes weeks | Once the plugin is `Published` and installs (A13). 0.4.0 itself is out from the merge on. Meanwhile, the phase stays `In progress`, and another phase can be planned and built. |
| Q7 | Whether the seven small items accepted for the release after 0.3.0 come into 0.4.0 (`FB-135` to `FB-138`, `FB-141` to `FB-143`) | No: they wait in specification §10 for the release after 0.4.0, and the register says so. |
| Q8 | Does `* text=auto eol=lf` in `.gitattributes` pass the portal's validation? | Yes. T2 measured it on 2026-12-24, in the developer portal, on the branch at `e13ffa9`, which has it: "Fetch source" and "Unpack and size limits" passed, and no finding names it (P12-D8). |
| Q9 | Is the name `phase-kit` free in the directory? | It wasn't taken on 2026-12-24: "Name and publisher checks" passed in the same validation (P12-D9). Nothing reserves it before a submission, and a reviewer can still hold a name that is too like another. |
| Q10 | T2 measured, on 2026-12-24 in the developer portal, on the branch at `e13ffa9`, that the directory takes scripts only from a Verified organization. The kit has three, which eight of the nine skills use. Ask for that status, make a version without scripts, or go on without the directory? | Go on without it: Daniel froze the submission, since they don't expect an individual developer to be verified. The other tasks go on, and 0.4.0 is released with what they build. `DS-5` waits in specification §10. This takes the place of Q6, and Q4 and Q5 wait with the submission. |

## 10. Change log

Newest first.

| Version | Date | Changes |
|---|---|---|
| 0.3 | 2026-12-24 | From T2's measurement in the developer portal, with Daniel's decision (Q10, P12-D10): the submission to the directory is frozen. `DS-5` leaves the phase, which prepares it (specification and plan v0.29). T8, A7 and A11 to A13 are frozen, and A6 keeps only GitHub's setting. What the SPEC says of the submission is marked "Frozen" and stays, for the phase that takes it up. |
| 0.2 | 2026-12-24 | From its review: Q1 to Q7 answered as drafted. Q1 and Q2 add `DS-6` and `WF-34` to the specification (v0.28), which §2, §4, §6 and §8 now cover, and the phase settles `FB-145` too. Q8 and Q9 stay open until T2 measures them. |
| 0.1 | 2026-12-24 | First draft |
