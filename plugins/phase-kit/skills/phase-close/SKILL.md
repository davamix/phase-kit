---
name: phase-close
description: Close a phase of a phase-kit project once its pull request is merged. On main it marks the phase Done in the plan, ticks its done criteria, finishes its HANDOVER.md, updates the pending-wiring register and corrects CLAUDE.md's Code structure; then it reviews what the phase taught, proposing project skills, CLAUDE.md changes (within its budget) and feedback for the kit itself, and has the SPECs already written for other phases brought up to date. Use when, in a phase-kit project (its CLAUDE.md names phase-kit and its contract), the user says a phase's pull request is merged, e.g. "PR is merged" or "close P3", after the handover skill merges it with the pr gate off, or, for a release's last phase, once the release skill has published the release.
---

# Close a merged phase

**In a phase-kit project only:** first, look in the project's CLAUDE.md for the line that starts with `- **Kit:** phase-kit`, in "Process" ([CONTRACT.md](${CLAUDE_PLUGIN_ROOT}/CONTRACT.md)'s introduction). If there is no such line, or no CLAUDE.md, stop here, whatever the rest of this skill says: run nothing else, and change nothing. Say that this project isn't built with phase-kit, so this skill doesn't apply. If the folder is new, with no project in it yet, offer `project-init`, which starts one.

Input: a phase ID, e.g. `P3`. If none is given, take it from the merged pull request or the current branch. The phases and their folders are in plan §5.1.

Check CLAUDE.md's Process line first. If the project follows an older contract than [CONTRACT.md](${CLAUDE_PLUGIN_ROOT}/CONTRACT.md), stop: offer to move it as CONTRACT.md §12 says, and move it only with the user's go-ahead. If it follows a newer one, stop and say the kit needs updating.

**Scripts:** `<python>` is Python's command from CLAUDE.md's Environment.

## Steps

1. **Check the merge.** This must show `MERGED`; if it doesn't, stop and say so:

   ```text
   gh pr view <N> --json state,mergedAt,url --jq '[.state, (.mergedAt // empty | fromdateiso8601 | strflocaltime("%Y-%m-%d")), .url] | @tsv'
   ```

   - **The date** it prints is the merge's, in the user's local time (CONTRACT.md §11): use it below. GitHub's own `mergedAt` is in UTC, and can be a day off.
   - **Who merged it** decides what becomes of the decisions to review (CONTRACT.md §5). Never take it from GitHub, which shows the same account either way:
     - **Claude,** when this session's `handover` merged it, or the user says that Claude did.
     - **The user,** when they say that it is merged, or that they merged it.
     - **Nothing says,** as with a bare "close P3": ask, with the report's other questions (step 9). Until they answer, no decision becomes `Agreed`; then set them as step 3 says.
   - **A release's last phase,** whose SPEC §8 has a group "After the merge": check the release too, with its version from plan §5.1's Release column. It prints the tag, whether it is a draft, its date in the user's local time, as the merge's above, and its link:

     ```text
     gh release view vX.Y.Z --json tagName,isDraft,publishedAt,url --jq '[.tagName, .isDraft, (.publishedAt // empty | fromdateiso8601 | strflocaltime("%Y-%m-%d")), .url] | @tsv'
     ```

     If there is none, or it is a draft (`true`), stop: `release` comes first, with the user's go-ahead, then `phase-close` (CONTRACT.md §7). Check that group's other criteria too, such as the install or upgrade check.
2. **Update `main`:** `git switch main && git pull --ff-only`. If this working copy is busy with another phase, or another worktree has `main`, don't switch it: use `git worktree add --detach ../<repo>-close origin/main`, push from it with `git push origin HEAD:main`, and remove that worktree when done (CONTRACT.md §6).
3. **Close the documents.** These edits go straight to `main`, because the phase branch is merged.
   - **Plan §5.1:** the phase's status becomes `Done`.
   - **SPEC.md §8:** tick every done criterion (`- [x]`), in both groups in a release's last phase. Ticking isn't a spec change: no new version.
   - **SPEC.md §9:** move every question that has been answered, by a review or a measurement, to §9.1 as `| Qn | <question> | <decision> |`, keeping its number. For one that a task measured, the decision is the result and how it was observed, from the handover's "Qn measured: …". This isn't a spec change either: no new version. A question still without an answer is asked now: `check_docs.py` warns while one stays open in a `Done` phase.
   - **HANDOVER.md:**
     - **Status:** `Done. Merged in pull request [#N](<url>) on <date>.` In a release's last phase, add `Released as vX.Y.Z on <date>.`, with the release's own date from step 1.
     - **Last session:** today's date.
     - **Prompt to start or continue:** replace everything under the heading with "Phase done: no prompt needed."
     - **Current state:** merged into `main`, keeping the summary of what was built. Add the pull request's link, and CI's result with the commit that it ran on: the handover on the branch was pushed before the pull request opened, so it couldn't record them (CONTRACT.md §6). In a release's last phase, the release too: its tag, date and link. This prints the pull request's last commit, then each of its CI jobs and the result:

       ```text
       gh pr view <N> --json headRefOid,statusCheckRollup --jq '.headRefOid, (.statusCheckRollup[] | [(.name // .context), (.conclusion // .state)] | @tsv)'
       ```

     - **Next steps:** "None for PN.", then the phases that can start now: those in plan §5.1 whose dependencies are all `Done`. When every phase of the plan is `Done`, say that instead: the next release starts with `doc-review`, then `plan-draft`.
     - **Tasks:** the last task becomes `Done`.
     - **Decisions and deviations,** when the user merged it: each `To review` that the pull request's description lists (`gh pr view <N> --json body -q .body`) becomes `Agreed`. One that it doesn't list, left out or taken after the merge, stays `To review`. A `—` stays `—`, listed or not. When Claude merged it, change none.
       - **The same decision's marks in SPEC.md go too:** remove `Assumed:` from the row of §4.5 that holds it, which can have another ID that the handover's row names, and from the question of §9.1 that it names, with any other words there that say it waits for a review. This needs no new version. Every other `Assumed:` stays: the merge says nothing about it.
     - **How to verify:** rewrite it for the merged state, on `main`: the commands and steps that check it now. It no longer names the phase's branch, its worktree or its pull request as something to check out, or a step that is gone.
     - **For later phases** (CONTRACT.md §9): complete it, here, from the first two places below. Then look at the third. Step 6 adds only what its review finds. `phase-docs` reads only this section of earlier handovers, so what isn't here is lost to later phases.
       - **The phase's own documents:** start with SPEC.md's "Out of scope" and §4.5, and the handover's decisions, known issues and session log, then anything else in them that a later phase needs.
       - **What the phase took from earlier ones,** in its SPEC §2.2: each item that still holds, now that the phase is built, and that a later phase needs. Find the row it came from, in "For later phases" of the handover that §2.2 names. If that row is for `Any`, or names a later phase too, leave it: `phase-docs` still reads it there. Otherwise nobody would read it again: write a new row here. Its Where leads to the same exact place, with the path that works from this phase's folder.
       - **The rows of the other `Done` phases,** in their own handovers: this phase's work can have made one untrue, by fixing the fault, removing the limit or building the step that it tells of. Nobody else looks for these. Read that section in the handover of every other phase that plan §5.1 says is `Done`: the rows for `Any`, and those that name a phase that isn't `Done`, since nobody reads the others any more. Correct there each row that this phase's work made untrue, or remove it when nothing of it holds. A row that still holds stays as it is, even when it is old, or repeats what something else says. Leave the handover of a phase in progress, or merged and not closed: that phase's own close completes it.
       - **What gets a row here,** from either of the first two places: only what a later phase couldn't learn from the code, the tests, CLAUDE.md or a project skill. Look there before you write one. The README isn't one of those places: it is for the project's users, and the session that writes a later phase's documents needn't read it. The row's For names the phases of the plan that need it. `Any` is for what every later phase needs, or when the plan has no phase after this one.
       - **The rows already in this section** follow the same rule. They were written while the phase was being built: one that the code, the tests, CLAUDE.md or a project skill says by now goes.
     - **Session log:** a new entry at the top, `### <today's date> (close)`: the pull request is merged and the phase closed. The merge's date, which can be an earlier one, is in the Status.
   - **CLAUDE.md's Code structure:** compare it with what the phase added, moved or removed. `gh pr view <N> --json mergeCommit -q .mergeCommit.oid` gives the merge commit, and `git diff --stat <merge>^1 <merge>` its files. Correct a line that is missing or wrong, as short as its neighbours: phases built in parallel leave this section to their closes.
4. **Update the pending-wiring register,** plan §5.4 (CONTRACT.md §8):
   - Each item in the handover's "Pending wiring" with ID `—` gets the next free `W-n`: a row `| W-n | PN | <For> | <What> | Open |`. Write the ID back into the handover's row.
   - Each item SPEC §2.2 says this phase completes, and that the handover doesn't list as still open, becomes `Done (PN)`.
   - An item no longer needed becomes `Dropped: <reason>`.
5. **Check, commit and push to `main`:** run `<python> -I "${CLAUDE_PLUGIN_ROOT}/scripts/check_docs.py"`, fix every error, then commit with `Close PN: mark done in plan, spec and handover` and push. The commit holds CLAUDE.md's correction and the other phases' rows too. A push refused because a phase built in parallel pushed first: fetch, rebase and keep both statuses, as CONTRACT.md §6 says.
6. **Review what the phase taught** (CONTRACT.md §9). Each phase runs in fresh sessions, so a lesson not written down is lost to the next one.
   - **Look back** at the handover ("Decisions and deviations", "Known issues", the session log) and at what cost time in this phase's sessions: a command that had to be worked out, a platform behaviour that surprised, a step repeated by hand, a skill that was wrong or missing a case, a document that wasn't enough.
   - **Sort each lesson by who needs it:**
     - every session of this project: CLAUDE.md, if it still fits the budget;
     - one layer, one kind of task or a few phases: a project skill in `.claude/skills/<topic>/`, new or existing, whose description says when it applies;
     - how the next phases' documents are written: CLAUDE.md's "Phase rules";
     - what a later phase needs to know: a row in the handover's "For later phases", by step 3's rule, unless step 3 wrote it already;
     - any project on the same stack: a project skill for now, marked `Stack candidate` in plan §7;
     - every project on this machine, whatever the stack (its shell, its paths, how a tool behaves there): the user level, `~/.claude/CLAUDE.md` (CONTRACT.md §9). Propose the line, unless that file says it already, and add it only with the user's go-ahead, whatever the `skills` gate: the file is outside the project, and loads in every project on the machine;
     - any project, because it is about the process itself: kit feedback, below.
   - **Check CLAUDE.md's size.** If `check_docs.py` warned that it is over budget, propose which sections move into project skills, starting with those only one layer or a few phases need.
   - **Prepare the proposals,** each with the time or the mistake it saves. A new skill: its name, what it does, and its description. Say plainly when nothing is worth adding; never propose a skill for a one-off.
   - **Write them down before asking anything,** whatever the gate, so that they survive this session:
     - the new rows for later phases, in the handover's "For later phases";
     - each proposal in the closing session-log entry: what, where, and what it saves, with no personal data. Or "Skills review: nothing to change".

     Commit with `PN close: what the skills review proposes`, and push.
   - **By the `skills` gate:**
     - **On:** ask the user which to make with the report (step 9), and make those once they answer. A later session, asked for them, takes them from the session-log entry.
     - **Off:** make the project changes that clearly save time later, and list them in the report as to review. Record each in the handover's "Decisions and deviations" too, with the next `PN-Dn` and Review `To review`, so that `--list-assumed` finds it (CONTRACT.md §5). A note for the user level is listed too, not added.
   - A new project skill gets the next `SK-n` in plan §7, with its row; that needs no new plan version. Keep any shell script in a file next to its SKILL.md: a skill's text has its positional parameters replaced when it loads. Commit with `Skills after PN: <summary>`, and push.
   - **Once the changes are made,** the closing session-log entry says so: which proposals were made, and which the user turned down. A row of this phase's "For later phases" that a new line of CLAUDE.md or a project skill now says goes. Commit these with the skills, or on their own.
7. **Bring the other phases up to date** (CONTRACT.md §7, "Closing beside other phases"), now that every row and wiring item of this phase is on `main`. Their SPECs were written before this phase closed, and nobody else looks at them again.
   - **Find them.** Among the phases of plan §5.1 that have a SPEC.md on `main` and aren't merged, whatever their status, take each one that:
     - depends on this phase, in plan §5.1's "Depends on"; or
     - is named by a row of this phase's "For later phases". `Any` names every one of them; or
     - is the For of a pending-wiring item that this close registered; or
     - says in its SPEC §2.2 that this phase's rows may be incomplete.
   - **Hand each one to `phase-docs`,** "When another phase closes", one at a time, with this phase and that one. Only `phase-docs` changes another phase's SPEC. What it needs agreed goes into the closing session-log entry, with what it proposes, and then into the report's questions (step 9); go on with the next phase meanwhile.
   - **A phase that is merged but not closed yet** (CONTRACT.md §4) gets no update: name it in the report, as one to close.
   - **Compare** what this phase learnt with each phase that closed while it was being built. `git log --first-parent --format='%h %s' --grep 'PN in progress' origin/main` gives the commit where this phase started; if none matches, it is the one that set its status in plan §5.1. `git log --first-parent --format=%s --grep '^Close P' <that commit>..origin/main` gives the closes since, this one included. For each other phase, read "Decisions and deviations" and "For later phases" in both handovers.
     - **Two entries that can't both hold** are a contradiction. Report it with both sources and the fix you propose: a small fix (CONTRACT.md §6), a row for a later phase, or a new phase. Write it into the closing session-log entry first. Change no merged code here.
     - **None:** say in the report which phases you compared.
   - **Commit and push** what this step added to the session log (`PN close: the other phases`), before asking anything: a later session can then take it up.
8. **Kit feedback.** A lesson about the process itself (the contract, a template, a kit skill, a script) belongs in the kit, so every later project gets it. What happens depends on CLAUDE.md's `Kit feedback` line (CONTRACT.md §9):
   - **`on`:**
     1. **Add** each lesson of step 6 about the process to `docs/PHASE_KIT_FEEDBACK.md`, as the next `KF-n`, unless an item says it already: which kit file, what happened, the cause, and the suggested change, with the evidence from this phase. If the file is missing, create it first from [the template](${CLAUDE_PLUGIN_ROOT}/templates/PHASE_KIT_FEEDBACK.md).
     2. **Commit** the file to `main` with `Kit feedback after PN: <summary>`, and push.
     3. **Offer** every item whose Issue is `none yet`, the earlier sessions' included, with the report (step 9): show the user each one's summary, where, and the suggested change, and ask which to file.
        - **Words after `on`** can say to file none, such as `on, no issues`: then offer nothing, and stop here. The report only says which items were added.
     4. **File** each item the user picks as an issue on the kit's repository, named in [plugin.json](${CLAUDE_PLUGIN_ROOT}/.claude-plugin/plugin.json): `gh issue create -R <owner>/<repo> --title "<summary>" --body-file <file>`, the body being the item's text. Write the issue's link into the item's Issue. An item the user says never to file gets `not to be filed`, with their reason. The others stay `none yet`, and are offered again at the next close. Commit the file again, and push.
   - **`off`:** skip this step: no item, and no proposal.
   - **No line,** as in a project started with kit 0.1.0: if step 6 found a lesson about the process, or the project has a kit feedback file, ask whether to keep the file, with the report's other questions (step 9). Write the answer into CLAUDE.md's Process section as the line, after the Review gates line, commit it to `main`, then go on as `on` or `off`. Otherwise, write nothing.

   Whatever the gates, nothing is filed without the user's go-ahead, and nothing about the project's private data goes into an item or an issue.
9. **Report to the user,** and ask everything in one round, at the end:
   - **What was closed:** the register changes, CLAUDE.md's Code structure, if it changed, the rows for later phases that were carried on from an earlier phase, or removed, and each row of another phase that was corrected or removed, and why. The decisions that the merge agreed, by their ID and what each says, and those that still wait for a review.
   - **The other phases:** each SPEC that changed, with its new version and what changed; each phase that is merged but not closed; what the comparison found.
   - **The questions,** numbered, so that one answer settles them: who merged, if nothing said; the skills review's proposals, with the `skills` gate on; any note for the user level; the kit feedback items to file; what `phase-docs` needs agreed for each phase of step 7.
   - **With a gate off,** what was done without asking: the skills review's changes, and each SPEC changed with `Assumed:`.
   - **What can start now:** the phases of plan §5.1 that aren't `Done`, and whose dependencies all are. For each, say whether its SPEC.md and HANDOVER.md exist; if they don't, `phase-docs` writes them. Then, by the `phase-spec` gate (CONTRACT.md §5):
     - **On:** stop. The next phase's documents are written when the user asks for them.
     - **Off:** carry on with the first phase in plan §5.1 that can start: `phase-docs` writes its documents, or `phase-start` starts it if its SPEC is already `Ready`.
   - **When every phase of the plan is `Done`,** say so instead, and stop, whatever the gates. The next release starts with `doc-review`, which turns ideas of specification §10 into requirements; then `plan-draft` adds its phases (CONTRACT.md §10).

Leave the phase branch and its worktree alone unless the user asks to delete them.
