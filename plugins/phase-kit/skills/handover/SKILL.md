---
name: handover
description: End-of-session routine for a phase of a phase-kit project. It runs the checks CLAUDE.md lists, updates the phase's HANDOVER.md, and commits and pushes; when the done criteria pass, it opens the pull request and waits for CI, and with the pr review gate off it merges the pull request and closes the phase. Use when the user says to wrap up, hand over, end the session or save progress, or when a phase's tasks are all done.
---

# Hand over a phase

**Scripts:** `<python>` is Python's command from CLAUDE.md's Environment. [wait_ci.py](${CLAUDE_PLUGIN_ROOT}/scripts/wait_ci.py) waits for CI.

## Steps

1. **Run the checks** in CLAUDE.md's "Checks" section, in its order and under its conditions (for example: device tests only when UI code changed since their last full run). If the section is still empty, say so, and run what the phase's SPEC §8 names.
   - **The contract first:** check CLAUDE.md's Process line. If the project follows an older contract than [CONTRACT.md](${CLAUDE_PLUGIN_ROOT}/CONTRACT.md), stop: offer to move it as CONTRACT.md §12 says, and move it only with the user's go-ahead. If it follows a newer one, stop and say the kit needs updating.
   - **Keep each command's exit code.** Don't pipe a build into `grep` or `tail` and chain the next step with `&&`: the pipe returns the last command's code, so the next step runs after a failed build. Write the output to a file and read the file instead.
   - Note the results exactly: counts, failures, and the device or environment for each. Never call something passing unless it ran and passed. If only documents changed since a full run passed, don't run it again: say which commit it ran on.
2. **Push decisions up.**
   - **Does it need a new SPEC version?** A decision that only settles a point SPEC.md leaves open stays in the handover. One that contradicts SPEC.md's text, including a changed internal interface or behaviour SPEC.md describes, needs a new SPEC version: follow `phase-docs`, "SPEC change during implementation", and its `deviation` gate. New wording for a UI text SPEC.md lists as a suggestion isn't a contradiction.
   - **Specification or plan first,** when a decision changes them (`doc-review`).
3. **Open the pull request, if the phase is complete:** every done criterion in SPEC §8 passes, apart from those that need the pull request itself. Open it before writing the handover, so the handover can record its number and CI's result.
   - Commit any remaining work on the phase branch, and push it.
   - Write the body (template below) to a file outside the repository, then `gh pr create --base main --head phase/pN-<name> --title "PN: <phase name>" --body-file <file>`.
   - **Wait for CI:** run `<python> -I "${CLAUDE_PLUGIN_ROOT}/scripts/wait_ci.py"` in the background, and wait for it. `CI exit=0` means every run passed. Otherwise `gh run view <run> --log-failed` shows why: fix the cause on the branch, push, and wait again.
4. **Update HANDOVER.md** in the phase folder:
   - **Last session:** today's date.
   - **Status:** `In progress`, `Blocked` or `Done`. With a pull request open: `In progress: all tasks done; pull request [#N](<url>) is open`.
   - **Prompt to start or continue:** make sure it works as it is for the next session. Point 4 holds what that session must know first: a question waiting for the user, a device that must be connected, a pull request that may have been merged or have review comments.
   - **Current state:** rewrite it to describe the state now; don't append. Include the pull request's link and CI's result, if there is one.
   - **Next steps:** concrete enough to start without reading anything else. With a pull request open: deal with review comments, then `phase-close` after the merge.
   - **Tasks:** each one's status. With a pull request open, the last task is `In review`.
   - **Decisions and deviations:** a row for each new decision, with the next free `PN-Dn`. Review: `—` when it settles a point SPEC.md left open, `To review` when it was taken with a review gate off or the user should see it.
   - **Known issues** and **Pending wiring:** keep them current. A new wiring item gets ID `—` and the phase it is for, or `—`.
   - **For later phases:** add what this session found that a later phase needs: a decision, a limit, something left out of scope, a pitfall. One row each: For (a phase ID, several, or `Any`), What (the knowledge itself, in a sentence or two), Where (the exact place that says more: a file and section, an ID, or this session's entry in the session log when the finding is written down nowhere else). A connection left to make is pending wiring instead (CONTRACT.md §9).
   - **How to verify:** the commands and manual steps that check the current state.
   - **Session log:** a new entry at the top: what was done, the deliberate bugs and the tests that caught them, anything worth knowing.
   - **What the session left behind:** if it changed a device, an emulator or a service (a permission, a setting, test data), say whether it was put back.
5. **Check, commit and push.** Run `<python> -I "${CLAUDE_PLUGIN_ROOT}/scripts/check_docs.py"`, fix every error, then commit on the phase branch with a message that summarises the session, and push. With a pull request open, this push runs CI again: wait for it as in step 3.
6. **The merge, by the `pr` gate:**
   - **On:** leave it to the user. Once they have merged it, `phase-close` closes the phase on `main`.
   - **Off:** merge it yourself once CI passed on the last commit and every done criterion passes. If `main` moved on, first merge it into the branch (`git fetch origin && git merge --no-edit origin/main`), run the checks again, push and wait for CI. Then `gh pr merge <N> --merge`, and carry on with `phase-close`.
7. **Report to the user:** what was done, the check results, the decisions to review, and the next steps.

## Pull request body

Fill in each part from SPEC.md and HANDOVER.md. Leave out "Left for the reviewer" when there are no manual checks left.

```markdown
## Goal

PN of the [implementation plan](docs/IMPLEMENTATION_PLAN.md): <goal, from SPEC §1>. Details: [SPEC.md](docs/phases/PN-<name>/SPEC.md) · progress and decisions: [HANDOVER.md](docs/phases/PN-<name>/HANDOVER.md).

## What's in it

- <one bullet per area, naming the requirement IDs it covers>

## Checks

- <each check from CLAUDE.md, with its result and counts>
- <device or manual checks, naming the device, or "No device checks: <reason>">

## Decisions to review

<the handover's decisions marked To review, and those where SPEC.md was silent or was changed; or "None.">

## Left for the reviewer

- [ ] <manual check>

## Pending wiring

<from the handover, or "None.">
```
