---
name: phase-docs
description: Write the SPEC.md and HANDOVER.md of a phase-kit project's phase from the implementation plan and the kit's templates, apply the review of a phase's SPEC.md, change a SPEC.md during implementation, and bring one up to date when another phase closes. Use when, in a phase-kit project (its CLAUDE.md names phase-kit and its contract), the user asks to write, create or prepare a phase's documents or specification, when the user answers a phase SPEC's questions, when something found while building a phase contradicts its SPEC.md, and when phase-close hands over a phase that its close affects.
---

# Write a phase's documents

**In a phase-kit project only:** first, look in the project's CLAUDE.md for the line that starts with `- **Kit:** phase-kit`, in "Process" ([CONTRACT.md](${CLAUDE_PLUGIN_ROOT}/CONTRACT.md)'s introduction). If there is no such line, or no CLAUDE.md, stop here, whatever the rest of this skill says: run nothing else, and change nothing. Say that this project isn't built with phase-kit, so this skill doesn't apply. If the folder is new, with no project in it yet, offer `project-init`, which starts one.

Input: a phase ID, e.g. `P3`. The phases, their folders (`docs/phases/PN-<name>/`) and their dependencies are in plan §5.1. If the plan doesn't exist yet, stop: `plan-draft` writes it once the specification is agreed.

Check CLAUDE.md's Process line first. If the project follows an older contract than [CONTRACT.md](${CLAUDE_PLUGIN_ROOT}/CONTRACT.md), stop: offer to move it as CONTRACT.md §12 says, and move it only with the user's go-ahead. If it follows a newer one, stop and say the kit needs updating. The review gates are in the same section.

## Steps

1. **Read the plan's parts for this phase** (`docs/IMPLEMENTATION_PLAN.md`): its row in §5.1 and its summary in §5.2; its rows in §5.3; the decisions `D-n` it applies; §2 architecture, §3 security, §4 testing and §6.1's project rules.
2. **Quote the requirements.** For every requirement ID the phase covers, copy its exact text from `docs/SPECIFICATION.md`, and note the specification's version. Quote the terms, rules and example the phase applies too. The words stay exact, but a link inside them gets the path that works from the phase's folder: `[§4.3](#43-rules)` becomes `[§4.3](../../SPECIFICATION.md#43-rules)`.
3. **Read the code it builds on:** only the merged code this phase uses, the interfaces from its dependencies, and the shared files it will touch.
4. **Take over what earlier phases left.** A session implementing this phase reads only this phase's documents, so whatever it needs from elsewhere goes into SPEC §2.2, naming its source:
   - **First, the phases that are merged but not closed yet** (CONTRACT.md §4). Run `git fetch origin`, then read the handover on `main` of each phase that plan §5.1 says is `In progress`: `git show origin/main:docs/phases/PN-<name>/HANDOVER.md`. If its Status says anything but `Not started`, the phase is merged, and what it leaves for later phases may be incomplete:
     - **With the `phase-spec` gate on:** name it, and offer to close it first, with `phase-close`. A release's last phase that isn't released yet is only named: `release` comes first. Wait for the answer before writing anything.
     - **With the gate off:** name it in the report, and go on. Don't close it: another session may be doing it at this moment.
     - **If it stays open:** take the rows that its "For later phases" has on `main`, like a `Done` phase's below, and say so in SPEC §2.2: "On <today's date>, P4 is merged but not closed yet: its rows may be incomplete." That phase's close then brings this SPEC up to date.
   - **Pending wiring:** from plan §5.4, every `Open` row whose For is this phase, and every row with For `—` that falls inside this phase's scope. Say which this phase completes and which it leaves. Don't scan other handovers for wiring: §5.4 is the register.
   - **Wiring that the plan registered from the start,** with this phase as its From: every such `Open` row. This phase leaves it for another one, and step 6 puts it into the handover.
   - **Lessons:** read the "For later phases" section of every `Done` phase's HANDOVER.md, and take the rows whose For names this phase or `Any` (CONTRACT.md §9). Follow a row's Where only for what the row itself doesn't say. Don't search the other sections of earlier handovers: `phase-close` puts in this section everything a later phase needs.
   - Carry over only what applies: the wiring to complete or leave, pitfalls that will affect this phase's code or tests, decisions that change how the interfaces it uses behave. Quote or summarise each, with its source (`P3-D2`, `P5 handover`).
   - A lesson that applies to every phase belongs in CLAUDE.md, or in a project skill (CONTRACT.md §9). If you find one that isn't there, propose it.
5. **Write SPEC.md** from [the template](${CLAUDE_PLUGIN_ROOT}/templates/phase/SPEC.md) into the phase folder, filling every section:
   - **It stands alone:** a session implementing the phase must not need the specification or the plan.
   - **Ownership:** list the packages and files the phase owns, and name every shared file it changes.
   - **Tasks:** in order, each one session or less, `T1`, `T2`, ….
   - **Measure first** (CONTRACT.md §7), when the design depends on platform or device behaviour nobody has measured:
     - **What a throwaway probe can answer in minutes,** without code this phase has still to build: measure it now. The probe stays in the scratch folder, outside the repository. It may read a device's settings but changes none, and uses no user data, account or paid service. A measurement that needs any of these, or the user's hands, is a task instead. The SPEC uses the result, and says how it was observed: the command or the steps, the environment and the date, with no personal data.
     - **The rest:** the first tasks measure it. Each is a question in §9 that names its task ("T1 measures it"), with what the design assumes until then.
   - **CLAUDE.md's Phase rules:** apply each one, such as which device a check counts on or how a screen's layout is checked.
   - **UI text is a suggestion:** list a screen's main texts so the review can see them, and say they are suggestions. The project's resource files hold the final wording; changing it needs no new SPEC version. Only text quoted from the specification is fixed.
   - **Coverage:** every covered requirement has a test or a manual check in §6.
   - **Manual checks:** each starts with who makes it and when, as the template's §6.2 says: `(User, before the pull request)`. `handover` waits for the user's checks before the pull request, and lists those for the review in the pull request.
   - **A release's last phase:** the last phase of its release in plan §5.1, on which no other phase of that release depends. Its §8 keeps the template's group "After the merge"; every other phase leaves it out. A criterion on the acceptance record follows CONTRACT.md §10: before the merge, a row is `Pass`, or `Waits for An` when a check of §6.2 made after the merge covers its requirement too; after the release, every row is `Pass`. If the plan's "Done when" asks for `Pass` on every row before the merge, that is a mistake in the plan: say so, and correct it there first. Its §4.1 names the acceptance record, `ACCEPTANCE.md`, written from phase-kit's template `templates/phase/ACCEPTANCE.md`, and a task writes it; `phase-start` gives the template's path. Its manual checks include the acceptance checks, `A1`, …, that the record holds. Its §2 lists every requirement that the release adds or changes, not only the phase's own, each with what shows it: the tests by file and class, with the phase that wrote them, and the manual checks, from the earlier phases' SPECs and handovers. The acceptance record is written from that list, so the phase never opens another phase's documents.
   - **Open points** go into §9 as questions, each with the assumption the draft uses.
   - **Status:** `Draft v0.1`.
6. **Write HANDOVER.md** from [the template](${CLAUDE_PLUGIN_ROOT}/templates/phase/HANDOVER.md):
   - Status `Not started`, every task `To do`, next step `T1`.
   - **The prompt:** fill in the phase's ID, name, folder, branch and the project's name. Point 4 holds the phase's own notes: that the SPEC waits for its review, while it is a draft; a device that must be connected, fakes to use while a dependency isn't merged. Keep the template's gates as conditions. In a release's last phase, the release comes before the close, so point 5's last sentence becomes: "If the pr gate is on, wait for me to merge it; if it is off, the skill merges it once CI passes. After the merge: the phase-kit:release skill, which waits for my go-ahead, then phase-kit:phase-close."
   - **Pending wiring:** what this phase will leave for later: the items that the plan registered from the start, each with its `W-n`, and any other already known, with `—`.
   - **For later phases:** the template's empty table, or rows for what the phase already knows it leaves for a later one, such as its SPEC's "Out of scope".
7. **Update the plan:** the phase's status in §5.1 becomes `Spec draft`. Status changes need no new plan version.
   - **With the `phase-spec` gate off,** take the SPEC's draft assumptions before the commit: move each question to §9.1, its assumption as the decision, starting `Assumed:`. A question that names the task that measures it stays in §9 as it is, unmarked: the task answers it. Each decision in §4.5 starts with `Assumed:` too: nobody has reviewed it (CONTRACT.md §5). The SPEC becomes `Ready v0.1`, since taking its assumptions changes nothing else (CONTRACT.md §1), and the plan's status `Ready`. The change log gets no row for it, and doesn't mention the assumptions: their marks show them.
8. **Check, commit, push:** run `<python> -I "${CLAUDE_PLUGIN_ROOT}/scripts/check_docs.py"` with Python's command from CLAUDE.md's Environment, and fix every error. Commit to `main` with `PN spec v0.1: <phase name>`, or `PN spec v0.1: <phase name>, ready with assumptions` with the gate off, and push. If this working copy is on another phase's branch, commit from a worktree on `origin/main` instead.
9. **Next, by the `phase-spec` gate:**
   - **On:** summarise the SPEC and list its open questions, each with its draft assumption, for review. Stop here.
   - **Off:** go on with `phase-start`.

## After the review

- **Higher documents first.** If an answer changes or settles a requirement, update the specification first, with `doc-review`, including a point the specification left open. Its change-log row says where the change came from: "From the P3 spec review (P3 Q1 and Q2): …". The same for the plan. Then quote the new version in SPEC.md.
- **A question that names the task that measures it** stays in §9 until it is measured, whichever of the two cases below applies: agreeing its draft assumption only agrees what the design uses until then. It moves to §9.1 now only if the answer makes the measurement unnecessary.
- **Apply it:**
  - **Agreed without changes:** every question answered as its draft assumption, and nothing else to change. Move the questions from §9 to §9.1, their draft assumptions as decisions. The version stays, and the change log gets no row (CONTRACT.md §1).
  - **Otherwise:** make the changes, raise SPEC.md's version, add a change-log row, and move answered questions from §9 to §9.1.
- **Once the user agrees,** set SPEC.md's status to `Ready vX.Y`, and plan §5.1's to `Ready`.
- **A line of CLAUDE.md that an agreed answer contradicts:** correct it now, in the same commit as the SPEC (CONTRACT.md §6). The new line stays true for every other phase: "Every manual check counts on the emulator" becomes "Every manual check counts on the emulator, apart from P6's, on the user's phone", not "… on the phone". Quote the line in the report, before and after.
- **Update HANDOVER.md too,** which is on `main` until the phase starts: the Status and Spec rows; the task table, if tasks changed; "Current state", "Next steps" and the prompt's point 4, which no longer say that the SPEC waits for its review; any link to a question that moved to §9.1; anything else there that the answers change, such as "Known issues" or "For later phases"; and a line in the session log.
- **Check the documents,** whichever of the next two points follows: run `check_docs.py` as in step 8, and fix every error.
- **Commit and push** to `main`: the SPEC, its handover, the plan's status and CLAUDE.md's corrected line, if there is one, in one commit, `PN spec vX.Y ready: <what the review decided>`, or `PN spec vX.Y: <what changed>` while the SPEC is still a draft. A change to the specification or the plan has its own commit already, from `doc-review`.
- **If the user asked to start the phase** in the same answer, don't commit any of these here: carry on with `phase-start` in the same session. Its first commit on `main` holds them, with the plan's `In progress` instead of `Ready` (CONTRACT.md §7).

## SPEC change during implementation

When something found while building a phase contradicts its SPEC.md (a measurement, a platform limit, a design flaw):

1. **By the `deviation` gate:**
   - **On:** stop and ask the user. Explain what was found, with numbers if there are any, and propose a change. Don't change course until they agree.
   - **Off:** choose the smallest change that keeps every requirement, and go on below. Its row in the handover comes last, in step 7, once the SPEC's new version exists. A change that would drop or weaken a requirement, or touch plan §3, stops for the user whatever the gate.
2. **Commit pending work on the phase branch,** so `git status` is clean before switching.
3. **Higher documents first,** as in "After the review".
4. **Edit SPEC.md on `main`:** `git switch main && git pull --ff-only`, or a worktree on `origin/main` if this working copy is busy or another worktree has `main` (CONTRACT.md §6, "Several sessions on `main`").
   - Raise the version in the header.
   - Apply the change everywhere it shows: scope (§3), files (§4.1), interfaces (§4.2), behaviour (§4.3), decisions (§4.5, each with its `PN-Dn`: the one it has in the handover already, or the next free one), security (§5), tests (§6), tasks (§7), done criteria (§8).
   - Record it in §9.1. When a measurement contradicted the assumption of a question in §9, that question moves there, with what was measured, how it was observed, and what was decided. Otherwise it is the next question number: the problem, and what was decided. With the `deviation` gate off, the decision starts with `Assumed:`, here and in §4.5, so that `--list-assumed` finds it (CONTRACT.md §5).
   - Add a change-log row.
   - New work gets the next free task ID; renumber only tasks that haven't started.
5. **Check, commit and push to `main`:** `PN spec vX.Y: <what changed>`. If the push is refused because another session pushed first, follow CONTRACT.md §6.
6. **Merge it into the phase branch:** `git switch phase/pN-<name> && git merge --no-edit main && git push`.
7. **Update HANDOVER.md** on the branch: the SPEC version in its header, the tasks table, "Next steps", and "Known issues" if the change resolves one. Then "Decisions and deviations": the decision's row, a new one or the one it has, names the SPEC version that holds it ("SPEC v0.3, Q2"). Review: `To review` with the `deviation` gate off, `Agreed` when the user chose the change. The row stays: the pull request lists the decisions to review from there (CONTRACT.md §3). Commit it with the next task, or on its own.

## When another phase closes

`phase-close` calls this with the phase it closed, PM below, and one whose SPEC that close affects, PN. PN's SPEC was written before PM closed, so it may lack what PM learnt, or contradict it. Work on `main`, where `phase-close` works.

1. **Read** the rows for PN or `Any` in PM's "For later phases", and the `Open` wiring for PN in plan §5.4. If PN depends on PM, read the interfaces it uses too, as they were merged.
2. **Compare** each one with PN's SPEC.md:
   - **The SPEC says it already,** or it doesn't touch PN: nothing to do.
   - **It adds something** that contradicts nothing: a line in §2.2, with its source.
   - **It contradicts the SPEC:** the design changes, everywhere it shows, as in step 4 of "SPEC change during implementation". Record it in §9.1 as the next question: "From PM's close: <what PM learnt, and what this SPEC said>", and what was decided. It takes no `PN-Dn`: the next one may be taken already in PN's handover, on its branch. A decision of §4.5 that changes keeps its ID.
   - **A note in §2.2 that PM's rows may be incomplete** goes, now that they are complete. That alone needs no new version.
3. **Nothing to change:** say so, and leave the version.
   - **PN's handover, while the phase hasn't started:** it is on `main` too. With a new version or without one, correct what PM's close makes out of date there, such as "P5 isn't merged yet" in "Current state", "Next steps", "Known issues" or the prompt's point 4.
4. **Otherwise, a new version,** with a change-log row that names PM's close. PN's status in plan §5.1 decides which gate applies (CONTRACT.md §5):
   - **`Spec draft`:** it stays a draft, and the change is part of what the user reviews.
   - **`Ready`, with the `phase-spec` gate on:** any change waits for the user. The SPEC becomes `Draft vX.Y` again, and the plan says `Spec draft`. The handover's Status and Spec rows, "Current state" and the prompt's point 4 say that the SPEC waits for its review. The user's "agreed", or "start PN", makes it `Ready` as "After the review" says.
   - **`Ready`, with the gate off:** `Ready vX.Y`. The decision in §9.1 starts with `Assumed:`, and the handover's Spec row names the new version.
   - **`In progress`, only lines added to §2.2:** they contradict nothing, so they go in without a stop, whatever the gate: `Ready vX.Y`.
   - **`In progress`, a contradiction, with the `deviation` gate on:** don't change the design yet. Explain what PM learnt and the change you propose, and ask with `phase-close`'s questions. Once the user agrees, write the version. Lines for §2.2 that contradict nothing don't wait for that answer: they go in now, as the point above says.
   - **`In progress`, a contradiction, with the gate off:** the smallest change that keeps every requirement, as `Ready vX.Y`. The decision in §9.1 starts with `Assumed:`. A change that would drop or weaken a requirement, or touch plan §3, stops for the user whatever the gate.
5. **Check, commit and push** to `main`: run `check_docs.py` as in step 8 of "Steps", and fix every error. One commit for each phase: `PN spec vX.Y: <what changed>, from PM's close`.
6. **A phase in progress:** leave its branch, its worktree and its handover alone, since another session may be working there. Its own session takes the new version from `main` (`phase-start`, "A newer SPEC on `main`"). Say in the report that the version waits there. If the phase's pull request is open already, say that it shouldn't be merged before that.
