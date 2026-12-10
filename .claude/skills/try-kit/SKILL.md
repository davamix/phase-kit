---
name: try-kit
description: "Try the kit being built, from this checkout, on a scratch project: build the sample project in a temporary folder, then run a changed script on it, or follow a changed skill's steps there. Use when a phase changes a script or a skill, before its handover."
---

# Try the kit being built

A phase that changes a script or a skill tries it as a project would use it: on a scratch project made from the kit's templates, never on this repository's own documents. Below, `<checkout>` is this repository's root and `<scratch>` a new folder outside it, such as the session's scratchpad. Python is `python` on Windows and `python3` elsewhere.

## Steps

1. **Build the sample project:** from `<checkout>`, run `python3 -I tests/sample_project.py <scratch>/try-kit`. It writes Plant Water, an invented app, as a project made from the current templates that passes `check_docs.py`, and runs `git init` there. It refuses a folder that isn't empty.
2. **A changed script:** run it from this checkout in `<scratch>/try-kit`, as a project would, for example `python3 -I <checkout>/plugins/phase-kit/scripts/check_docs.py`. The sample project has no code: to try `deliberate_bugs.py`, make a toy repository like the one in `tests/test_deliberate_bugs.py`.
3. **A changed skill,** in one of these ways:
   - **In this session:** follow the skill's SKILL.md from this checkout, working in `<scratch>/try-kit`, and read the kit's plugin root as `<checkout>/plugins/phase-kit`.
   - **In the terminal:** start `claude --plugin-dir <checkout>/plugins/phase-kit` in `<scratch>/try-kit`.
   - **In VS Code:** the `phase-kit-dev` marketplace, made once per PC (P1 SPEC Q2), loads this checkout. In `<scratch>/try-kit`, run `claude plugin enable phase-kit@phase-kit-dev --scope local` (`install` the first time on a PC) and `claude plugin disable phase-kit@phase-kit --scope local`, then open the folder and start a new session. Edits to the checkout reach a new session, or the same one after `/reload-plugins`; the suggestion menu can still show an older description.
   - **Which copy loaded:** to be sure a session got the checkout's kit, put a temporary plain word at the start of a skill's `description` in the checkout. Then, started the same way as that session, run `claude -p "Do not invoke any skill. Quote the first eight words of the description you were given for the skill phase-kit:<name>." --max-turns 1 --tools Skill`. Remove the word with `git restore`. Without `--tools Skill`, the session gets no skill list.
4. **Check the documents** after each step that writes one: `python3 -I <checkout>/plugins/phase-kit/scripts/check_docs.py` in `<scratch>/try-kit`.
5. **Record it** in the handover's session log: what was tried, which way, and what happened.
6. **Clean up:** delete `<scratch>/try-kit`. It holds no junction, so a recursive delete is safe there. Never delete the `phase-kit-dev` marketplace's folder that way: its plugin folder is a junction to this checkout. Remove the junction first, with `cmd /c rmdir`.
