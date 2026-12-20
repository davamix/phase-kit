# PN — <Phase name>: Specification

| | |
|---|---|
| **Status** | Draft v0.1 |
| **Phase** | PN, see [implementation plan §5](../../IMPLEMENTATION_PLAN.md#5-phases) |
| **Depends on** | PX, PY |
| **Branch** | `phase/pN-<name>` |
| **Handover** | [HANDOVER.md](HANDOVER.md) |

This document holds everything needed to implement the phase. Working on it shouldn't require reading the full specification or plan.

## 1. Goal

What exists at the end of this phase that didn't exist before, in two or three sentences.

## 2. Requirements covered

The text of each requirement is quoted from [SPECIFICATION.md](../../SPECIFICATION.md) (version vX.Y), so this document stands on its own.

| ID | Requirement (quoted) | What this phase does for it |
|---|---|---|
| | | |

### 2.1 Quoted from the specification and the plan

The terms, rules, example and plan decisions (`D-n`) this phase applies, quoted or summarised, each with its source.

### 2.2 From earlier phases

What earlier phases left for this one, each naming the phase it comes from:

- **Pending wiring** this phase completes, from plan §5.4 (`W-n`), or leaves for later.
- **Decisions** that change how the interfaces this phase uses behave (`PN-Dn`).
- **Pitfalls** that will affect its code or tests.

"None." for a phase with nothing to take over.

## 3. Scope

### In scope

### Out of scope

What belongs to other phases, and which phase owns it.

## 4. Design

### 4.1 Packages and files owned

The packages and files this phase creates or changes. Changes to shared files are listed one by one.

### 4.2 Interfaces and data

Public types, functions and data formats, with their signatures.

### 4.3 Behaviour

Rules, state changes, diagrams and edge cases. Level-4 headings (4.3.1, …) for each area. A measured result says how it was observed: the command or the steps, the environment and the date.

### 4.4 Dependencies

Libraries added, with their versions, and the interfaces used from other phases. The fakes used while a providing phase isn't merged.

### 4.5 Decisions made in this phase

| ID | Decision | Reason |
|---|---|---|

## 5. Security and privacy

What this phase must respect or check, with reference to plan §3: where personal or sensitive data is stored, logged or shown, and any permission or dependency it adds.

## 6. Testing

### 6.1 Automated tests

| Test | Type | Covers |
|---|---|---|
| | unit / integration / UI | requirement IDs, rules |

### 6.2 Manual checks

Each check starts with who makes it and when, then gives its steps and the expected result, naming the device or environment.

- **Who:** `Claude`, `User`, or `User and Claude`.
- **When:** `before the pull request`, or the task that makes it (`T3`); or `during the review`. In a release's last phase, also `after the merge`: the release's own checks, which `release` makes.

`handover` asks for the user's checks before the pull request, and waits for them. Those during the review go into the pull request's list for the reviewer.

- **(User, before the pull request)** <steps, device or environment, expected result>

## 7. Tasks

In order. Each task takes one working session or less. Tasks that measure what the design relies on come first.

| ID | Task |
|---|---|
| T1 | |

## 8. Done criteria

The checks that must all pass before the phase is merged. A release's last phase adds a second group, after the merge; other phases leave it out.

- [ ] All tasks done
- [ ] The checks in CLAUDE.md pass locally, and CI passes
- [ ] The manual checks pass on the devices they name
- [ ] HANDOVER.md is up to date, with every decision and the pending wiring left for later

**After the merge** (a release's last phase only; `phase-close` checks them before it marks the phase `Done`):

- [ ] `release` published the release, and checked what was published
- [ ] The install or upgrade check in CLAUDE.md's Release section passes

## 9. Open questions

A question that a measurement will answer names the task that makes it ("T1 measures it"), and stays here until then, even once its draft assumption is agreed.

| # | Question | Draft assumption |
|---|---|---|

### 9.1 Answered questions

| # | Question | Decision |
|---|---|---|

## 10. Change log

Newest first.

| Version | Date | Changes |
|---|---|---|
| 0.1 | YYYY-MM-DD | First draft |
