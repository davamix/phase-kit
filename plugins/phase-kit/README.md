# phase-kit

Build a project with Claude in reviewed phases. You write a brief. Claude turns it into a specification, then an implementation plan cut into phases, and builds one phase at a time, each on its own branch with its own pull request. Review gates decide where Claude stops for you: at every step, or only where you choose. It works for any kind of software project.

## What it needs

phase-kit works in Claude Code: the terminal and the VS Code extension. It needs:

- **git,** installed on your machine.
- **A GitHub account,** with the GitHub CLI (`gh`) installed and signed in. Each project needs its own repository on GitHub before its first phase starts.
- **Python 3.9 or later,** for the kit's scripts.

## Install

In Claude Code:

```text
/plugin install phase-kit --marketplace davamix/phase-kit
```

Then start a new session, and type `/phase-kit` to see its nine skills.

## Read more

- [The full guide](https://github.com/davamix/phase-kit#readme): how it works, how to start a project, and the review gates.
- [The changelog](https://github.com/davamix/phase-kit/blob/main/CHANGELOG.md).

## Licence

[MIT](https://github.com/davamix/phase-kit/blob/main/LICENSE). The documents the kit writes in a project belong to that project, and need no notice.
