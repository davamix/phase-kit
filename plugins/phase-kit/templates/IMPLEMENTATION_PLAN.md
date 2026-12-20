# <Project> — Implementation Plan

| | |
|---|---|
| **Status** | v0.1, draft for review |
| **Last updated** | YYYY-MM-DD |
| **Based on** | [SPECIFICATION.md](SPECIFICATION.md) vX.Y |
| **Kit** | phase-kit, contract 2 |

[SPECIFICATION.md](SPECIFICATION.md) says *what* the project does. This plan says *how* it is built: the stack, the technical decisions, the architecture and the phases of work. Each phase gets its own specification and handover documents. Like the specification, it is a living document for every release.

How to read it:

- IDs are used as in the specification, so each item can be accepted, changed or discarded on its own:
  - `D-n`: technical decisions
  - `PN`: phases, numbered across every release
  - `W-n`: pending wiring between phases
  - `SK-n`: the project's own skills
  - `PQ-n`: open questions about the plan
- Requirement IDs such as `XX-3` or `NF-1` refer to the specification.

---

## Contents

1. [Tech stack](#1-tech-stack)
2. [Architecture](#2-architecture)
3. [Security and privacy](#3-security-and-privacy)
4. [Testing strategy](#4-testing-strategy)
5. [Phases](#5-phases)
6. [Working method](#6-working-method)
7. [Skills and context](#7-skills-and-context)
8. [Open questions](#8-open-questions)
9. [Change log](#9-change-log)

---

## 1. Tech stack

| Area | Choice |
|---|---|
| Language | |
| UI | |
| Build | |
| Platform versions | |
| Modules | |
| Storage | |
| Tests | |
| CI | |

### 1.1 Technical decisions

| ID | Decision | Reason |
|---|---|---|
| D-1 | A decision that shapes the code, stated so it can be accepted on its own. | Why, the alternatives considered, and the requirement IDs it serves. |

## 2. Architecture

### 2.1 Modules and packages

The modules, and the packages each one holds. Keep the rules that carry most of the risk in code that tests can run quickly, away from the platform.

### 2.2 Components

The main components, what each one does, and how they talk to each other. Further subsections (§2.3, …) explain the flows and data that several phases must agree on.

## 3. Security and privacy

What data the project handles, where it is stored, logged, shown or sent. The permissions it may declare, the network access it may use, and the kinds of dependencies it accepts. Anything outside this section needs a plan change first.

## 4. Testing strategy

What each kind of test covers and where it runs: unit tests, integration and UI tests, device or manual checks (and which device counts for what), CI. New tests that pass at once are shown able to fail with deliberate bugs.

## 5. Phases

### 5.1 Overview

Every phase of every release, in one table. A release adds its phases at the end, numbered on from the last one.

| Phase | Name | Folder | Release | Depends on | Status |
|---|---|---|---|---|---|
| P1 | Project foundation | `docs/phases/P1-foundation/` | 1.0 | — | Planned |

```mermaid
flowchart LR
    P1["P1 Foundation"] --> P2["P2 ..."]
```

**Running phases in parallel:** which phases can run at the same time, the critical path, and the riskiest phase, which should start as soon as it can.

**Rules that make parallel work safe:**

- **Ownership.** Each phase owns the packages and files its SPEC lists. Shared files (the build's files, the configuration, the program's entry point, the README, …) are created in P1 with a place for each later phase, which then fills in only its own.
- **Interfaces and fakes.** Phases code against interfaces from earlier phases, with fakes while the real implementation isn't merged.
- **Pending wiring.** A connection left for later goes into §5.4.
- **Branches.** Each phase works on its own branch, in its own git worktree when phases run in parallel.

### 5.2 Phase details

The summaries below are the source for each phase's own SPEC.md, which expands them.

#### P1 — Project foundation

- **Goal:** an empty but complete skeleton that builds, tests and runs on the target, with CI.
- **Covers:** requirement IDs.
- **Scope:** what it builds, as a short list.
- **Done when:** the checks that prove it.

### 5.3 Requirement coverage

Every requirement in the specification is assigned to at least one phase.

| Requirements | Phases |
|---|---|
| `XX-1`–`XX-3` | P2 (rules), P4 (UI) |

### 5.4 Pending wiring

Connections between phases left for later. `phase-close` adds each phase's items and marks those it completes; `phase-docs` gives a phase the items that are for it.

| ID | From | For | What | Status |
|---|---|---|---|---|

## 6. Working method

This project follows [phase-kit](https://github.com/davamix/phase-kit), contract 2: its CONTRACT.md defines the phase documents, the phase lifecycle, the git workflow, the review gates, the pending-wiring register and releases. CLAUDE.md sets which review gates are on.

### 6.1 Project rules

What this project adds to the kit's working method, each with its reason: which device a check counts on, a branch or release rule, a check every phase runs. "None." if nothing.

## 7. Skills and context

CLAUDE.md, loaded in every session, holds what every session needs. The kit's skills run the process. The project's own skills, in `.claude/skills/`, hold the procedures later phases repeat and the knowledge one kind of task needs; `phase-close` proposes them after each phase.

| ID | Skill | What it does | Status |
|---|---|---|---|

## 8. Open questions

| # | Question | Draft assumption |
|---|---|---|

### 8.1 Answered questions

| # | Question | Decision |
|---|---|---|

## 9. Change log

Newest first.

| Version | Date | Changes |
|---|---|---|
| 0.1 | YYYY-MM-DD | First draft, based on specification vX.Y. |
