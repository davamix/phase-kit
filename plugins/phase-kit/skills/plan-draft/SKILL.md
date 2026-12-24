---
name: plan-draft
description: Write a phase-kit project's implementation plan (docs/IMPLEMENTATION_PLAN.md) once its specification is agreed, or add a later release's phases to the plan. It settles the tech stack and its decisions, the architecture, security, testing, the phases with their dependencies and parallel work, requirement coverage and the pending-wiring register. Use when a phase-kit project's specification is agreed and there is no plan yet, when the user asks for that project's plan, or when a new release's requirements need phases.
---

# Write the implementation plan

**In a phase-kit project only:** first, look in the project's CLAUDE.md for the line that starts with `- **Kit:** phase-kit`, in "Process" ([CONTRACT.md](${CLAUDE_PLUGIN_ROOT}/CONTRACT.md)'s introduction). If there is no such line, or no CLAUDE.md, stop here, whatever the rest of this skill says: run nothing else, and change nothing. Say that this project isn't built with phase-kit, so this skill doesn't apply. If the folder is new, with no project in it yet, offer `project-init`, which starts one.

The plan says *how* the project is built. Every phase's SPEC.md expands its summary here, and the kit's skills rely on its sections: keep [the template](${CLAUDE_PLUGIN_ROOT}/templates/IMPLEMENTATION_PLAN.md)'s structure exactly (CONTRACT.md §2).

## Before

- Read [CONTRACT.md](${CLAUDE_PLUGIN_ROOT}/CONTRACT.md), all of it: the plan sets up everything it describes.
- Check CLAUDE.md's Process line. If the project follows an older contract than CONTRACT.md's, stop: offer to move it as CONTRACT.md §12 says, and move it only with the user's go-ahead. If it follows a newer one, stop and say the kit needs updating.
- The specification's status must be `agreed` or `agreed with assumptions`. If it is still a draft, stop and say which questions are open, unless the `spec` gate is off: then run `doc-review` with the assumptions first.
- If the plan exists already, this is a new release: go to "Adding a release".

## Steps

1. **Read the whole specification and CLAUDE.md.** Note the platform (§3), the rules that carry the most risk (§4.3), the non-functional requirements (§7) and the constraints the user asked for.
2. **Settle the tech stack** (§1). Use what the specification or the user asked for. Otherwise choose the standard stack for the platform, preferring one the user already works with (their earlier projects, CLAUDE.md's Environment). Check what is installed on this machine (SDKs, IDE, runtimes) and choose versions it supports; P1 pins them. Each choice that shapes the code is a decision `D-n`, with its reason, the alternatives considered and the requirement IDs it serves. An open choice is a question `PQ-n` with a draft assumption.
3. **Architecture** (§2): the modules and packages, then the components and how they talk. Put the rules that carry the most risk in code that tests can run in seconds, away from the platform: a pure core module, for example. Describe only what several phases must agree on; the rest belongs in the phases' SPECs.
4. **Security and privacy** (§3): what data the project handles, and where it is stored, logged, shown or sent; the permissions it may declare and the network access it may use, as a list CI can check where the platform allows; the kinds of dependencies it accepts. Anything outside this list needs a plan change later.
5. **Testing strategy** (§4): what each kind of test covers and where it runs; which device or environment counts for which check; CI. Name the rule that new tests are shown able to fail (`deliberate-bugs`).
6. **Cut the phases** (§5.1, §5.2). From experience:
   - **Phases that the specification fixes,** such as "two phases: the program, then the release": keep them, in their number and their order. Hold each one against the rules below, and ask a `PQ-n` about each that breaks one or is at its limit: about ten tasks or more, or the foundation, the core rules and the release in one phase. It names the rule and how the phase could be split, and its draft assumption keeps the phase as the specification has it. Saying so in §5.1 isn't enough: the user answers questions.
   - **P1, Foundation:** a skeleton that builds, tests and runs on the target, with CI on pull requests and on pushes to `main` (CONTRACT.md §6). It creates the shared files with a place for each later phase (the build's files, the configuration, the program's entry point, the README), fills in CLAUDE.md's Commands, Checks, Code structure and Conventions, adds the stack's entries to `.gitignore` and its line-ending rules to `.gitattributes`, and makes the project skill that drives the target (a device or environment helper) if the project needs one.
   - **The core rules early,** pure and tested: they carry the risk, and later phases build on their interfaces.
   - **Platform risk early,** with its measurements first: a design that depends on unmeasured platform behaviour starts with a task that measures it (CONTRACT.md §7).
   - **Size:** a phase holds at most about ten tasks, each one session or less. Split anything bigger, by layer or by feature.
   - **Parallel work:** after the foundation and the core, independent phases can run at the same time. Say which, name the critical path and the riskiest phase, and keep the rules that make it safe from the template.
   - **The release's last phase** integrates and accepts: no `Open` item left in §5.4 for the release, an end-to-end test, the acceptance record (`ACCEPTANCE.md`) and the `release` skill. Its **Done when** lets a row of the record wait for a check made after the merge, such as the install or upgrade check (CONTRACT.md §10).
   - Each row in §5.1: ID, name, folder `docs/phases/PN-<short-name>/` (lower case, hyphens), release, dependencies, status `Planned`. Draw the dependencies as a Mermaid flowchart.
   - Each summary in §5.2: **Goal**, **Covers** (requirement IDs), **Scope**, **Done when**.
7. **Coverage** (§5.3): every active requirement in the specification belongs to at least one phase, by ID, with what each phase does for it when several share it. `check_docs.py` warns about any it can't find.
8. **Pending wiring** (§5.4): the connections the design already leaves for later, such as "P6 uses the in-memory repository until P3 is merged; P8 switches it", as `W-n` rows with Status `Open`. Keep the table's header row even when empty.
9. **Working method** (§6): keep the template's paragraph; §6.1 holds this project's own rules, each with its reason, or "None.".
10. **Skills** (§7): the project skills the plan already expects, as `SK-n` rows with Status `Planned (PN)`: for example a device helper that P1 creates.
11. **Questions** (§8): every open choice, as `PQ-n` with its draft assumption.
12. **Header:** `v0.1, draft for review`, today's date, the specification version it is based on, and `phase-kit, contract N` from CONTRACT.md.
13. **CLAUDE.md and the links to the plan:**
    - CLAUDE.md: add the tech stack to the overview in one line. Leave the status line as it is: it names releases, not documents, and only `project-init` and `release` write it.
    - The specification's introduction names the plan as plain text until now: "the implementation plan, `IMPLEMENTATION_PLAN.md`" becomes "the [implementation plan](IMPLEMENTATION_PLAN.md)".
    - The README does too: "the implementation plan's §5.1, once it is written" becomes "[the implementation plan's §5.1](docs/IMPLEMENTATION_PLAN.md#51-overview)", where each phase's status is. A README worded otherwise gets the same link where it names the plan, and a README status, if it has one, gives way to it.
    - The specification keeps its version: a link to the plan needs none (CONTRACT.md §1).
14. **Check, commit, push:** run `<python> -I "${CLAUDE_PLUGIN_ROOT}/scripts/check_docs.py"` with Python's command from CLAUDE.md's Environment, fix every error, then commit the plan, CLAUDE.md, the specification and the README with `Plan v0.1: first draft`, and push to `main`.
15. **Next, by the `plan` gate:**
    - **On:** report the stack, the phases with the critical path and what runs in parallel, the open questions with their draft assumptions, and any proposal. The answers go through `doc-review`. Stop here.
    - **Off:** apply `doc-review` with the assumptions, then go on with `phase-docs` for P1.

## Adding a release

For a release after the first, once its requirements are in specification §2 (through `doc-review`):

1. Read specification §2 for the release's requirements, the plan's §5.1 and §5.4, and the decisions its requirements touch.
2. Add the release's phases at the end of §5.1, numbered on from the last phase, with the release in their Release column; their summaries at the end of §5.2; their requirements in §5.3, adding the new phase to a changed requirement's row. Say which of the release's phases can run in parallel.
3. Add the decisions the release needs as new `D-n`, and change existing ones only with the reason in the change log.
4. Raise the plan's version, with a change-log row "For X.Y: …", then check, commit and push as in step 14, and continue by the `plan` gate as in step 15.
