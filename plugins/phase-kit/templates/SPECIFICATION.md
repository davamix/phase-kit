# <Project> — Specification

| | |
|---|---|
| **Status** | v0.1, draft for review |
| **Last updated** | YYYY-MM-DD |
| **Releases** | None yet |

This document describes *what* <project> does. Once it is agreed, it is the base for the implementation plan, `IMPLEMENTATION_PLAN.md`.

It is a living document: one specification for every release, not a copy per release. [§2](#2-scope) says what each release holds, and [§10](#10-future-ideas) holds the ideas no release has taken yet. Its version numbers are its own, not the project's; a release's tag keeps it as it was then.

How to read it:

- Every requirement has an ID (`XX-1`, `NF-3`, …) so that the plan and later discussions can refer to it. IDs are never reused. Discarded proposals keep their ID and are listed in [§9.2](#92-discarded-proposals).
- The **Source** column says who decided what a requirement says, its numbers included:
  - **Requested**: asked for in the brief or in a review.
  - **Agreed**: a proposal accepted in review, or a choice left to Claude's recommendation.
  - **Proposed**: a suggestion waiting for review, such as a number that Claude added to "quick".
  - **Assumed**: a proposal accepted without review, while the `spec` review gate was off.
- Unresolved points are listed in [§8](#8-open-questions), each with the assumption this version makes for now.
- The project's own terms are defined in [§4.1](#41-glossary).

---

## Contents

1. [Purpose](#1-purpose)
2. [Scope](#2-scope)
3. [Target platform](#3-target-platform)
4. [Concepts](#4-concepts)
5. [Functional requirements](#5-functional-requirements)
6. [User interface](#6-user-interface)
7. [Non-functional requirements](#7-non-functional-requirements)
8. [Open questions](#8-open-questions)
9. [Decisions](#9-decisions)
10. [Future ideas](#10-future-ideas)
11. [Change log](#11-change-log)

---

## 1. Purpose

What the project is, who it is for and what it does for them, in a few short paragraphs. Include a concrete example of its use. Say what it deliberately isn't.

## 2. Scope

What each release holds. A later release lists the requirements it adds or changes, by ID.

### In 1.0

- The main capabilities of the first release, one line each.

### Out of scope

Until a release plans it here:

- What the project won't do, so nobody builds it by accident.

## 3. Target platform

Where it runs: the devices or environments, their OS and versions, screen or form factor, and any hardware it relies on. When a fact was read from the device itself, say how and when. Facts not known yet are questions in §8.

## 4. Concepts

### 4.1 Glossary

| Term | Meaning |
|---|---|
| **Term** | What it means in this project. Later sections use these words exactly. |

### 4.2 Structure

How the concepts fit together: the data the user works with, as a tree or a short list.

```
Thing
├── field
└── parts (at least 1)
    └── field
```

### 4.3 Rules

The rules that decide the project's behaviour, numbered, each precise enough to test: calculations, states and how they change, ordering, limits. "None." if the project has no such rules.

### 4.4 Example

One worked example with invented data, using the rules above, with its numbers worked out. Tests and documentation reuse it, and a public repository shows only this data.

## 5. Functional requirements

Requirements are grouped by area. Each area has its own ID prefix:

| Prefix | Area |
|---|---|
| `XX` | §5.1 <Area> |

### 5.1 <Area>

| ID | Requirement | Source |
|---|---|---|
| XX-1 | One behaviour, testable, in the present tense. | Requested |

## 6. User interface

The screens, or for a project without screens, the commands, API or files the user works with: each one's purpose and main actions, with a rough sketch where layout matters. UI text quoted here is fixed wording; elsewhere it is a suggestion. In a project without screens, rename the table's first column, such as to Command or File.

| Screen | Purpose | Main actions |
|---|---|---|
| | | |

## 7. Non-functional requirements

| ID | Requirement | Source |
|---|---|---|
| NF-1 | Quality, privacy, performance, compatibility, accessibility, language or distribution requirement, with numbers. | Requested |

## 8. Open questions

Each question lists the assumption this version uses until it is answered. Questions are numbered on from the highest number ever used.

| # | Question | Draft assumption |
|---|---|---|

## 9. Decisions

### 9.1 Answered questions

| # | Question | Decision |
|---|---|---|

### 9.2 Discarded proposals

| ID | Proposal | Reason |
|---|---|---|

## 10. Future ideas

The backlog: ideas no release plans yet, listed so they are not lost. What waits for a release's planning is here too, each line naming its ID: a change to a requirement already released, or an assumption still to review. An idea picked for a release goes into that release's part of §2, as requirements with new IDs or as a change to the one it names, and leaves this list.

- 

## 11. Change log

Newest first.

| Version | Date | Changes |
|---|---|---|
| 0.1 | YYYY-MM-DD | First draft, from the brief. |
