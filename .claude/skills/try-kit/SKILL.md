---
name: try-kit
description: "Try the kit being built, from this checkout, on a scratch project: build the sample project in a temporary folder, then run a changed script on it, or follow a changed skill's steps there, on the private try repository when the steps need GitHub (pull requests, CI, merges, releases). Use when a phase changes a script or a skill, before its handover."
---

# Try the kit being built

A phase that changes a script or a skill tries it as a project would use it: on a scratch project made from the kit's templates, never on this repository's own documents. Below, `<checkout>` is this repository's root and `<scratch>` a new folder outside it, such as the session's scratchpad. Python is `python` on Windows and `python3` elsewhere.

## Steps

1. **Build the sample project:** from `<checkout>`, run `python3 -I tests/sample_project.py <scratch>/try-kit`. It writes Plant Water, an invented app, as a project made from the current templates that passes `check_docs.py`, and runs `git init` there. It refuses a folder that isn't empty.
   - **A project on an older contract,** to try a move (CONTRACT.md §12): before the phase that raises the contract is merged, build it with `main`'s own builder, from a detached worktree: `git worktree add --detach <scratch>/older origin/main`, then `python3 -I <scratch>/older/tests/sample_project.py <scratch>/try-kit`. Remove the worktree afterwards with `git worktree remove <scratch>/older`.
2. **A changed script:** run it from this checkout in `<scratch>/try-kit`, as a project would, for example `python3 -I <checkout>/plugins/phase-kit/scripts/check_docs.py`. The sample project has no code: to try `deliberate_bugs.py`, make a toy repository like the one in `tests/test_deliberate_bugs.py`.
   - **Code added to the sample project:** add `__pycache__/` and the reports' folder to its `.gitignore` before running anything, then commit. Otherwise the scratch repository tracks a `.pyc`, and a deliberate-bugs run there needs `-B` to keep `git status` clean (P2's T7).
3. **A changed skill,** in one of these ways:
   - **In this session:** follow the skill's SKILL.md from this checkout, working in `<scratch>/try-kit`, and read the kit's plugin root as `<checkout>/plugins/phase-kit`.
   - **In the terminal:** start `claude --plugin-dir <checkout>/plugins/phase-kit` in `<scratch>/try-kit`.
   - **In a new session, from this one:** in `<scratch>/try-kit`, run `claude -p "<prompt>" --plugin-dir <checkout>/plugins/phase-kit --add-dir <checkout>/plugins/phase-kit`. Without `--add-dir`, the session can't read the kit's files outside its folder, and stops. For a skill that changes files, add `--permission-mode acceptEdits` and only the commands it needs, such as `--allowedTools 'Bash(git *)' 'Bash(python *)'`.
     - A `-p` session can't wait for an answer, so the prompt gives any go-ahead the skill will ask for.
     - The prompt also says where to stop: no push, no pull request, not the next skill.
     - Ask the session to report what the skill told it, and to quote what it wrote.
     - A compound command, such as `python …; echo $?`, needs its own approval, which a `-p` session can't get: ask it for the command's output only, then check the exit code yourself by running the same command (P2's T7).
   - **In VS Code:** the `phase-kit-dev` marketplace, made once per PC (P1 SPEC Q2), loads this checkout. In `<scratch>/try-kit`, run `claude plugin enable phase-kit@phase-kit-dev --scope local` (`install` the first time on a PC) and `claude plugin disable phase-kit@phase-kit --scope local`, then open the folder and start a new session. Edits to the checkout reach a new session, or the same one after `/reload-plugins`; the suggestion menu can still show an older description.
   - **Which copy loaded:** to be sure a session got the checkout's kit, put a temporary plain word at the start of a skill's `description` in the checkout. Then, started the same way as that session, run `claude -p "Do not invoke any skill. Quote the first eight words of the description you were given for the skill phase-kit:<name>." --max-turns 1 --tools Skill`. Remove the word with `git restore`. Without `--tools Skill`, the session gets no skill list.
4. **Steps that need GitHub:** pull requests, CI, merges and releases are tried on the private try repository `davamix/phase-kit-try`, made in P4 with Daniel's go-ahead (P4 SPEC Q3). Nothing there is deleted, and its `main` isn't rewritten, without his go-ahead.
   - **Set the project up as a real one would be,** before the first push: `sample_project.py` keeps the SPEC template's "After the merge" group in every phase and writes no §1 goal or §2.2, and its P2 is half done with no branch. Give a phase to try a real state (`Ready`, not started), real manual checks, and fill CLAUDE.md's Checks and Environment. Add a CI workflow with one quick job, so that the CI wait has a run.
   - **The session:** `claude -p "<prompt>" --plugin-dir <kit> --add-dir <kit> --permission-mode acceptEdits --allowedTools "Bash(git *)" "Bash(gh *)" "Bash(python *)" < /dev/null`, where `<kit>` is `<checkout>/plugins/phase-kit`. Without `< /dev/null` it waits 3 s for input. Run it in the background: such a session takes minutes.
   - **The prompt** gives that session's gates ("Gates for this session: phase-spec"), the user's check results, and each go-ahead (push, merge, tag, publish, only in the try repository), says not to file any issue, and asks for a report: each skill's steps, the commits, the pull requests, CI's runs, and quotes of what it wrote.
   - **A session can end early,** at the account's usage limit, before its report: read the try repository's commits, pull requests and runs instead.
   - `gh run list --commit <sha>` needs the full SHA; a short one lists nothing.
   - A session can't leave its folder, so it may put a worktree inside it, `.worktrees/`: remove it with `git worktree remove` before the next session.
5. **Check the documents** after each step that writes one: `python3 -I <checkout>/plugins/phase-kit/scripts/check_docs.py` in `<scratch>/try-kit`.
6. **Record it** in the handover's session log: what was tried, which way, and what happened.
7. **Clean up:** delete `<scratch>/try-kit`, once everything in it is pushed; the try repository stays. It holds no junction, so a recursive delete is safe there. A `claude -p` session may have saved memory notes for the scratch folder, under `~/.claude/projects/<the folder's path, each separator a hyphen>/memory`: delete those notes too. Never delete the `phase-kit-dev` marketplace's folder that way: its plugin folder is a junction to this checkout. Remove the junction first, with `cmd /c rmdir`.
