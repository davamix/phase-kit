# phase-kit

A Claude Code plugin for building a project with Claude in reviewed phases. You write a brief. Claude turns it into a specification, then an implementation plan cut into phases. Each phase gets its own self-contained SPEC and a HANDOVER that any new session can pick up from. Review gates decide where Claude stops for you: at every step, or only where you choose. The kit's skills run the whole cycle, from the first brief to the release.

It comes from two apps built this way, [workout-timer](https://github.com/davamix/workout-timer) and [pills-reminder](https://github.com/davamix/pills-reminder). Their documents, skills and lessons are generalised here, so that every new project starts where the last one ended. The first project built with the kit is [exam-practice-simulator](https://github.com/davamix/exam-practice-simulator), a web app: its `docs/` folder shows what a project looks like from its specification to its release.

## How it works

```mermaid
flowchart LR
    B[Brief] -->|project-init| S[Specification]
    S -->|doc-review| S
    S -->|plan-draft| P[Plan]
    P -->|doc-review| P
    P -->|phase-docs| PS[Phase SPEC + HANDOVER]
    PS -->|phase-start| W[Work, task by task]
    W -->|handover| PR[Pull request]
    PR -->|phase-close| P
    PR -->|release, after the last phase| R[Published release]
    R -->|phase-close| P
```

- **The specification** (`docs/SPECIFICATION.md`) says *what* the project does, with an ID per requirement. **The plan** (`docs/IMPLEMENTATION_PLAN.md`) says *how*: the stack, the decisions, the architecture and the phases, with which can run in parallel. Both are living documents for every release.
- **Each phase** has a folder, `docs/phases/PN-<name>/`. Its `SPEC.md` quotes everything the phase needs, so a session reads only that phase's two documents and CLAUDE.md. Its `HANDOVER.md` tracks progress and starts with a prompt you paste into a new session to start or continue the phase.
- **One phase, one branch, one pull request.** Document versions and status changes go straight to `main`, where phases built in parallel see each other's at once.
- **After each phase,** `phase-close` reviews what the phase taught and turns it into project skills, CLAUDE.md lines or feedback for this kit. What a later phase needs to know stays in the handover, under "For later phases", and goes into that phase's SPEC when it is written.

[CONTRACT.md](plugins/phase-kit/CONTRACT.md) defines all of it in one place: the documents and their sections, the IDs, the statuses, the review gates, the git rules, the pending-wiring register and where lessons go.

## Install

**What it needs:**

- **git,** installed on your machine.
- **A GitHub account,** with the GitHub CLI (`gh`) installed and signed in. Pull requests, CI and releases are made there. Each project needs its own repository on GitHub, public or private, before its first phase starts: its specification and plan can be written before that.
- **Python 3.9 or later,** for the kit's scripts. They are tested on Windows, from Git Bash and from PowerShell, and on Linux.

Other version control systems and code hosts aren't supported yet.

**Install it.** The repository is a plugin marketplace. Installing the kit takes two steps: add the marketplace, then install the plugin from it. In Claude Code, in VS Code or the terminal:

```text
/plugin marketplace add davamix/phase-kit
/plugin install phase-kit@phase-kit
```

From Claude Code 2.1.275 on, one line does both: `/plugin install phase-kit --marketplace davamix/phase-kit`.

In VS Code you can also type `/plugins`, add `davamix/phase-kit` on the **Marketplaces** tab, then install **phase-kit** from the **Plugins** tab. Choose a scope:

- **Install for you**: in every project on this machine. In one that isn't built with the kit, its skills stop and change nothing. Projects that have their own copies of these skills should turn it off for themselves: `claude plugin disable phase-kit@phase-kit --scope local` in each.
- **Install for this project**: recorded in the project's `.claude/settings.json`, so the repository says it uses the kit.

To stay on one version, add the marketplace with a tag: `/plugin marketplace add davamix/phase-kit#v0.4.0`.

**Check it.** Adding the marketplace doesn't install the kit: install **phase-kit** from it too. Then start a new session, type `/phase-kit`, and see the kit's skills listed, such as `/phase-kit:project-init`. In VS Code, if none is listed, restart VS Code.

**Update it.** In VS Code, type `/plugins`, refresh the **phase-kit** marketplace, then update the plugin. In the terminal, run `claude plugin marketplace update phase-kit`, then `claude plugin update phase-kit@phase-kit`. Then start a new session. A project on an older contract is offered the move ([Versions](#versions)).

**What it runs, writes and sends** on your machine and to GitHub is in [the plugin's README](plugins/phase-kit/README.md#what-it-runs-writes-and-sends).

## Start a project

1. Create an empty folder or repository, and open it in Claude Code.
2. Write a brief: paste it in the chat, or save it as `BRIEF.md` from [the brief template](plugins/phase-kit/templates/BRIEF.md). A few paragraphs are enough: what it is, who uses it and where, what the first release must have, and any constraints. A brief saved as `BRIEF.md` stays out of a public project's repository; a private project keeps it only if you say so, once Claude has told you what personal data it holds.
3. Ask: *"Start a new project with phase-kit from BRIEF.md"*, or run `/phase-kit:project-init`.

Claude asks what the brief leaves open, in one round: where the repository lives, which review gates you want, whether to keep a kit feedback file, and what most changes the scope. Then it writes specification v0.1, CLAUDE.md, a README and a `.gitattributes`, and lists the open questions. Answer them in one message, for example *"Q1: yes. Q3: 10 minutes. XX-7: discard."*. From there:

| When | Say, or run | Skill |
|---|---|---|
| You answer questions or change the specification or the plan | "Q2: yes, …" | `doc-review` |
| The specification is agreed | "Write the plan" | `plan-draft` |
| The plan is agreed, or a phase can start | "Write P1's documents" | `phase-docs` |
| A session begins on a phase | paste the handover's prompt, or "Start P1" | `phase-start` |
| A session ends | "Hand over" | `handover` |
| A phase's pull request is merged | "PR is merged, close P1" | `phase-close` |
| The pull request of a release's last phase is merged | "Release 1.0.0", then "close P4" | `release`, then `phase-close` |
| New tests passed on their first run | "Show the tests can fail" | `deliberate-bugs` |
| You want to see what was assumed with gates off | "What did you assume?" | `doc-review` |

## Review gates

CLAUDE.md's Process section holds one line, `- **Review gates:** …`. It is `all` by default. Turn gates off to let Claude go further on its own:

| Gate | Claude stops for you… |
|---|---|
| `spec` | after each specification version with open questions or proposals |
| `plan` | before writing the plan, and after each plan version with open questions or proposals |
| `phase-spec` | before writing each phase's documents, and after a phase SPEC is written, or changed before its phase starts, until you agree it |
| `deviation` | once a phase is in progress, when the work, or another phase's close, contradicts its SPEC, the plan or the specification, before changing course |
| `pr` | at each pull request: you merge it, which also agrees the decisions it lists |
| `skills` | at each skills review after a phase |

With a gate off, Claude takes its draft assumption or the smallest change, marks it `Assumed` or `To review`, and carries on. `doc-review` lists everything assumed so you can review it later. [CONTRACT.md](plugins/phase-kit/CONTRACT.md) §5 says what each gate does, on and off.

Some things always stop, whatever the gates: tagging or publishing a release, anything that can't be undone, dropping a requirement, security or privacy changes, spending money, and filing kit feedback. A manual check that is yours also waits for you: each phase's SPEC says who makes each check, and when. Examples:

- `- **Review gates:** all`: review every step, phase by phase.
- `- **Review gates:** spec, plan, pr`: agree the specification and the plan, then review only each phase's pull request.
- `- **Review gates:** none`: end to end. One session per phase still works best for a long plan.

A session's prompt can change the gates for that session only: *"gates for this session: pr"*.

## Kit feedback

A project can keep a file of what it finds wrong with the kit, `docs/PHASE_KIT_FEEDBACK.md`. It is on by default: `project-init` asks, and CLAUDE.md's Process section records your answer as `- **Kit feedback:** on` or `off`. Change that line at any time. With it on, a session adds a problem to the file as soon as it finds it, and `phase-close` offers to file the new items as issues on this repository, only with your go-ahead. With it off, nothing is written or proposed.

## Check the documents

```bash
python3 -I <kit>/scripts/check_docs.py                 # from a project's root
python3 -I <kit>/scripts/check_docs.py --list-assumed  # what was taken without review
python3 -I <kit>/scripts/check_docs.py --templates     # the kit's own templates
```

The skills run it after every document change. It checks the required headings, header rows and table columns from CONTRACT.md, the IDs, the phase folders and statuses, requirement coverage, the pending-wiring register, questions left open in a finished phase, the contract version, and CLAUDE.md's review gates, kit feedback line and budget. On Windows, use `python` rather than `python3`.

## Versions

- **The plugin** follows semantic versioning, tagged `vX.Y.Z`. The [changelog](CHANGELOG.md) says what each version changed, as do the [GitHub releases](https://github.com/davamix/phase-kit/releases) from 0.2.0 on.
- **The contract** has its own version, which changes only when the documents' structure changes in a way existing projects would need to follow. A project records it in CLAUDE.md and the plan's header, and the skills stop when it differs from the kit's. When a project is older, they offer to move it, as [CONTRACT.md](plugins/phase-kit/CONTRACT.md) §12 says, and move it only with your go-ahead.

## Developing the kit

The kit is built with itself. Its [specification](docs/SPECIFICATION.md) says what it does and where each piece belongs: the core kit, a stack kit, a project or one machine. Its [plan](docs/IMPLEMENTATION_PLAN.md#51-overview) has the phases and their status. Every problem a project finds in the kit goes into the [feedback register](docs/FEEDBACK.md), and each feedback round becomes a release.

Load it from a checkout for one session, without installing it:

```bash
claude --plugin-dir ./plugins/phase-kit
```

Run the scripts' tests from the repository's root. CI runs them on Linux and on Windows:

```bash
python3 -I -m unittest discover -s tests
```

Keep CONTRACT.md, the templates, the skills and `check_docs.py` in step: `check_docs.py --templates` must pass, and `claude plugin validate .` and `claude plugin validate ./plugins/phase-kit --profile directory --strict` too. Feedback from projects arrives from their kit feedback files, and as issues filed by `phase-close` with the user's go-ahead.

## Licence, privacy and security

- **Licence:** [MIT](LICENSE). The documents that the kit writes in your project belong to your project, and need no notice.
- **Privacy:** the kit collects nothing. [PRIVACY.md](PRIVACY.md) says what stays on your machine and what goes to GitHub.
- **Security:** [SECURITY.md](SECURITY.md) says how to report a vulnerability in private.
