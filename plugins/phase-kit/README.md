# phase-kit

Build a project with Claude in reviewed phases. You write a brief. Claude turns it into a specification, then an implementation plan cut into phases, and builds one phase at a time, each on its own branch with its own pull request. Every phase has a short specification and a handover, so any new session can carry on from the last one. Review gates decide where Claude stops for you: at every step, or only where you choose. It works for any kind of software project.

## What it needs

phase-kit works in **Claude Code only:** the terminal and the VS Code extension. It needs a folder with your project, and:

- **git,** installed on your machine.
- **A GitHub account,** with the GitHub CLI (`gh`) installed and signed in. Each project needs its own repository on GitHub before its first phase starts.
- **Python 3.9 or later,** for the kit's scripts.

## Install

In Claude Code, 2.1.275 or later:

```text
/plugin install phase-kit --marketplace davamix/phase-kit
```

Then start a new session, and type `/phase-kit` to see its nine skills. [The full guide](https://github.com/davamix/phase-kit#install) has the steps for VS Code and for updates.

## Three examples

| You say | What comes of it |
|---|---|
| "Start a new project with phase-kit from BRIEF.md" | A specification, v0.1, with its open questions for you, a CLAUDE.md and a README |
| "Q1: yes. Q3: 10 minutes. XX-7: discard." | The specification's next version, with your answers in it and a line in its change log |
| "Start P1" | Phase 1 loaded, its branch made, and its tasks built one by one, each with its checks and its commit |

## What it runs, writes and sends

| | |
|---|---|
| **Runs** | git, `gh`, and your project's own commands, such as its build and its tests, as your CLAUDE.md lists them. Three Python scripts of its own: one checks the documents, one waits for CI, and one puts deliberate bugs in your code to show that tests can fail. That one changes one source file at a time and puts it back. |
| **Writes in your project** | Its documents in `docs/`, CLAUDE.md, a README, `.gitattributes`, `.gitignore`, project skills in `.claude/skills/`, and the code of each phase. Later sessions in that project load CLAUDE.md and the skills. All of it is in git, apart from one line in git's own exclude file when your brief stays out of the repository. |
| **Writes outside it** | A line in `~/.claude/CLAUDE.md`, only when you agree to that line. A git worktree beside your project's folder, when another phase is using it. Files in the session's temporary folder. A release's install check, if your project has one, installs your own project where you said. |
| **Sends to GitHub,** with your account | Commits, some of them straight to `main`; branches and pull requests. You merge each pull request, unless you turn that gate off. A tag, a release, a new repository, and an issue on the kit's own repository always wait for your go-ahead. |

The kit sends nothing anywhere else. The only address of its own is its repository on GitHub. What your project's own commands send is up to your project.

## If something goes wrong

- **No `/phase-kit` skill is listed.** Start a new session. In VS Code, restart VS Code. `claude plugin list` must show the plugin as enabled.
- **On Windows, `python3` opens the Microsoft Store, or does nothing.** It is a shortcut, not Python. Install Python, and check that `python --version` works: the kit uses `python` on Windows.
- **`gh` isn't signed in.** Run `gh auth login`, then ask again.
- **"The project follows an older contract."** Your documents were made with an earlier kit. Claude offers to move them to the current structure, and does it only if you agree. If the project's contract is the newer one, update the kit.

## Privacy, support, security and licence

- **Privacy:** the kit collects nothing. [Privacy statement](https://github.com/davamix/phase-kit/blob/main/PRIVACY.md).
- **Support:** [open an issue](https://github.com/davamix/phase-kit/issues).
- **Security:** [report a vulnerability in private](https://github.com/davamix/phase-kit/blob/main/SECURITY.md).
- **Licence:** [MIT](https://github.com/davamix/phase-kit/blob/main/LICENSE). The documents the kit writes in a project belong to that project, and need no notice.
