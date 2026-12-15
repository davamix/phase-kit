---
name: project-init
description: Start a new project with phase-kit. From the user's brief (pasted text or a file), set up the repository's first documents (specification v0.1, CLAUDE.md, a README, .gitattributes and, if the project keeps one, the kit feedback file), make the first commit, and list the specification's open questions for review. Use when the user wants to start, set up or initialise a new project with phase-kit or the phased workflow, or gives a project brief in an empty repository.
---

# Start a project

Input: the brief, as text in the conversation or a file such as `BRIEF.md`. [BRIEF.md](${CLAUDE_PLUGIN_ROOT}/templates/BRIEF.md) lists what a good brief says; the user needn't follow it.

Read [CONTRACT.md](${CLAUDE_PLUGIN_ROOT}/CONTRACT.md) §1–§5 first: the documents, their sections, the IDs, the statuses and the review gates. Then §9's "Kit feedback" and "The user level".

**Scripts:** `<python>` below is Python 3's command on this machine: `python` on Windows, where `python3` may be a Store shortcut, and `python3` elsewhere. Record the command that works in CLAUDE.md's Environment, without the reason: why another one fails is a note about the machine (step 5).

**The kit's own repository** is the `repository` in [plugin.json](${CLAUDE_PLUGIN_ROOT}/.claude-plugin/plugin.json). It is never the project's: the kit is a plugin, installed apart.

## Steps

1. **Check the folder.** It must be the new project's root.
   - If `docs/SPECIFICATION.md` or `CLAUDE.md` exists already, stop and say so. Never overwrite them.
   - If its git remote (`git remote -v`) is the kit's own repository, stop and say so: the project needs a repository of its own. Say how to go on: remove that remote, or point it at the project's repository, then run this skill again.
   - Anything else already there (a README, a licence, a `.gitignore`, a `.gitattributes`, the brief) stays.
   - If it isn't a git repository yet, run `git init -b main`.
2. **Read the brief, then ask what it leaves open,** in one round of at most four questions (AskUserQuestion), and only what changes the scope or can't be assumed. Ask in this order, skipping each one the brief already answers:
   1. **The repository:** where the project lives; whether it is public, which rules out personal data in it; and, if it doesn't exist yet, whether to create it on GitHub with the first commit, or later. This is the only question about it: step 8 does what the answer says. A brief that names the kit's own repository names none for the project: ask.
   2. **The review gates** (CONTRACT.md §5): every gate, recommended for a first project, or fewer.
   3. **Kit feedback:** whether to keep a kit feedback file, `docs/PHASE_KIT_FEEDBACK.md`, where the project's sessions record what they find wrong with phase-kit itself. On is the default, and recommended.
   4. **Who uses it,** and the platform and devices it runs on.
   5. **The one open point that changes the scope most,** if there is one.

   The user's answers count as part of the brief: a requirement one of them asks for has Source `Requested`. A requirement that comes only from a draft assumption, taken without the user's answer, stays `Proposed`. When more than four are open, the last ones become questions in specification §8, with their draft assumptions, like every other open point. The first three have no place in the specification, so they always fit in the round. Don't ask about the tech stack: `plan-draft` settles it once the specification is agreed. A stack the brief asks for becomes a constraint in §7, with Source `Requested`.
3. **Read the target, where it can be read.** If the brief names a device or an environment that is connected or installed (a phone over adb, an SDK, a runtime), read its facts for §3: model, OS version, screen. Say how and when they were read. What can't be read now becomes a question, not a guess.
4. **Write `docs/SPECIFICATION.md`** from [the template](${CLAUDE_PLUGIN_ROOT}/templates/SPECIFICATION.md): version v0.1, status `v0.1, draft for review`, today's date. Fill every section from the brief:
   - **Requirements** (CONTRACT.md §11): one behaviour each, testable, with numbers. Group them by area, each area with its own ID prefix of two or three capital letters, listed in §5's table; non-functional ones are `NF-n` in §7.
   - **Source:** `Requested` for what the brief asks for; `Proposed` for what you add because the brief implies it or the project needs it (validation, errors, empty states, data safety, permissions, accessibility).
   - **§4.4:** one worked example with invented data. Tests and documents reuse it, and a public repository shows only this data.
   - **§8:** every point the brief leaves open, as `Qn`, with a draft assumption the user can simply confirm.
   - **§10:** ideas from the brief that are not for the first release.
   - The introduction names the plan as plain text, as the template does: `plan-draft` makes it a link once the plan exists.
5. **Write `CLAUDE.md`** from [the template](${CLAUDE_PLUGIN_ROOT}/templates/PROJECT_CLAUDE.md):
   - the overview paragraph, and the status line, where `<X.Y.Z>` is the first release that specification §2 names, in full (`In 1.0` gives `1.0.0`). The line names releases only, never a document's status or version, so it stays true until `release` rewrites it;
   - Process: the contract version as the template has it, the review gates chosen in step 2, and the `Kit feedback` line. For on, keep the template's line. For off, write: ``- **Kit feedback:** off. No session writes `docs/PHASE_KIT_FEEDBACK.md` or proposes kit feedback. Change it to on at any time.``
   - Environment: what this session can see (OS and shell, Python's command, `gh` and whether it is signed in, the SDKs and tools the brief needs, with their paths). It holds the facts the skills read. A note about how this machine behaves, true for every project on it whatever the stack (a shell's quirk, a tool that misbehaves there), belongs at the user level instead (CONTRACT.md §9): show the user the line for `~/.claude/CLAUDE.md`, unless that file says it already, and add it only with their go-ahead, whatever the gates.
   - Git: public or private, from step 2. If the project stays local and the user hasn't chosen yet, say that it is local for now, that the user decides when to create the repository and whether it is public, and treat it as public until then. For a public repository, or one treated as public, add: never commit personal data or secrets (names, addresses, device serial numbers, keys, passwords, local configuration); examples and test data use specification §4.4.
   - Commands, Checks, Phase rules, Code structure, Conventions and Release keep the template's placeholders, the Commands row included: `plan-draft` and P1 fill them in.
6. **Write the repository's files,** each only if there is none:
   - **`README.md`,** with no status of its own: plan §5.1 holds each phase's status, so no skill has to keep the README current. `plan-draft` turns the plan's mention into a link once the plan exists.

     ```markdown
     # <Project>

     <one paragraph from specification §1>

     Built in phases with [phase-kit](https://github.com/davamix/phase-kit). What it does: [the specification](docs/SPECIFICATION.md). How it is built, and each phase's status: the implementation plan's §5.1, once it is written.
     ```

   - **`.gitattributes`,** which keeps line endings stable without choosing them for a stack. P1, or a stack kit, adds the stack's rules.

     ```text
     # Line endings stay stable in every checkout. P1, or a stack kit, adds the stack's rules.
     * text=auto
     *.sh text eol=lf
     ```

   - **`.gitignore`,** with only what no stack decides (`.claude/settings.local.json`, OS files); P1 adds the stack's entries.
   - **With kit feedback on, `docs/PHASE_KIT_FEEDBACK.md`** from [the template](${CLAUDE_PLUGIN_ROOT}/templates/PHASE_KIT_FEEDBACK.md), with the project's name.
7. **Check the documents:** run `<python> -I "${CLAUDE_PLUGIN_ROOT}/scripts/check_docs.py"` from the repository's root, and fix every error.
8. **Commit** everything with the message `Specification v0.1 and the phase workflow`. Then do what step 2's answer about the repository says, without asking again:
   - **With a remote:** push to `main`.
   - **Without one, to be created now:** create it with `gh repo create`, public or private as the answer says, with this folder as its source, and push.
   - **Without one, to be created later:** leave the project local, and say so in the report.

   Never create the kit's own repository, or push to it.
9. **Next, by the `spec` gate:**
   - **On:** report a short summary of the specification; whether kit feedback is on; any note proposed for the user level; then the open questions, each with its draft assumption, and the `Proposed` requirements, so the user can answer in one message ("Q1: yes. Q4: …. XX-7: discard."). Their answers go through the `doc-review` skill. Stop here.
   - **Off:** apply the `doc-review` skill with every draft assumption as the answer and every proposal accepted, each marked `Assumed`, then go on with the `plan-draft` skill.
