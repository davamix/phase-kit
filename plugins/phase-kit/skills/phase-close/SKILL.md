---
name: phase-close
description: Close a phase of a phase-kit project once its pull request is merged. On main it marks the phase Done in the plan, ticks its done criteria, finishes its HANDOVER.md and updates the pending-wiring register; then it reviews what the phase taught, proposing project skills, CLAUDE.md changes (within its budget) and feedback for the kit itself. Use when the user says a phase's pull request is merged, e.g. "PR is merged" or "close P3", or after the handover skill merges it with the pr gate off.
---

# Close a merged phase

Input: a phase ID, e.g. `P3`. If none is given, take it from the merged pull request or the current branch. The phases and their folders are in plan §5.1.

Check CLAUDE.md's Process line first. If the project follows an older contract than [CONTRACT.md](${CLAUDE_PLUGIN_ROOT}/CONTRACT.md), stop: offer to move it as CONTRACT.md §12 says, and move it only with the user's go-ahead. If it follows a newer one, stop and say the kit needs updating.

**Scripts:** `<python>` is Python's command from CLAUDE.md's Environment.

## Steps

1. **Check the merge.** `gh pr view <N> --json state,mergedAt,url` must show `MERGED`. If it doesn't, stop and say so. Use the `mergedAt` date below.
2. **Update `main`:** `git switch main && git pull --ff-only`. If this working copy is busy with another phase, don't switch it: use `git worktree add --detach ../<repo>-close origin/main`, and remove that worktree when done.
3. **Close the documents.** These edits go straight to `main`, because the phase branch is merged.
   - **Plan §5.1:** the phase's status becomes `Done`.
   - **SPEC.md §8:** tick every done criterion (`- [x]`). Ticking isn't a spec change: no new version.
   - **SPEC.md §9:** move every question that has been answered, by a review or a measurement, to §9.1 as `| Qn | <question> | <decision> |`, keeping its number. This isn't a spec change either: no new version. A question still without an answer is asked now: `check_docs.py` warns while one stays open in a `Done` phase.
   - **HANDOVER.md:**
     - **Status:** `Done. Merged in pull request [#N](<url>) on <date>.`
     - **Last session:** today's date.
     - **Prompt to start or continue:** replace everything under the heading with "Phase done: no prompt needed."
     - **Current state:** merged into `main`, keeping the summary of what was built.
     - **Next steps:** "None for PN.", then the phases that can start now: those in plan §5.1 whose dependencies are all `Done`.
     - **Tasks:** the last task becomes `Done`.
     - **For later phases:** complete it. Start with SPEC.md's "Out of scope" and §4.5, and the handover's decisions, known issues and session log, then anything else in the phase's documents that a later phase needs. Add a row for each thing the section doesn't have yet. `phase-docs` reads only this section of earlier handovers, so what isn't here is lost to later phases.
     - **Session log:** a new entry at the top, `### <date> (close)`: the pull request is merged and the phase closed.
4. **Update the pending-wiring register,** plan §5.4 (CONTRACT.md §8):
   - Each item in the handover's "Pending wiring" with ID `—` gets the next free `W-n`: a row `| W-n | PN | <For> | <What> | Open |`. Write the ID back into the handover's row.
   - Each item SPEC §2.2 says this phase completes, and that the handover doesn't list as still open, becomes `Done (PN)`.
   - An item no longer needed becomes `Dropped: <reason>`.
5. **Check, commit and push to `main`:** run `<python> -I "${CLAUDE_PLUGIN_ROOT}/scripts/check_docs.py"`, fix every error, then commit with `Close PN: mark done in plan, spec and handover` and push.
6. **Review what the phase taught** (CONTRACT.md §9). Each phase runs in fresh sessions, so a lesson not written down is lost to the next one.
   - **Look back** at the handover ("Decisions and deviations", "Known issues", the session log) and at what cost time in this phase's sessions: a command that had to be worked out, a platform behaviour that surprised, a step repeated by hand, a skill that was wrong or missing a case, a document that wasn't enough.
   - **Sort each lesson by who needs it:**
     - every session of this project: CLAUDE.md, if it still fits the budget;
     - one layer, one kind of task or a few phases: a project skill in `.claude/skills/<topic>/`, new or existing, whose description says when it applies;
     - how the next phases' documents are written: CLAUDE.md's "Phase rules";
     - what a named later phase needs to know, or `Any` phase: a row in the handover's "For later phases", which `phase-docs` reads when it writes that phase's documents;
     - any project on the same stack: a project skill for now, marked `Stack candidate` in plan §7;
     - any project, because it is about the process itself: kit feedback, below.
   - **Check CLAUDE.md's size.** If `check_docs.py` warned that it is over budget, propose which sections move into project skills, starting with those only one layer or a few phases need.
   - **Propose** each change with the time or the mistake it saves. A new skill: its name, what it does, and its description. Say plainly when nothing is worth adding; never propose a skill for a one-off.
   - **By the `skills` gate:**
     - **On:** ask the user which to make, and make those.
     - **Off:** make the project changes that clearly save time later, and list them in the report as to review.
   - A new project skill gets the next `SK-n` in plan §7, with its row; that needs no new plan version. Keep any shell script in a file next to its SKILL.md: a skill's text has its positional parameters replaced when it loads. Commit with `Skills after PN: <summary>`, and push.
   - Add a line to the closing session-log entry naming what changed, or "Skills review: nothing to change". Commit it with the skills, or on its own.
7. **Kit feedback.** A lesson about the process itself (the contract, a template, a kit skill) belongs in the kit, so every later project gets it. Describe the change: which kit file, what to change, and why, with the evidence from this phase. Show it to the user, and only with their go-ahead file it as an issue on the kit's repository, named in [plugin.json](${CLAUDE_PLUGIN_ROOT}/.claude-plugin/plugin.json): `gh issue create -R <owner>/<repo> --title "<summary>" --body-file <file>`. Whatever the gates, it is never filed without asking, and nothing about the project's private data goes in it.
8. **Report to the user:** what was closed, the register changes, what the skills review changed or proposes, any kit feedback, and the phases that can start now. For each, say whether its SPEC.md and HANDOVER.md exist; if they don't, `phase-docs` writes them. With the `phase-spec` gate off and an end-to-end run asked for, carry on with `phase-docs` for the next phase.

Leave the phase branch and its worktree alone unless the user asks to delete them.
