---
name: project-init
description: Start a new project with phase-kit. From the user's brief (pasted text or a file), set up the repository's first documents (specification v0.1, CLAUDE.md, a README, .gitattributes and, if the project keeps one, the kit feedback file), make the first commit, and list the specification's open questions for review. Use when the user wants to start, set up or initialise a new project with phase-kit or the phased workflow, or gives a project brief and asks for the phased workflow.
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
   - Anything else already there (a README, a licence, a `.gitignore`, a `.gitattributes`) stays.
   - **The brief, when it is a file of this folder,** stays too, and step 2 settles whether the repository gets it. If git has it already (`git log --oneline -- <its path>` lists a commit), the repository's history holds it: change nothing there, and say so in the report. A brief pasted in the conversation, or in another folder, isn't a file of the project: say nothing about it.
   - If it isn't a git repository yet, run `git init -b main`.
2. **Read the brief, then ask what it leaves open,** in one round of at most four questions (AskUserQuestion), and only what changes the scope or can't be assumed. Ask in this order, skipping each one the brief already answers:
   1. **The repository:** where the project lives; whether it is public; and, if it doesn't exist yet, whether to create it on GitHub with the first commit, or later. This is the only question about it: step 8 does what the answer says. A brief that names the kit's own repository names none for the project: ask.
      - **With a brief that is a file** (step 1), the question says what happens to it too, before anything is committed: a public project leaves it out of the repository; a private one can keep it.
        - **First, read the brief for personal data:** anything that identifies a person, such as a name, an address, an e-mail or a phone number, and any secret, such as a key or a password. The question names the kinds you found, and how many ("two people's names and an e-mail address"), never the data itself. If you found none, say so, and that a search can miss some: never call the brief clean.
        - **The warning,** whenever the brief can be kept: anyone with access to the repository sees it, a private one too, and its history would show it if the repository is made public later.
        - **Its options are the choices still open,** four at most:
          - **Nothing says whether the project is public:** private, with the brief; private, without it; public, without it; local for now, without it. The first three create the repository with the first commit. "Local for now" leaves public or private open, so the project is treated as public, and the brief stays out.
          - **The brief says that the project is private, and it has no repository yet:** created now, with the brief; now, without it; local for now, with the brief; local for now, without it.
          - **A remote that is private exists already:** the brief kept in the repository, or left out.
      - **When the brief, or a remote, already says that the project is private,** don't skip the question: ask whether to keep the brief in it, with the same warning, and whatever else about the repository is still open, with the options above. It stays one question.
      - **When the question isn't needed,** since the brief or a remote says that the project is public, say before step 8's commit that the brief stays out of it.
   2. **The review gates** (CONTRACT.md §5): every gate, recommended for a first project, or fewer.
   3. **Kit feedback:** whether to keep a kit feedback file, `docs/PHASE_KIT_FEEDBACK.md`, where the project's sessions record what they find wrong with phase-kit itself. On is the default, and recommended.
   4. **Who uses it,** and the platform and devices it runs on.
   5. **The one open point that changes the scope most,** if there is one.

   The user's answers count as part of the brief: a requirement one of them asks for has Source `Requested`. An answer that leaves the choice to you, such as "whatever you recommend", gives `Agreed` to what you recommended, and to no detail that you add while writing it down. A requirement that comes only from a draft assumption, taken without the user's answer, stays `Proposed`. When more than four are open, the last ones become questions in specification §8, with their draft assumptions, like every other open point. The first three have no place in the specification, so they always fit in the round. Don't ask about the tech stack: `plan-draft` settles it once the specification is agreed. A stack the brief asks for becomes a constraint in §7, with Source `Requested`.

   **When the round can't be asked:** this session has no question tool, the tool is refused, or it comes back without the user's answer, as in a session that runs on its own. Don't end the session with the questions in text: go on to the first commit. For what the brief leaves open, take these defaults:
   - **The review gates:** every gate on.
   - **Kit feedback:** on.
   - **The repository:** local for now, treated as public, and to be created later. A git remote that is there already says where the project lives: treat the project as public unless `gh repo view --json visibility` says that it is private.
   - **The brief, when it is a file:** left out of the repository, in a private project too, unless the user has already said to keep it. Adding it later is one commit; taking it out would be rewriting the history.
   - **Anything else:** a question in specification §8, with its draft assumption.

   A default isn't the user's answer: a requirement that rests on one stays `Proposed`. The report says what was taken (step 9).
3. **Read the target, where it can be read.** If the brief names a device or an environment that is connected or installed (a phone, an SDK, a runtime), read its facts for §3: model, OS version, screen. Say how and when they were read. What can't be read now becomes a question, not a guess.
4. **Write `docs/SPECIFICATION.md`** from [the template](${CLAUDE_PLUGIN_ROOT}/templates/SPECIFICATION.md): version v0.1, status `v0.1, draft for review`, today's date. Fill every section from the brief:
   - **Requirements** (CONTRACT.md §11): one behaviour each, testable, with numbers. Group them by area, each area with its own ID prefix of two or three capital letters, listed in §5's table; non-functional ones are `NF-n` in §7.
   - **Source:** `Requested` for what the brief asks for; `Proposed` for what you add because the brief implies it or the project needs it (validation, errors, empty states, data safety, permissions, accessibility). A number that you add to a quality the brief asks for in words, such as "under 2 minutes" for "quick", makes the requirement `Proposed` too: the user hasn't seen that number yet.
   - **§4.4:** one worked example with invented data. Tests and documents reuse it, and the repository shows only this data.
   - **No personal data or secrets,** in this document or any other, whether the repository is public or private (CONTRACT.md §6). Nothing in the brief that identifies a person goes into one, such as a name, an address or an e-mail: say "the user", or what they do.
   - **§8:** every point the brief leaves open, as `Qn`, with a draft assumption the user can simply confirm.
   - **§10:** ideas from the brief that are not for the first release.
   - The introduction names the plan as plain text, as the template does: `plan-draft` makes it a link once the plan exists.
5. **Write `CLAUDE.md`** from [the template](${CLAUDE_PLUGIN_ROOT}/templates/PROJECT_CLAUDE.md):
   - the overview paragraph, and the status line, where `<X.Y.Z>` is the first release that specification §2 names, in full (`In 1.0` gives `1.0.0`). The line names releases only, never a document's status or version, so it stays true until `release` rewrites it;
   - Process: the contract version as the template has it, the review gates chosen in step 2, and the `Kit feedback` line. For on, keep the template's line. For off, write: ``- **Kit feedback:** off. No session writes `docs/PHASE_KIT_FEEDBACK.md` or proposes kit feedback. Change it to on at any time.``
   - Environment: what this session can see (OS and shell, Python's command, `gh` and whether it is signed in, the SDKs and tools the brief needs). Give a tool's path only when it isn't on PATH, with the user's folder written as `~`: a path can hold the user's name. It holds the facts the skills read. A note about how this machine behaves, true for every project on it whatever the stack (a shell's quirk, a tool that misbehaves there), belongs at the user level instead (CONTRACT.md §9): show the user the line for `~/.claude/CLAUDE.md`, unless that file says it already, and add it only with their go-ahead, whatever the gates.
   - Git: public or private, from step 2. If the project stays local and the user hasn't chosen yet, say that it is local for now, that the user decides when to create the repository, before P1 starts, and whether it is public, and treat it as public until then. The template's line on personal data and secrets is for every project: keep it, with its placeholder for the stack's own file, which P1 fills in. When the user chose to keep the brief, the line names it as the one exception (CONTRACT.md §6), after "in this file or any other": "…, apart from `<the brief's path>`, which the user chose to keep in this private repository."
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
8. **Commit** everything with the message `Specification v0.1 and the phase workflow`, the brief included only if the user chose to keep it.
   - **A brief that stays out:** before the commit, add its path from the root, as `/<its name>`, to git's local exclude file, which `git rev-parse --git-path info/exclude` names. The brief stays in the folder, and no later commit picks it up: `git status --short` doesn't show it.
     - **If you may not write that file,** since Claude Code asks the user each time and nobody can answer, or the user says no: don't look for another way to write it. Add the same line to the project's `.gitignore` instead, before the commit. Only then: `.gitignore` is committed, and names there a file that nobody else has.

   Then do what step 2's answer about the repository says, without asking again:
   - **With a remote:** push to `main`.
   - **Without one, to be created now:** create it with `gh repo create`, public or private as the answer says, with this folder as its source, and push.
   - **Without one, to be created later:** leave the project local. The report says that it needs a repository before P1 (step 9).

   Never create the kit's own repository, or push to it.
9. **Report, then go on by the `spec` gate.** Whatever the gate, say:
   - **What was taken by default,** if the round couldn't be asked: each default, and how to change it: CLAUDE.md's `Review gates` and `Kit feedback` lines, and the repository, below.
   - **The brief, when it was kept:** the kinds of personal data it holds, as the question named them, and that CLAUDE.md's Git line names it as the exception to the rule on personal data.
   - **The brief, when it stayed out:** it isn't in the repository, so it is on this machine only. To add it, remove its line from the file that holds it, which you name, git's local exclude file or `.gitignore`, then commit it. If it is `.gitignore`, say that the line is committed, and why. In a repository that had it already, say that its history holds it.
   - **The texts that you worded in specification §6,** each one quoted: messages, labels, a command's output. They are fixed wording once the specification is agreed (CONTRACT.md §11), so ask the user to read them. Leave out those that the brief worded itself.
   - **What became `Agreed`** because the user left the choice to you: each requirement, and what you recommended. They may not have seen it.
   - **The repository,** if the project has none on GitHub yet: it needs one before P1 starts, since pull requests, CI and releases are made there (CONTRACT.md §6). The specification and the plan can be written before that. When the user is ready, they give the address of one that exists, or a name and whether it is public, and you create it.
   - **Kit feedback,** on or off, and any note proposed for the user level.

   Then:
   - **On:** give a short summary of the specification, then the open questions, each with its draft assumption, and the `Proposed` requirements, so the user can answer in one message ("Q1: yes. Q4: …. XX-7: discard."). Their answers go through the `doc-review` skill. Stop here.
   - **Off:** apply the `doc-review` skill with every draft assumption as the answer and every proposal accepted, each marked `Assumed`, then go on with the `plan-draft` skill.
