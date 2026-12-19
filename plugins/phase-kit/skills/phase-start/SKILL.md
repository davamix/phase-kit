---
name: phase-start
description: Start or resume implementing a phase of a phase-kit project. It loads only that phase's SPEC.md and HANDOVER.md, checks its dependencies, and sets up the phase branch or worktree. Use at the start of a session that works on a phase, e.g. "start P3" or "continue P2", or when the user pastes a handover's prompt.
---

# Start or resume a phase

Input: a phase ID, e.g. `P3`. The phases and their folders are in plan §5.1 (`docs/IMPLEMENTATION_PLAN.md`).

**No phase ID given?** Don't guess. Read plan §5.1 and list the phases that can start: not `Done`, with every dependency `Done`. For each, say whether its SPEC.md and HANDOVER.md exist, and what depends on it. Ask which to start, recommending the one that unblocks the most work, or the riskiest.

## Steps

1. **Load the phase.** First check that the project has its repository on GitHub, which a phase needs (CONTRACT.md §6): `gh repo view --json nameWithOwner -q .nameWithOwner`, in every session, before anything is written or pushed.
   - **It prints `<owner>/<repo>`:** read `docs/phases/PN-*/HANDOVER.md`, then its `SPEC.md`.
   - **It finds no git remote, or none on GitHub:** stop, whatever the gates, and change nothing. Say that the phase can't start without a repository on GitHub, and how to go on:
     - **It exists already:** the user gives its address; then `git remote add origin <address>` and `git push -u origin main`. If `origin` already points somewhere else, ask what to do with that remote first.
     - **It doesn't yet:** ask for its name and whether it is public or private, and create it only with the user's go-ahead: `gh repo create <owner>/<name> --private --source . --push`, or `--public`.
     - **Either way,** the branch to push is `main`, which the kit uses throughout. If the project's branch has another name, such as `master`, say so, and rename it first, once the user agrees: `git branch -m main`.
   - **Any other failure,** such as `gh` not signed in (exit code 4) or no network: say what it is, and stop. It doesn't mean that the repository is missing.
   - If the phase has no SPEC.md yet, write it with `phase-docs`, then follow its `phase-spec` gate. Once the SPEC is `Ready`, carry on here from step 2 in the same session. Never implement a draft.
   - If `phase-docs` left the SPEC's review uncommitted, because the user agreed it and asked to start the phase in the same answer, step 3 commits it.
   - Don't read the specification or the whole plan: the phase documents are meant to be enough. Open them only when the phase documents point to something they don't contain, and note that gap in the handover.
2. **Check that the phase can start.**
   - In plan §5.1, every dependency must be `Done`. If one isn't, stop and say so: work can still go ahead with the fakes SPEC.md names, if the user agrees, or if the gates are all off and SPEC.md names the fakes.
   - SPEC.md's status must be `Ready`. If it is a draft, follow the `phase-spec` gate as `phase-docs` says.
   - Check CLAUDE.md's Process line. If the project follows an older contract than [CONTRACT.md](${CLAUDE_PLUGIN_ROOT}/CONTRACT.md), stop: offer to move it as CONTRACT.md §12 says, and move it only with the user's go-ahead. If it follows a newer one, stop and say the kit needs updating.
3. **Set up the branch,** `phase/pN-<name>`, where `<name>` is the folder's name without its `PN-` prefix. Run `git fetch origin` first.
   - **If the branch exists,** switch to it, or to its worktree, and go to step 5.
   - **Otherwise, this is the first session.** Mark the phase in progress on `main` first, so the branch starts from that commit:
     1. Get an up-to-date `main`: `git switch main && git pull --ff-only`. If this working copy is busy with another phase, or another worktree has `main`, don't switch it: use a new worktree, and work there from now on: `git worktree add --detach ../<repo>-pN origin/main`.
     2. In plan §5.1, set the phase's status to `In progress`. With the SPEC's review uncommitted (step 1), one commit holds both: `PN spec vX.Y ready; PN in progress` (CONTRACT.md §7). Otherwise commit `PN in progress`. Push with `git push origin HEAD:main`. If the push is refused because a phase starting in parallel pushed first, fetch, rebase and keep both statuses, as CONTRACT.md §6 says.
     3. Create the branch from there: `git switch --no-track -c phase/pN-<name>`. Without `--no-track`, a branch made from `origin/main` would track `main`, and a plain `git push` would push to `main`.
     4. Push it, setting the upstream: `git push -u origin phase/pN-<name>`.
4. **Mark it in progress in the handover** (first session only): its status becomes `In progress`. Commit it on the phase branch with `PN handover: in progress`, and push.
   - **A pull request opened early:** if SPEC.md says the pull request opens early, open it now as a draft: `gh pr create --draft --base main --head phase/pN-<name> --title "PN: <phase name>" --body "<goal, from SPEC §1>. Draft: in progress."`. CI then runs on each push, and `handover` fills in the description and marks it ready at the end (CONTRACT.md §6).
5. **Check what the phase needs.** If the handover's prompt or SPEC.md names a device, an emulator or a service, check it is there, with the project skill that drives it if there is one. If it isn't, say so before starting work that needs it.
   - **A template of the kit,** such as the acceptance record's in a release's last phase: SPEC.md names it as phase-kit's `templates/<path>`. Give its path in the kit: `${CLAUDE_PLUGIN_ROOT}/templates/<path>`, for example [the acceptance record's](${CLAUDE_PLUGIN_ROOT}/templates/phase/ACCEPTANCE.md). That path is this machine's, and can hold the user's name: say it in the conversation, and never write it into the project's files, where the kit's name for the template is enough.
6. **Tell the user** the current state, the next steps from the handover, the review gates in force (CLAUDE.md's, or as the session's prompt changed them), and what you are going to do now.

## While working

- Follow SPEC.md, task by task. Commit each task on the phase branch once the checks in CLAUDE.md pass.
- **Each task's commit updates HANDOVER.md too:** the task's row, and "Next steps", which then say what comes after it. A session can be cut short at any time, and the next one starts from there. The rest of the handover can wait for the end of the session (`handover`).
- **A task that measures** what a question of SPEC §9 asks: record the result under "Decisions and deviations", with the question's number ("Q2 measured: …") and how it was observed: the command or the steps, the environment and the date. The question stays in §9, and `phase-close` moves it with that result. A result that contradicts the question's assumption contradicts SPEC.md: follow `phase-docs`, "SPEC change during implementation", instead.
- Record each decision SPEC.md doesn't cover under "Decisions and deviations" in HANDOVER.md as you make it, with the next free `PN-Dn`.
- When something contradicts SPEC.md, the specification or the plan, follow `phase-docs`, "SPEC change during implementation", and its `deviation` gate.
- A new test that passes on its first run is shown able to fail with `deliberate-bugs`, and the handover records the bugs and the tests that caught them.
- A connection left for another phase goes into the handover's "Pending wiring" table, with ID `—`.
