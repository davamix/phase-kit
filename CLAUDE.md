# phase-kit: guide for Claude Code

This repository is a Claude Code plugin marketplace holding one plugin, `plugins/phase-kit/`: a phased, spec-driven way to build projects with Claude. README.md says what it does and how it is used.

## Layout

- `plugins/phase-kit/CONTRACT.md`: the single source of the documents' structure, IDs, statuses, review gates, git rules and where lessons go. Its fenced `headings`, `header`, `columns` and `gates` blocks are read by `check_docs.py`.
- `plugins/phase-kit/templates/`: the project documents. `PROJECT_CLAUDE.md` is the template of a project's CLAUDE.md; it isn't named CLAUDE.md, so Claude Code doesn't load it as instructions here.
- `plugins/phase-kit/skills/<name>/SKILL.md`: the kit's skills, invoked in projects as `phase-kit:<name>`.
- `plugins/phase-kit/scripts/`: `check_docs.py`, `deliberate_bugs.py` (Python 3.9+, standard library only) and `wait_ci.sh`.

## Rules

- **Keep the contract, templates, skills and checker in step.** A change to a section, an ID, a status or a gate changes CONTRACT.md first, then the templates, the skills that cite it and `check_docs.py`.
- **The contract version** (top of CONTRACT.md) changes only when existing projects' documents would have to change to keep working with the skills. The plugin's version in `plugin.json` follows semantic versioning; record each release in CHANGELOG.md and tag it `vX.Y.Z`.
- **Skills cite their files with `${CLAUDE_PLUGIN_ROOT}`,** which Claude Code substitutes when it loads a skill. CONTRACT.md and the templates are read as plain files, so they don't use it.
- **No `$` followed by a digit in a SKILL.md:** a skill's text has its positional parameters replaced with the words it was invoked with. Shell code that needs them goes in `scripts/`.
- **Windows first:** the kit's main user works on Windows with Git Bash. Scripts run as `python -I` there and `python3 -I` elsewhere; paths from `${CLAUDE_PLUGIN_ROOT}` use forward slashes there.
- **Plain, short sentences,** British spelling, as in the documents the kit produces.

## Checks

Run all three before committing:

```bash
python3 -I plugins/phase-kit/scripts/check_docs.py --templates
claude plugin validate .
claude plugin validate ./plugins/phase-kit
```

Then grep the skills for positional parameters: `grep -n '\$[0-9]' plugins/phase-kit/skills/*/SKILL.md` must print nothing.
