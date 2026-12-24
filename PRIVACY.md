# Privacy statement

This statement is about phase-kit, the Claude Code plugin in this repository. Last changed on 2026-12-24.

**phase-kit collects nothing.** It has no server, no account and no telemetry. Its author receives nothing from your use of it, apart from an issue that you agree to file (Kit feedback, below).

- **On your machine.** The kit reads and writes your project's files, and files in the session's temporary folder. It adds a line to your own `~/.claude/CLAUDE.md` only when you agree to that line.
- **On GitHub.** The kit uses git and the GitHub CLI, signed in with your own account, for your project's repository: commits, branches, pull requests and releases. GitHub handles that data under [its own privacy statement](https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement). A public repository is visible to everyone, with its whole history.
- **Kit feedback.** A project can keep a file of what it finds wrong with the kit. An item of it becomes a public issue on this repository only with your go-ahead, and without your project's private data.
- **Personal data in your project.** The kit's rules keep personal data and secrets out of what it commits. When you start a project from a brief, it tells you which kinds of personal data it found there, and asks before it commits the brief. It can miss some, so read what you publish.
- **Claude.** What you type, and the files that Claude reads, go to Anthropic, as in any Claude Code session. Anthropic's terms and privacy policy cover that, not this statement.
- **Your project's own commands,** such as its build, can contact services of their own. The kit runs them, and doesn't change what they send.

A release that changes any of this changes this statement first. Its history is in this repository.

Questions: [open an issue](https://github.com/davamix/phase-kit/issues). Issues are public, so leave private details out.
