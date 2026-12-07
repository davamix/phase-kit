---
name: project-init
description: Start a new project with phase-kit. From the user's brief (pasted text or a file), set up the repository's first documents (specification v0.1, CLAUDE.md, README), make the first commit, and list the specification's open questions for review. Use when the user wants to start, set up or initialise a new project with phase-kit or the phased workflow, or gives a project brief in an empty repository.
---

# Start a project

Input: the brief, as text in the conversation or a file such as `BRIEF.md`. [BRIEF.md](${CLAUDE_PLUGIN_ROOT}/templates/BRIEF.md) lists what a good brief says; the user needn't follow it.

Read [CONTRACT.md](${CLAUDE_PLUGIN_ROOT}/CONTRACT.md) §1–§5 first: the documents, their sections, the IDs, the statuses and the review gates.

**Scripts:** `<python>` below is Python 3's command on this machine: `python` on Windows, where `python3` may be a Store shortcut, and `python3` elsewhere. Record it in CLAUDE.md's Environment.

## Steps

1. **Check the folder.** It must be the new project's root.
   - If `docs/SPECIFICATION.md` or `CLAUDE.md` exists already, stop and say so. Never overwrite them.
   - Anything else already there (a README, a licence, a `.gitignore`, the brief) stays.
   - If it isn't a git repository yet, run `git init -b main`.
2. **Read the brief, then ask what's missing,** in one round of at most four questions (AskUserQuestion), and only about what changes the scope or can't be assumed:
   - who uses it, and the platform and devices it runs on;
   - whether the repository is public, which rules out personal data in it;
   - the review gates (CONTRACT.md §5): every gate, recommended for a first project, or fewer;
   - the one open point that changes the scope most, if there is one.

   Every other open point becomes a question in specification §8, with the assumption v0.1 uses. Don't ask about the tech stack: `plan-draft` settles it once the specification is agreed. A stack the brief asks for becomes a constraint in §7, with Source `Requested`.
3. **Read the target, where it can be read.** If the brief names a device or an environment that is connected or installed (a phone over adb, an SDK, a runtime), read its facts for §3: model, OS version, screen. Say how and when they were read. What can't be read now becomes a question, not a guess.
4. **Write `docs/SPECIFICATION.md`** from [the template](${CLAUDE_PLUGIN_ROOT}/templates/SPECIFICATION.md): version v0.1, status `v0.1, draft for review`, today's date. Fill every section from the brief:
   - **Requirements** (CONTRACT.md §11): one behaviour each, testable, with numbers. Group them by area, each area with its own ID prefix of two or three capital letters, listed in §5's table; non-functional ones are `NF-n` in §7.
   - **Source:** `Requested` for what the brief asks for; `Proposed` for what you add because the brief implies it or the project needs it (validation, errors, empty states, data safety, permissions, accessibility).
   - **§4.4:** one worked example with invented data. Tests and documents reuse it, and a public repository shows only this data.
   - **§8:** every point the brief leaves open, as `Qn`, with a draft assumption the user can simply confirm.
   - **§10:** ideas from the brief that are not for the first release.
5. **Write `CLAUDE.md`** from [the template](${CLAUDE_PLUGIN_ROOT}/templates/PROJECT_CLAUDE.md):
   - the overview paragraph and `**Status:** specification draft`;
   - Process: the contract version as the template has it, and the review gates chosen in step 2;
   - Environment: what this session can see (OS and shell, Python's command, `gh` and whether it is signed in, the SDKs and tools the brief needs, with their paths);
   - Git: public or private. For a public repository add: never commit personal data or secrets (names, addresses, device serial numbers, keys, passwords, local configuration); examples and test data use specification §4.4.
   - Commands, Checks, Phase rules, Code structure, Conventions and Release keep the template's placeholders: `plan-draft` and P1 fill them in.
6. **Write `README.md`** if there is none: the name, one paragraph from §1, the status (specification draft), and a line saying the project is built in phases with [phase-kit](https://github.com/davamix/phase-kit), with links to the specification and, once it exists, the plan. Add a `.gitignore` with only what no stack decides (`.claude/settings.local.json`, OS files); P1 adds the stack's entries.
7. **Check the documents:** run `<python> -I "${CLAUDE_PLUGIN_ROOT}/scripts/check_docs.py"` from the repository's root, and fix every error.
8. **Commit** everything with the message `Specification v0.1 and the phase workflow`.
   - With a remote, push to `main`.
   - Without one, ask whether to create it with `gh repo create`, and whether public or private. Create it only with a yes.
9. **Next, by the `spec` gate:**
   - **On:** report a short summary of the specification, then the open questions, each with its draft assumption, and the `Proposed` requirements, so the user can answer in one message ("Q1: yes. Q4: …. XX-7: discard."). Their answers go through the `doc-review` skill. Stop here.
   - **Off:** apply the `doc-review` skill with every draft assumption as the answer and every proposal accepted, each marked `Assumed`, then go on with the `plan-draft` skill.
