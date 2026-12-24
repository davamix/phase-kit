---
name: handover
description: End-of-session routine for a phase of a phase-kit project. It runs the checks CLAUDE.md lists, updates the phase's HANDOVER.md, and commits and pushes; when the done criteria pass, it opens the pull request, or marks ready the draft already open, and waits for CI, and with the pr review gate off it merges the pull request and closes the phase. Use when, in a phase-kit project (its CLAUDE.md names phase-kit and its contract), the user says to wrap up, hand over, end the session or save progress, or when a phase's tasks are all done.
---

# Hand over a phase

**In a phase-kit project only:** first, look in the project's CLAUDE.md for the line that starts with `- **Kit:** phase-kit`, in "Process" ([CONTRACT.md](${CLAUDE_PLUGIN_ROOT}/CONTRACT.md)'s introduction). If there is no such line, or no CLAUDE.md, stop here, whatever the rest of this skill says: run nothing else, and change nothing. Say that this project isn't built with phase-kit, so this skill doesn't apply. If the folder is new, with no project in it yet, offer `project-init`, which starts one.

**Scripts:** `<python>` is Python's command from CLAUDE.md's Environment. [wait_ci.py](${CLAUDE_PLUGIN_ROOT}/scripts/wait_ci.py) waits for CI.

## Steps

1. **Run the checks** in CLAUDE.md's "Checks" section, in its order and under its conditions (for example: device tests only when UI code changed since their last full run). If the section is still empty, say so, and run what the phase's SPEC §8 names.
   - **The contract first:** check CLAUDE.md's Process line. If the project follows an older contract than [CONTRACT.md](${CLAUDE_PLUGIN_ROOT}/CONTRACT.md), stop: offer to move it as CONTRACT.md §12 says, and move it only with the user's go-ahead. If it follows a newer one, stop and say the kit needs updating.
   - **Keep each command's exit code.** Don't pipe a build into `grep` or `tail` and chain the next step with `&&`: the pipe returns the last command's code, so the next step runs after a failed build. Write the output to a file and read the file instead.
   - Note the results exactly: counts, failures, and the device or environment for each. Never call something passing unless it ran and passed. If only documents changed since a full run passed, don't run it again: say which commit it ran on.
2. **Push decisions up.**
   - **Does it need a new SPEC version?** A decision that only settles a point SPEC.md leaves open stays in the handover. One that contradicts SPEC.md's text, including a changed internal interface or behaviour SPEC.md describes, needs a new SPEC version: follow `phase-docs`, "SPEC change during implementation", and its `deviation` gate. New wording for a UI text SPEC.md lists as a suggestion isn't a contradiction.
   - **Specification or plan first,** when a decision changes them (`doc-review`).
3. **Is the phase complete?** It is when every done criterion in SPEC §8 passes, apart from those that need the pull request itself. In a release's last phase, whose §8 has a group "After the merge", only the criteria before that group count here. If it isn't complete, go on to step 4.
   - **A newer SPEC on `main`:** another phase's close may have changed this phase's SPEC.md while it was built. Run `git fetch origin`, then `git log --oneline HEAD..origin/main -- docs/phases/PN-<name>/SPEC.md`. If it lists a commit, take it as [phase-start](${CLAUDE_PLUGIN_ROOT}/skills/phase-start/SKILL.md) says, "A newer SPEC on `main`". The phase isn't complete until the work follows the new version: put it right now and run the checks again (step 1), or go on to step 4 with that as the next step.
   - **The user's checks first.** List each of the user's checks in SPEC §6.2 that comes before the pull request, or at one of the phase's tasks, and whose result the handover doesn't hold yet. Ask the user to make them, and wait for their results: whatever the gates, only the user can make them. Record each result in the session log. If the session ends before they report, the phase isn't complete yet: go on to step 4, with the checks that wait named in the status and in the prompt's point 4, and stop after step 5, leaving the pull request as it is.
   - **A check made another way** than SPEC §6.2 says, with other steps or on another device:
     - **The user's:** it counts if the user accepts it as that check's result. Ask, if their message doesn't say so. Record how it was made, what it showed, and that they accepted it.
     - **Claude's:** it is a decision of the phase, with Review `To review`: how it was made, why, and what it showed. The pull request lists it, so it doesn't wait for the user here.
     - **What it can't show is still to check,** even when the user accepts it: accepting settles how the check was made, not what the SPEC asks it to show. Record what it does show, say which part is missing and why, and ask for that part. Doing without it changes the SPEC (step 2), and so does a result that shows the SPEC's check to be wrong.
   - **A question still to measure:** while SPEC §9 has a question that names a task, and the handover holds no result for it, the phase isn't complete.
   - **Find the pull request:** `gh pr list --head phase/pN-<name> --state open --json number,url,isDraft`. A draft opened early (CONTRACT.md §6) is the phase's pull request: step 6 updates it instead of opening another.
4. **Update HANDOVER.md** in the phase folder. A complete phase's pull request opens only after this is pushed, so that CI runs once (CONTRACT.md §6).
   - **Last session:** today's date.
   - **Status:** `In progress`, `Blocked` or `Done`. For a complete phase: `In progress: all tasks done; pull request [#N](<url>)` when one is open already, otherwise `In progress: all tasks done; the pull request opens from this commit`.
   - **Prompt to start or continue:** make sure it works as it is for the next session. Point 4 holds what that session must know first: a question waiting for the user, a device that must be connected, a pull request that may have been merged or have review comments.
   - **Current state:** rewrite it to describe the state now; don't append. Include what the checks found. CI's result on the pull request isn't known yet: step 8 reports it, and `phase-close` records it on `main`.
   - **Next steps:** concrete enough to start without reading anything else. For a complete phase, say who merges as a condition, since a session's prompt can change the gates: if the `pr` gate is on, the user merges after the review, and comments are dealt with first; if it is off, `handover` merges once CI passes. Then `phase-close`; in a release's last phase, `release` first.
   - **Tasks:** each one's status, which the tasks' commits have kept up to date: check them. For a complete phase, the last task is `In review`.
   - **Decisions and deviations:** a row for each new decision, with the next free `PN-Dn`. Review: `—` when it settles a point SPEC.md left open, `To review` when it was taken with a review gate off or the user should see it. A decision that moved into SPEC.md keeps its row, which names the SPEC version that holds it (CONTRACT.md §3).
   - **Known issues** and **Pending wiring:** keep them current. A new wiring item gets ID `—` and the phase it is for, or `—`. One that the plan registered from the start keeps its `W-n`.
   - **For later phases:** add what this session found that a later phase needs: a decision, a limit, something left out of scope, a pitfall. One row each: For (a phase ID, several, or `Any`), What (the knowledge itself, in a sentence or two), Where (the exact place that says more: a file and section, an ID, or this session's entry in the session log when the finding is written down nowhere else). A connection left to make is pending wiring instead (CONTRACT.md §9).
   - **How to verify:** the commands and manual steps that check the current state.
   - **Session log:** a new entry at the top: what was done, the user's checks and their results, the deliberate bugs and the tests that caught them, anything worth knowing.
   - **What the session left behind:** if it changed a device, an emulator or a service (a permission, a setting, test data), say whether it was put back.
5. **Check, commit and push.** Run `<python> -I "${CLAUDE_PLUGIN_ROOT}/scripts/check_docs.py"`, fix every error, then commit on the phase branch with a message that summarises the session, and push. A push to a branch with an open pull request starts CI; one with no pull request starts none. If the phase isn't complete but a draft is open, wait for CI as in step 6.
6. **Open the pull request,** if the phase is complete. CI then runs once, on the commit step 5 pushed.
   - Write the body (template below) to a file outside the repository. `gh repo view --json nameWithOwner -q .nameWithOwner` gives `<owner>/<repo>` for its links.
   - **None open:** `gh pr create --base main --head phase/pN-<name> --title "PN: <phase name>" --body-file <file>`.
   - **A draft opened early:** `gh pr edit <N> --title "PN: <phase name>" --body-file <file>`, then `gh pr ready <N>`. CI already runs on the pushed commit; marking the draft ready starts no run.
   - **Wait for CI:** run `<python> -I "${CLAUDE_PLUGIN_ROOT}/scripts/wait_ci.py"` in the background, and wait for it. `CI exit=0` means every run passed. Otherwise `gh run view <run> --log-failed` shows why: fix the cause on the branch, update the handover, commit and push, and wait again.
7. **The merge, by the `pr` gate:**
   - **On:** leave it to the user. Once they have merged it, `phase-close` closes the phase on `main`; in a release's last phase, `release` comes first.
   - **Off:** merge it yourself once CI passed on the last commit and every done criterion passes. With no reviewer, the user's checks for the review come first: ask for them and wait, as in step 3. If `main` moved on, first merge it into the branch (`git fetch origin && git merge --no-edit origin/main`), run the checks again, push and wait for CI. If that brings a newer SPEC.md of this phase, the phase isn't complete any more: go back to step 3. Then `gh pr merge <N> --merge`, and carry on with `phase-close`. In a release's last phase, `release` comes between the merge and `phase-close`, and waits for the user's go-ahead (CONTRACT.md §7).
8. **Report to the user:** what was done, the check results, the pull request's link and CI's result, the decisions to review, and the next steps.

## Pull request body

Fill in each part from SPEC.md and HANDOVER.md. Every link is a full address, never a relative path: GitHub resolves a relative link against the pull request's own page, where it leads nowhere. The plan, the specification and SPEC.md link to `main`, where their versions go, and HANDOVER.md to the phase's branch. Any other file links to the branch if the pull request changes it, and to `main` if it doesn't. Leave out "Left for the reviewer" when SPEC §6.2 has no check for the review.

```markdown
## Goal

PN of the [implementation plan](https://github.com/<owner>/<repo>/blob/main/docs/IMPLEMENTATION_PLAN.md): <goal, from SPEC §1>. Details: [SPEC.md](https://github.com/<owner>/<repo>/blob/main/docs/phases/PN-<name>/SPEC.md) · progress and decisions: [HANDOVER.md](https://github.com/<owner>/<repo>/blob/phase/pN-<name>/docs/phases/PN-<name>/HANDOVER.md).

## What's in it

- <one bullet per area, naming the requirement IDs it covers>

## Checks

- <each check from CLAUDE.md, with its result and counts>
- <the manual checks made before the pull request, Claude's and the user's, naming the device, and how, for one made another way than the SPEC says; or "No device checks: <reason>">

## Decisions to review

<the handover's decisions marked To review, and those where SPEC.md was silent or was changed, each with the SPEC version its row names, if any; or "None.">

## Left for the reviewer

- [ ] <each check in SPEC §6.2 for the review>

## Pending wiring

<from the handover, or "None.">
```
