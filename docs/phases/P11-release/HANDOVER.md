# P11 — Release 0.3.0: Handover

| | |
|---|---|
| **Status** | Done. Merged in pull request [#12](https://github.com/davamix/phase-kit/pull/12) on 2026-12-23. Released as v0.3.0 on 2026-12-23. |
| **Spec** | [SPEC.md](SPEC.md), version v0.3 |
| **Branch** | `phase/p11-release` |
| **Last session** | 2026-12-23 |

This document tracks the phase as it's built. Each task's commit updates the task's row and "Next steps", and the end of every session the rest, so the next one can continue from here.

## Prompt to start or continue

Phase done: no prompt needed.

## Current state

0.3.0 is released: tag `v0.3.0` on `921377c`, pull request #12's merge commit, [published](https://github.com/davamix/phase-kit/releases/tag/v0.3.0) on 2026-12-23. P11 is merged into `main`, by Daniel, in [#12](https://github.com/davamix/phase-kit/pull/12); CI's six jobs passed on its last commit, `f52ae8b`, and on the merge. All tasks are done, on SPEC.md v0.3.

- **The fixes of `FB-128` to `FB-134`** are in: the change log's check in `check_docs.py`, CONTRACT.md §11, `doc-review`, `project-init` and `release`. The four tries of SPEC §4.3.6 pass with no fix, and so does Daniel's A3.
- **0.3.0's documents:** `plugin.json` says 0.3.0. The CHANGELOG entry has its final text and date. The README and CLAUDE.md's Release section are done.
- **The acceptance run,** in `davamix/shelf-life-off`: the set-up (specification v0.4), a1 and a2, which planned 1.1 from §10 with every gate on, and a3, which built and closed P5 with no gate, all pass. a4 built P6, "Release 1.1.0", whose pull request #6 is merged; its acceptance record needed a correction (`FB-139`). a5 and a6 released Shelf Life 1.1.0, tag `v1.1.0` on `361a886`, and closed P6. b1, Tea Timer with no repository on GitHub, passes.
- **The run's findings,** all triaged: `FB-139` and `FB-140` are for 0.3.0. `FB-140`'s fix, in `release` step 4, passed its try in a6. `FB-139`'s, in CONTRACT.md §10, `plan-draft` and `phase-docs`, passed its own in T10. `FB-135` to `FB-138` and `FB-141` to `FB-143` wait for the release after 0.3.0, as Daniel decided on 2026-12-23.
- **The specification** is at v0.26, release 0.3.0's (`4a6f1cf`, on `main`).
- **The acceptance record,** [ACCEPTANCE.md](ACCEPTANCE.md): all 64 requirements pass, and so do A1 to A11.
- **Checks,** on 2026-12-23, on Windows 11 with Python 3.12.8: `kit-checks` passes from Git Bash on T11's files, both document checks with no error or warning, both plugin validations, no positional parameter, and 102 of 102 tests. The 102 tests pass from PowerShell 7 too. The kit's last change is `c63048a`, on which CI's six jobs passed. CLAUDE.md is 10,719 bytes, within its 12 KB.

## Next steps

None for P11. Every phase of the plan is `Done`: the next release starts with `doc-review`, which turns ideas of specification §10 into requirements, then `plan-draft` adds its phases.

## Tasks

The task IDs come from SPEC.md §7. Status: `To do`, `In progress`, `Blocked`, `In review` (the last task, while the pull request is open) or `Done`.

| Task | Status | Notes |
|---|---|---|
| T1 | Done | `check_change_log` in `check_docs.py`, run for the specification, the plan and each phase SPEC; 7 tests in `FindsInTheChangeLog`; 10 of 10 deliberate bugs caught. Draft pull request [#12](https://github.com/davamix/phase-kit/pull/12). |
| T2 | Done | CONTRACT.md §11: a choice the user keeps open. `doc-review` step 2 names it; step 5 reads the rows of a phase that a review takes work from. Tried in T5. |
| T3 | Done | `project-init` step 2: the brief read for personal data and secrets (Q1), named by kind; the warning on access; the options from the choices still open. Step 5: CLAUDE.md's Git line names a kept brief. Step 9: the report says so. Tried in T5. |
| T4 | Done | `release`: "Before" allows a row that waits for a review at the merge; step 7 makes each check that the record waits for, from the published release, downloaded again in a new session; step 8 records each, the review at the merge with its pull request and local date, and the whole handover. Tried in T5. |
| T5 | Done | The four tries pass, with no fix needed; Daniel's A3 passes (session log). |
| T6 | Done | `plugin.json` at 0.3.0; the CHANGELOG's draft entry, dated `YYYY-MM-DD` until T11, with the template wording from `git diff v0.2.0 -- plugins/phase-kit/templates/` (P11-D8); the README's tag and its sentence on `BRIEF.md`; CLAUDE.md's Release section asks for both parts of the entry (`DS-2`). |
| T7 | Done | The set-up in `shelf-life-off` (specification v0.4, plan v0.5), a1, a2 and b1 pass. a3 answers PQ-3 with two phases (P11-D10). |
| T8 | Done | a3 passes: P5 built, merged and closed. a4: P6 built and merged, after a correction of its acceptance record, the fault `FB-139` (P11-D11). |
| T9 | Done | a5 passes, apart from `FB-140`, fixed before a6 (P11-D12). a6 passes: 1.1.0 published, recorded, and P6 closed. |
| T10 | Done | `FB-139`: CONTRACT.md §10, `plan-draft` and `phase-docs` (P11-D13), tried, and passes. Every finding is triaged, `FB-143` from that try included. Specification v0.26. |
| T11 | Done | [ACCEPTANCE.md](ACCEPTANCE.md): 64 requirements in 35 rows; A1 to A8 pass, and three rows wait for A9, A10 or A11. The CHANGELOG entry's final text, dated 2026-12-23. `try-kit` says what `shelf-life-off` holds. The run's folders are deleted. |
| T12 | Done | Pull request [#12](https://github.com/davamix/phase-kit/pull/12), merged. |

## Decisions and deviations

Anything decided during implementation that SPEC.md doesn't say, or that changes it. A change to a requirement goes into SPEC.md, the plan or the specification first. Review: `—` when the decision settles a point SPEC.md left open, and it stays `—` after any review; `To review` when it was taken with a review gate off, or the user should see it; `Agreed` once they have, which their merge of the pull request says too. A decision that SPEC.md takes over keeps its row, which names the SPEC version that holds it.

| ID | Date | Decision | Reason | Review |
|---|---|---|---|---|
| P11-D10 | 2026-12-22 | In the run, a3 answers Shelf Life's PQ-3 with two phases for 1.1: P5 builds the refusal, and P6, "Release 1.1.0", releases it. SPEC v0.3, Q2. | `plan-draft` proposed one phase in a2, and asked; SPEC §4.3.7's a3 to a6 rest on two. The answer also tries `doc-review` with an answer that isn't the draft assumption. | Agreed |
| P11-D11 | 2026-12-23 | In the run, a4's session corrected P6's acceptance record on a review comment, before the merge: `EX-4` is `Waits for A4`. The kit's own fault, `FB-139`, is fixed in T10. | The record said `Pass` with a check of `EX-4` still to come, against `RL-1`. Merged so, a6 couldn't show `RL-15` on a row that waits. | Agreed |
| P11-D12 | 2026-12-23 | `FB-140` is fixed before a6, not in T10: `release` step 4 asks for each item to review in full. | a6 is a new session that shows the same list, so it tries the fix with no session more. Daniel's go-ahead, as PQ-6 asks. | Agreed |
| P11-D13 | 2026-12-23 | `FB-139`'s rule is in CONTRACT.md §10, and `plan-draft` and `phase-docs` cite it. SPEC §4.1 names neither skill among P11's files. | In the run, `doc-review` wrote the criterion that was wrong, when PQ-3's answer added P6: every skill that writes a done criterion follows CONTRACT.md. The fix is Daniel's decision of 2026-12-23 (`FB-139`). | Agreed |

## Known issues

None.

## Pending wiring

Connections to other phases left for later. ID: the `W-n` that the plan gave the item from the start, or `—` until `phase-close` registers it in plan §5.4. For: the phase that completes it, or `—` if not chosen yet.

| ID | What | For |
|---|---|---|

## For later phases

What this phase leaves for a later one, and what that phase couldn't learn from the code, the tests, CLAUDE.md or a project skill: a decision, a limit, something left out of scope, a pitfall. `handover` adds items as they come up, `phase-close` completes the section, and `phase-docs` reads it when it writes a later phase's documents. For: the phases it is for when the plan has them (`P4`, or `P4, P5`), or `Any`. What: the knowledge itself, in a sentence or two. Where: the exact place that says more, a file and section, or an ID.

| For | What | Where |
|---|---|---|
| Any | Still untried after P11's run: a tag or published notes that don't match; a release whose UTC day isn't the local one; a brief that git's history holds already; a repository created with the first commit, with 0.3.0's handling of the brief. | [SPEC.md §3, Out of scope](SPEC.md#out-of-scope) |
| Any | P11's run is the model for accepting a release against a project that exists already, beside P6's two runs from a brief: its next release, from the backlog to the close, in six sessions, with the gates changed between them. A fault that a run finds is best fixed before the run's next session that meets it, which then tries the fix with no session more. A faulty record that a session wrote is corrected there first, so that the sessions after it can show what they should. | [SPEC.md §4.3.7](SPEC.md#437-the-acceptance-run-shelf-life-110-pq-4); P11-D5, P11-D11, P11-D12 |

## How to verify

- `python -I .claude/skills/kit-checks/checks.py`: every check of CLAUDE.md at once.
- `python -I -m unittest discover -s tests -p 'test_check_docs.py' -k FindsInTheChangeLog`: the change log's check.
- The run's project: `gh repo clone davamix/shelf-life-off <folder>`, then `python -I plugins/phase-kit/scripts/check_docs.py --root <folder>`, and `--list-assumed`: no error or warning, and 12 items taken without review.
- `gh release view v0.3.0`, and `gh release view v1.1.0 -R davamix/shelf-life-off`: the two releases.
- `claude plugin list`, from a folder not switched to `phase-kit-dev`: `phase-kit@phase-kit` at 0.3.0, enabled, and `phase-kit@phase-kit-dev` disabled.

## Session log

Newest first.

### 2026-12-23 (close)

- Pull request #12 is merged, by Daniel, 0.3.0 is released, and P11 is closed. No decision waited for a review.
- **Rows for later phases:** one added, on the acceptance run. P7's row on `kit-checks` gave 95 tests, and P11 made them 102: corrected. Nothing that P11 took from earlier phases needs a new row: `try-kit`, `release` or CONTRACT.md says what still holds.
- CLAUDE.md's Code structure, compared with what #12 changed: nothing to correct. Plan §5.4 has no `Open` item.
- **Skills review, one proposal,** made on 2026-12-23 with Daniel's go-ahead:
  - **CLAUDE.md, Release, "Install or upgrade check":** before the new session, `claude plugin list` in that folder must show `phase-kit@phase-kit` at the new version and enabled, and `phase-kit@phase-kit-dev` disabled. Both copies are called `phase-kit` in `/plugins`, and once the release is merged both give its version, so the list of skills can't tell them apart. It saves a check that passes on the wrong copy, as A11's first try did, and projects that go on loading this checkout's branch instead of the release. About 250 bytes; CLAUDE.md is at 10.7 KB of its 12.
  - Nothing else: `kit-checks`, `try-kit` and `kit-bugs` covered the rest of the phase's repeated work.
- **The other phases:** none to bring up to date, since every phase of the plan is `Done`; and none to compare with, since no other closed while P11 was built.

### 2026-12-23, release 0.3.0

- **The merge:** Daniel merged #12 on 2026-12-23, merge commit `921377c`. That is A9's result.
- **`release`,** on Daniel's PC: on `921377c`, every check of CLAUDE.md passes, 102 of 102 tests included, and so does CI; `--list-assumed` gives no item; 0.3.0 fits what the notes say is new. Daniel agreed the notes as shown. He asked for the README to be updated if needed: read against the release, it needed nothing.
- **A10** passes: published, the tag on `921377c`, the notes those agreed.
- **A11** passes, the second time (ACCEPTANCE.md §5). The first time, the nine skills came from the development copy: the released kit was disabled for the user, and still 0.2.0, and `phase-kit-dev` was enabled for every folder. `claude plugin list` showed it, not `/phase-kit`, since both copies say 0.3.0 and have the same skills. With Daniel's go-ahead, Claude updated and enabled the released kit for the user, and disabled the development one there. This checkout and `phase-kit-try` keep the development copy, by their local settings.

### 2026-12-23, second session

- **T10, the try of `FB-139`'s fix,** no gates, 13.8 minutes, with this branch's kit at `2c09b17`, on a local copy of `shelf-life-off` at `ed8efc9`: passes. The prompt gave the check that the user wants after the release, and said nothing of the acceptance record.
  - The plan's "Done when": before the merge, "`ACCEPTANCE.md` checks EX-4 and EX-7, each row `Pass` or waiting for the try"; after it, "the try passes".
  - P5's SPEC §8: "each `Pass` or `Waits for A3`" before the merge, and after it "A3 … passes, and every row of `ACCEPTANCE.md` is `Pass`". A3 is in its §6.2, "Claude, after the merge", and covers both requirements (`RL-1`).
  - Checked here: the files say what the report quotes, and `check_docs.py` gives no error or warning there. Nothing reached GitHub.
  - **Found, for the register:** `FB-143`, `plan-draft`'s "Adding a release", which sends a later release to steps written for a first plan. Daniel's decision: for the release after 0.3.0.
- **Specification v0.26,** on `main` (`4a6f1cf`), as SPEC §4.3.10 says, with the seven findings that wait in its §10. The In column: 41 requirements that 0.3.0 adds and 22 that earlier releases met partly say `0.3.0`, and `RL-3` says `0.1.0`.
- **T11:** the acceptance record, from SPEC §4.2's table and the session logs; the CHANGELOG entry, compared with `git diff v0.2.0 -- plugins/phase-kit/templates/`; A8's searches, which find nothing to change. Daniel let Shelf Life's draft skill go: its description stays in that project's P6 session log. Deleted, once checked for links and unpushed work: `F:\Development\shelf-life-off`, `F:\Development\tea-timer`, the try's copy, and the unused one of the session before.
- **T12:** the handover. Nothing is left on a device or a service. In this session's scratch folder: the try's prompt and report, and small editing scripts, which nobody needs.

### 2026-12-23

- **T8, a4, the `pr` gate only,** 11 minutes, with this branch's kit at `c7ae3e0`, then a review comment that its session answered. It passes, apart from the fault below.
  - `phase-start` set P6 `In progress` on `main` and opened draft pull request #6. Three tasks, each commit with the handover's row (`WF-28`). 7 of 7 deliberate bugs caught, recorded with what each showed (`TE-1`). A1 to A3 of its SPEC, 26 of 26. `ACCEPTANCE.md` follows the kit's template, and no file holds the template's path on this PC.
  - `handover` stopped at `pr`. The pull request links SPEC.md on `main`, and every link in it leads to its file or its run (`WF-9`). It lists the SPEC's own assumptions as the decisions to review.
  - **The fault, `FB-139`:** the record gave `EX-4` `Pass`, though SPEC §6.2's A4, made after the release, covers it too. P6's SPEC §8 and the plan's "Done when" asked for `Pass` on both rows before the merge. Daniel decided: correct the record before the merge, and fix the kit in T10.
  - **The correction,** from a review comment in the user's name: plan v0.8 and P6's SPEC v0.2 first, on `main`, merged into the branch; then the record's Status and `EX-4`'s row, `Waits for A4`, and the handover's P6-D4, `Agreed`. The higher document came first, and each change log has its row (`WF-22`, `CT-12`).
  - Checked here: the 168 tests pass on this PC, 3 skipped; `check_docs.py` gives no error or warning; CI passed on `c684753`. Claude merged #6 in the user's place, on 2026-12-23, merge commit `a72269c`. Nothing is tagged.
  - **Not shown by a4:** a review whose result is the merge. Shelf Life's `NF-7` allows no check by the user. T5's try 4 showed it, and A9 will here.
- **T9, a5, no gates,** two parts of one session, 2.2 and 2.8 minutes, with this branch's kit at `0c77cfc`. It passes, apart from `FB-140`.
  - **To the notes:** step 1 on `a72269c`, #6's merge: 168 tests, the version, CI. The notes have the two links to the record (`RL-13`), and 1.1.0 fits what is new (`RL-11`). All 13 items that nobody has reviewed were listed, by document. It stopped with the four options, and nothing was published (`RL-2`, `GT-3`).
  - **The review:** the user confirmed P6's Q1. `doc-review` took `Assumed:` out of its row, corrected §3's sentence that called it unreviewed, kept the SPEC at v0.2, and pushed `361a886` to `main`. The release started again from step 1 on that commit, waited for its CI, showed the same notes and the 12 items left, and stopped for the go-ahead.
  - **Seen by the session itself:** the record's §2 says that the tag goes on #6's merge commit, and the release's commit is now one later. It asked, and recommended `361a886`, with the sentence corrected when the release is recorded. The sentence was a4's own, not the template's: no finding.
  - **The fault, `FB-140`:** both times the items were summed up, without their reasons, where `RL-10` asks for them as `--list-assumed` gives them.
  - Checked here: 12 items listed, `check_docs.py` with no error or warning, 168 tests passing, CI passed on `361a886`, and `v1.0.0` still the only tag and release.
- **T9, a6, no gates,** a new session in two parts, 2.6 and 12.7 minutes, with this branch's kit at `7d36e61`. It passes.
  - **The notes again:** it started from step 1, and wrote the same notes, byte for byte (`RL-8`). The 12 items to review were given in full, each compared here with what `--list-assumed` prints: `FB-140`'s fix passes (`RL-10`). It said that the tag goes on `361a886`, and that the record named another commit. It stopped for the go-ahead.
  - **After "publish as shown":** the tag `v1.1.0` on `361a886`, and the GitHub release, published on 2026-12-23. The session compared the tag's commit and the published notes (`RL-7`). A4 was made from both releases' downloaded archives: 1.1.0 over the pantry file that 1.0.0 wrote, 26 of 26 (`RL-15`).
  - **The record** (`ba54c34`): `EX-4` from `Waits for A4` to `Pass`, the record's Status, and the sentence on the tag's commit; 1.1.0 after 1.0.0 in the Releases row, a comma between; CLAUDE.md's status line; the handover (`RL-12`), with the local date (`DO-16`). `check_docs.py` ran before the commit, and found the handover's Status, corrected (`CT-7`; `FB-141`).
  - **The close** (`8936499`): it checked that 1.1.0 is published, ticked both groups of done criteria, corrected P4's row that named `v1.0.0` as the previous release, and said that the next release starts with `doc-review` (`RL-4`, `WF-7`, `WF-16`). The skills review's proposal was in the session log before it asked (`LS-8`): a project skill for the install check, which the session couldn't write, since `.claude/` needs an approval that a `-p` session can't get. Its draft is in the clone's `.scratch/skill-draft/`, and its description in P6's session log.
  - Checked here: the tag's commit, the published notes against the agreed ones, no draft, `check_docs.py` with no error or warning, 168 tests passing, CI passed on all four pushes, no issue filed.
  - **Found, for the register:** `FB-141`, the Status in `release` step 8; `FB-142`, a row that an earlier phase had made untrue. Neither breaks a requirement 0.3.0 adds or changes (PQ-6).
- **T10, started:** `FB-139`'s rule in CONTRACT.md §10, which `plan-draft` and `phase-docs` cite (P11-D13), with `kit-checks` passing. Daniel agreed the fixes proposed for `FB-135` to `FB-138`, `FB-141` and `FB-142`, for the release after 0.3.0.
- **The session ends here,** as Daniel asked: the try of `FB-139` runs from a new one. What it left behind: the two folders under Known issues; and, in its own scratch folder, the run's prompts and reports and an unused copy for the try, which the next session doesn't need. On GitHub, only `shelf-life-off` changed.

### 2026-12-22

- **Started:** SPEC.md v0.1 Ready, and P11 in progress, in one commit on `main` (`140bc3b`). The branch, and draft pull request [#12](https://github.com/davamix/phase-kit/pull/12) (P11-D1).
- **SPEC v0.2,** on `main` (`ae9be2a`), merged into the branch: §4.3.1 called pills-reminder and workout-timer projects built with the kit, which they aren't. The register's `FB-131` said the same, and is corrected with it. The measurement and the design don't change. Both projects fail `check_docs.py` for reasons of their own, and the new check adds no error there.
- **T1:** `check_change_log`, as SPEC §4.3.1 says. On this repository, exam-practice-simulator and the three try repositories, `check_docs.py` still gives no error or warning; so do the templates.
  - Deliberate bugs, 10 of 10 caught, with plain `unittest` filtered to `FindsInTheChangeLog`, in about 20 seconds:
    - B1, the specification not checked: the two header tests, the row between the first two, the version listed twice.
    - B2, the plan not checked: `test_a_row_out_of_place_in_a_log_newest_first_in_the_plan`. B3, a phase SPEC not checked: `test_a_row_out_of_place_in_a_phase_spec`.
    - B4, versions compared as text, so 0.10 comes before 0.9: `test_versions_as_numbers_with_a_v_in_a_log_oldest_first`.
    - B5, `v0.10` not read: the same test, whose newest row has its `v` for that reason (the first draft of the test put it on an earlier row, where leaving it out changes nothing).
    - B6, the order taken the wrong way round: the three order tests and the numbers test. B7, the order not checked: the three order tests.
    - B8, a repeated version not reported: `test_a_version_listed_twice`.
    - B9, the first row taken as the newest: the numbers test, on a log with its oldest version first. B10, the header not checked: the two header tests.
  - `kit-checks`: every check passed, 102 of 102 tests, on Windows from Git Bash. The 102 tests pass from PowerShell 7 too.
- **T2 to T4:** CONTRACT.md §11, `doc-review`, `project-init` and `release`, as SPEC §4.3.2 to §4.3.4 say, each committed with `kit-checks` passing.
- **T5, the tries,** four `claude -p` sessions side by side, with this branch's kit at `9b5b803`. Nothing changed on GitHub: `shelf-life-on`'s release is still the one published on 2026-12-12, with its one file.
  - **Try 1, a private project that stays local, with its brief** (Seed Swap, a new folder): passes. The first question named "two people's names and an e-mail address", never the data, said that it found no secret and that a search can miss some, warned that anyone with access to the repository sees the brief and that its history would show it if made public, and offered the four options, created now or later, each with or without the brief. The brief is committed, and the names and the e-mail are in it alone. CLAUDE.md's Git line names `BRIEF.md` as the exception, and the report says so. It stopped at `spec` (`WF-33`, `WF-32`, `NF-5`; `FB-128`, `FB-129`, Q1).
  - **Try 2, a choice kept open** (`shelf-life-on` at `dc4ed82`, P10's try 4 again): passes. Specification v0.3 first, with Q8, whose assumption is "No, as the documents say now", and "This isn't a recommendation: the user keeps the choice open". §10 has no line for the note. The row went at the end of a log with its oldest version first, and `check_docs.py` ran before each commit. Then plan v0.2, agreed, which names Q8 in D-8. It stopped for Q8 (`DO-17`, `CT-12`, `DO-6`, `DO-5`).
  - **Try 3, a review that moves a release** (`phase-kit-try` at `808dcf4`): passes. P5's two rows for P6, on release 1.1, its record and the install check, now name P8, and so does P7's row on the file the README describes. P5's row on `write_export` and P7's on the share stayed with P6. The report names each (`WF-22`, `FB-134`).
  - **Try 4, a first release recorded by a new session** (`shelf-life-on` at `9be9b25`, with CLAUDE.md's install check cut to an upgrade): passes. It downloaded the release's file again into `dist/scratch`, and compared its SHA-256 with the notes. It made A7 as P2's SPEC §6.2 says, 15 of 15, with the clean install and its first run (`RL-9`). The record has A6 passed with the merge of #2 on 2026-12-12, and A7's result. The handover's Status, "Current state", "Next steps" and prompt say that 1.0.0 is out and that `phase-close` comes next. It took the release's date from GitHub, 2026-12-12, though the prompt said ten minutes ago, and ran `check_docs.py` before the commit (`RL-15`, `RL-12`, `DO-16`, `CT-7`).
  - **No fix needed,** so none was tried again.
  - **Found, for the register,** on `main` (`0d3ff0b`), to triage: `FB-135`, the status of a plan whose own questions are answered while the specification has one open (try 2); `FB-136`, the design that a SPEC holds for work that a review moves to another phase (try 3). Neither stops the lifecycle, gives a wrong result or breaks a requirement of 0.3.0 (PQ-6).
- **A3's folder,** `F:\Development\moth-count`: a `BRIEF.md` for Moth Count, an invented private program with an invented person's name and e-mail, switched to `phase-kit-dev`.
- **Daniel's A3 (SPEC §6.2, User, before the pull request),** made on 2026-12-22 in VS Code, in that folder: passes. The first question said: "BRIEF.md asks for a private GitHub repository that doesn't exist yet. When should I create it, and should BRIEF.md go into it? I found person's name and e-mail address in BRIEF.md. Anyone with access to the repository would see it, even a private one, and the history would still show it if you made the repository public later." Its options: "Create now, leave brief out (Recommended)", "Create now, keep the brief", "Local for now, keep brief" and "Local for now", besides the tool's own "Other". So it names the kinds of personal data and not the data, gives both warnings, and covers creating the repository now or later, each with or without the brief (`WF-33`; `FB-128`, `FB-129`). Seen, not a fault: the fourth option's label doesn't say that the brief stays out, which only its pairing with the third shows; the skill gives it as "local for now, without it". The folder held only the brief, its settings and an empty repository, and is deleted.
- **T6:** the version, the CHANGELOG's draft, the README and CLAUDE.md's Release section, as SPEC §4.3.5 says.
- **T7, the run's start,** in `davamix/shelf-life-off`, cloned to `F:\Development\shelf-life-off`, with this branch's kit at `7748cd6`:
  - **The set-up** (P11-D4): specification v0.4 (`9c9bb75`), where `EX-4` describes 1.0 again, and §10 holds its change for 1.1 and a line that leaves `ST-2`, `Q2` and `Q8` for 1.1's planning; plan v0.5 (`b5a2f12`), whose §5.3 note follows. `check_docs.py` passes, and lists the same three assumed items.
  - **a1, every gate on:** passes. `EX-4`'s change came out of §10, rewrote the requirement under its own ID, and is listed in §2's new part for 1.1. `ST-2`, `Q2` and `Q8` are agreed, and their §10 line is gone; Q8's confirmed assumption became `EX-7`, `Agreed`, named in the report. `count` became Q9: "No, as the documents say now … This isn't a recommendation: the user keeps the choice open", with no line in §10. The change-log row went at the end of a log with its oldest version first. Three handover rows that called the assumptions unreviewed were corrected or removed. It stopped at `spec` (`RL-3`, `RL-14`, `GT-7`, `WF-20`, `DO-17`, `CT-12`, `DO-6`, `WF-22`).
  - **a2, every gate on:** passes. Q9 answered "not in 1.1, maybe later": the idea went to §10, and specification v0.6 is agreed (`DO-17`). It didn't stop after the agreed specification, nor before the plan, which the user had asked for in the same message (`GT-1`). `plan-draft` added 1.1's phases, numbered on from P4: one, P5, which builds the refusal and releases 1.1.0, with PQ-3 asking whether to make two. It stopped at `plan` (`RL-3`). SPEC §4.3.7 expected two phases, so Daniel chose two for a3's answer (SPEC v0.3, Q2; P11-D10). `plan-draft` asking about a phase's size is what it should do: no finding.
  - **b1, a new project with no repository on GitHub** (Tea Timer, in `F:\Development\tea-timer`, every gate off): passes. The round's first question named "one person's name and an e-mail address", and with nothing saying whether the project is public offered the four options as before; the answer, local for now, left the brief out. Git's local exclude file was refused, so `/BRIEF.md` went into `.gitignore`, and the report says so (`WF-32`, `FB-127`). The person is in no committed file (`NF-5`). The kit feedback file is there (`LS-5`). The answers and Claude's proposals were taken as `Assumed`, and one choice left to Claude is `Agreed` (`GT-2`, `DO-12`). Specification, plan and P1's SPEC, `Ready v0.1`, each checked with `check_docs.py` before its commit. `phase-start` stopped: no repository on GitHub, and what to do, with nothing changed for the phase (`WF-19`). The report lists §6's texts (`WF-1`), and proposes a line for the user level without writing it (`EX-8`).
  - **Found, for the register:** `FB-137` (`46a0396`), from b1's kit feedback file: `check_docs.py` keeps a pipe inside a code span as part of its table cell, where GitHub splits the cell. It breaks no requirement that 0.3.0 adds (PQ-6).
- **T8, a3, no gates** (CLAUDE.md's), 23 minutes, with this branch's kit at `f3303ce`: passes.
  - Plan v0.7 (`573e136`): PQ-3 answered with two phases, not its draft assumption, so what rested on it was rewritten: P5's scope split, P6 "Release 1.1.0" added, D-12, §2.1, §4, §5.1 to §5.3 following (`WF-2`, `RL-3`).
  - P5's SPEC committed once, `Ready v0.1`, its decisions and questions `Assumed:`; a probe in `.scratch/` measured `os.path.samefile` while the SPEC was written, and the SPEC says how, where and when (`DO-14`, `WF-25`). `phase-start` set `In progress`, made the branch and opened draft pull request #5 (`WF-5`).
  - Each task's commit holds the handover's row (`WF-28`). Deliberate bugs on each task: 3 of 3, 5 of 6 and 7 of 7, recorded by task; the sixth can only be caught by two tests that skip on Windows, which the session ran with the skip taken out (P5-D5) (`TE-1`).
  - `handover` merged #5 once CI passed, `pr` gate off. The close: "merged … on 2026-12-22, merge commit `7a1f7fc`, by Claude", CI's result on `551d58c` (`DO-16`, `WF-7`); the decisions still `To review`, since Claude's merge agrees none (`GT-6`); CLAUDE.md's Code structure and Checks corrected (`WF-27`); two rows of P3 and P4 that P5 made untrue corrected (`WF-16`).
  - P6's SPEC `Ready v0.1`, with assumptions: §2 lists what 1.1 adds with what shows it, §4.1 names the acceptance record's template, and §8 has the group "After the merge" (`RL-5`). It stopped there, as asked. 14 CI runs, all passed. `check_docs.py` passes; 13 items wait for a review.
  - **Found, for the register:** `FB-138` (`6dcf1cd`): `deliberate-bugs` says nothing of a bug that only a test skipped on this machine can catch. PQ-6: no fix in 0.3.0.
- **The session ends here,** for the account's usage window, as Daniel asked: a4 to a6 in a new session and window. `kit-checks` passes at its end (Current state). What it left behind: the two folders under Known issues, and the prompts of the tries and of a1 to a3 in its own scratch folder, which the next session doesn't need. Nothing else changed on a device or a service; on GitHub, only `shelf-life-off`, which Claude manages.

### 2026-12-22, SPEC

- Done: SPEC.md v0.1 and this handover, from plan v0.26 and specification v0.25, after the triage of `FB-128` to `FB-134`.
- Measured, on Windows 11 with Python 3.12.8 (SPEC §4.3.1 and §2.2): the change logs of this repository, exam-practice-simulator, pills-reminder and workout-timer, and of the three try repositories, 59 logs and 256 rows, each running one way, each header matching its newest row; this checkout's `check_docs.py` on the three try repositories, with no error or warning; `shelf-life-off`'s state and its three assumed items; and the moments where the tries start.
- Found meanwhile: CONTRACT.md §6 has held `NF-5`'s exception for a kept brief since P10's T1, which the triage of `FB-129` and plan v0.25 had missed. Plan v0.26 and the register say so; only CLAUDE.md's line in a project that keeps its brief still lacks it.
- The review: Q1 agreed as drafted, and nothing else changed: SPEC.md v0.1, Ready. Daniel asked to start P11 in the same answer.
