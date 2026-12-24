---
name: doc-review
description: Apply a review round to a phase-kit project's specification (docs/SPECIFICATION.md) or implementation plan (docs/IMPLEMENTATION_PLAN.md). It handles answered questions, accepted, changed and discarded proposals and new requirements, keeps the rest of the document consistent, raises the version with a change-log entry, then commits and pushes to main. Also lists and reviews what was assumed while a review gate was off. Use when, in a phase-kit project (its CLAUDE.md names phase-kit and its contract), the user answers open questions (Q1, PQ-2, …), accepts or rejects proposals, asks for a change to the specification or the plan, or asks to review the assumptions.
---

# Apply a review to the specification or the plan

**In a phase-kit project only:** first, look in the project's CLAUDE.md for the line that starts with `- **Kit:** phase-kit`, in "Process" ([CONTRACT.md](${CLAUDE_PLUGIN_ROOT}/CONTRACT.md)'s introduction). If there is no such line, or no CLAUDE.md, stop here, whatever the rest of this skill says: run nothing else, and change nothing. Say that this project isn't built with phase-kit, so this skill doesn't apply. If the folder is new, with no project in it yet, offer `project-init`, which starts one.

Input: the user's answers, usually in the conversation ("Q1: yes. Q4: move them. TR-5: discard it. Add …"). Answers about `Qn` or requirement IDs are for the specification; answers about `PQ-n`, `D-n`, `W-n`, phases or skills are for the plan. A phase's SPEC.md is reviewed with the `phase-docs` skill instead.

The IDs, their sources and the gates are in [CONTRACT.md](${CLAUDE_PLUGIN_ROOT}/CONTRACT.md) §3 and §5. Check CLAUDE.md's Process line first. If the project follows an older contract than CONTRACT.md's, stop: offer to move it as CONTRACT.md §12 says, and move it only with the user's go-ahead. If it follows a newer one, stop and say the kit needs updating.

## Steps

1. **Read the document as it is now:** its header (version and status), its open questions, and the sections the answers touch.
2. **Apply each answer:**
   - **A question answered:** remove it from the open questions, and add it to the answered table (specification §9.1, plan §8.1) as `| Qn | <short topic> | <the decision, naming the IDs it affects> |`. It keeps its number. When the answer isn't the draft assumption, rewrite what rested on that assumption: a requirement that now says what the user decided has Source `Requested`.
   - **A proposal accepted as written,** or left to your recommendation: set its Source to `Agreed`.
   - **A proposal accepted with changes:** rewrite it, and set its Source to `Agreed`.
   - **A proposal discarded:** remove its row and add it to specification §9.2 as `| ID | <the proposal> | <the reason> |`. If the user still wants it some day, add it to §10 too.
   - **A draft assumption confirmed:** the `Proposed` requirements that rest on it become `Agreed`; a `Requested` one stays so.
   - **A behaviour in an answer that no requirement has:** something that the user, or a test, could see in what the project delivers, its documentation included. Make it a requirement with the next free ID in its group: its Source is `Agreed` when it comes from the draft assumption that the user confirmed, and `Requested` when it comes from their own words. Or add it to a requirement that it completes, if that one has the same Source. The report names it, with its text: the user agreed the answer, and hasn't seen this wording. Otherwise no phase builds or tests it. How something is built isn't a behaviour: that stays a decision of the plan.
     - **A question of the plan** can hold one too. The specification gets it first, in a version and a commit of its own, and then the plan, based on that version (CONTRACT.md §1).
   - **A new requirement from the user:** the next free ID in its group, Source `Requested`. If you add a number to it, `Proposed` (CONTRACT.md §3), and the report says so.
   - **A change to a requirement already released, for a release not planned yet,** one that specification §2 has no part for, even when the user names it ("from 1.1 on, …"): don't rewrite the requirement, and give §2 no part for that release. Add a line to specification §10 that names the requirement, and the release if the user said one: "For 1.1: `XX-4`, <what changes>." The specification goes on describing what exists, and the requirement is rewritten when that release is planned (CONTRACT.md §10).
   - **A new suggestion of yours** that the answers call for: Source `Proposed`. Say so in the report.
   - **Still unclear, or a new consequence of an answer:** a new question, numbered after the highest ever used, with the assumption the document uses meanwhile. Never settle it silently.
     - **A choice that the user keeps open on purpose** ("I don't know yet", "don't decide it for me") is such a question too (CONTRACT.md §11). Its assumption is what the documents say now, and the question says that it isn't a recommendation. The idea waits in the question: don't add it to specification §10 as well. If the user later puts it off to a later release, that answer moves it there.
     - **A question about what the project does, opened by a review of the plan,** goes into the specification: §8, as the next `Qn` with its draft assumption, in a version and a commit of its own, before the plan's. With the `spec` gate on, the specification becomes `draft for review` (step 4). The plan uses the assumption meanwhile, and names the question where it does.
3. **Make the rest of the document agree** with each change.
   - **In both documents, whichever the review is for:** search for the ID of each question it answered. A link to it now leads to the answered questions. Text that still calls what it decided "proposed", "open" or "assumed for now" says what was decided.
   - **In the specification:** the glossary and structure (§4.1, §4.2), the rules (§4.3), the worked example (§4.4), the scope (§2), the interface (§6), the non-functional requirements (§7), the future ideas (§10), and every place that mentions a changed or discarded ID: search for it.
     - **The worked example's data** is invented, so it can change. When an answer moves a limit that the example shows, change the data so that it still shows the limit from both sides, and work its numbers out again, everywhere they appear.
   - **In the plan:** search all of it for each ID that an answer touches, the questions, decisions and requirements alike, and for what the answer changes where no ID is named: the stack and the decisions (§1), the architecture (§2), security (§3), testing (§4), the phase summaries (§5.2), the coverage (§5.3), the register (§5.4) and the project rules (§6.1).
4. **Version and change log:**
   - Raise the minor version: v0.1 → v0.2, v0.9 → v0.10. The versions are the document's own and keep counting across releases.
   - Set "Last updated" to today.
   - Add a change-log row, at the top, or at the end in a log that has its oldest version first. It names what the round decided, by ID: "First review: Q1–Q6 answered. TR-5 discarded. Added TR-14. New questions Q19 and Q20." For a release after the first, name the release ("For 1.1: …").
   - **Planning a release** (CONTRACT.md §10): its new requirements also go under that release in specification §2, and the ideas they come from leave §10. An idea that names a requirement rewrites it, under its own ID, and §2 lists it as changed. An assumption that waits in §10 is reviewed now.
   - The plan's header names the specification version it is based on: update it when the plan changes in the same round.
   - **Status:** with no open question and no `Proposed` item left, `vX.Y, agreed`; with items taken as `Assumed`, `vX.Y, agreed with assumptions`; otherwise `vX.Y, draft for review`.
5. **Flow down.** Once the plan or phase documents exist, list what the change affects below it: in the plan, all that the search of step 3 finds there, and the phase that covers a new requirement; a phase SPEC.md (which quotes requirement text and must quote the new version); code already merged. Change those only if the user agrees, in this session or as a task for a phase.
   - **The SPEC of a `Done` phase** keeps its text and its version, whatever the review changes: it says what was built (CONTRACT.md §10).
   - **The handovers' "For later phases"** don't wait for that answer (CONTRACT.md §9). Search that section of every handover on `main` for the IDs that the review touches, and for rows that call something assumed, or waiting for a review that has now happened. When the review moves work from one phase to another, such as a release and its acceptance record, also read every row whose For names the phase that loses the work: its IDs needn't be among those the review touches. Correct each row that is out of date, move it to the phase that takes the work, or remove it when nothing of it holds, in the review's commit. A phase in progress has its handover on its own branch, where another session may be working: leave it, and name the row in the report.
6. **Check the documents:** `<python> -I "${CLAUDE_PLUGIN_ROOT}/scripts/check_docs.py"` from the repository's root, with Python's command from CLAUDE.md's Environment. Fix every error.
7. **Commit and push to `main`,** with the message `Specification v0.N: <summary>` or `Plan v0.N: <summary>`. If this working copy is on a phase branch, don't switch it: commit from a worktree on `origin/main` (`git worktree add --detach ../<repo>-docs origin/main`), and remove it afterwards.
8. **Report and go on:** the new version, what changed by ID, the requirements added for a behaviour that had none, any new proposals of yours, the handover rows corrected, and the questions still open, each with its draft assumption. Then, by the gates in CLAUDE.md:
   - **Questions or proposals still open in either document, and that document's gate on** (`spec` or `plan`): stop for the next round. So a plan that is agreed doesn't start `phase-docs` while the specification has an open question.
   - **Specification agreed, no plan yet:** with the `plan` gate on, say that `plan-draft` comes next; with it off, carry on with `plan-draft`.
   - **Plan agreed:** say that `phase-docs` writes P1's documents next, or for a later release, its first phase's; with the `phase-spec` gate off, carry on with it.

## Rounds with a gate off

When the `spec` or `plan` gate is off, or the user says "take your assumptions", apply the round as if the user had answered every open question with its draft assumption and accepted every proposal as written, with these marks:

- an answered question's decision starts with `Assumed:`;
- an accepted proposal's Source is `Assumed`, not `Agreed`, and so is a requirement added for a behaviour that had none: nobody has confirmed it;
- in the plan, each decision `D-n` in §1.1 that the user hasn't reviewed starts with `Assumed:` too (CONTRACT.md §5): after the plan's first draft, all of them;
- the change-log row says "Gate off: Q3–Q7 taken as their draft assumptions; XX-4, XX-9 assumed".

## Reviewing the assumptions

When the user asks what was assumed, or to review it: run `<python> -I "${CLAUDE_PLUGIN_ROOT}/scripts/check_docs.py" --list-assumed`. It lists every `Assumed` requirement, answer and decision, and every handover decision marked `To review`, in every document. Show them grouped by document, then apply the user's answers as an ordinary round: a confirmed item becomes `Agreed` (its decision loses the `Assumed:` prefix); a changed one is rewritten and flows down as in step 5. A handover decision the user confirms becomes `Agreed` in its Review column, on the phase branch if the phase isn't merged.

- **In a phase SPEC,** a confirmed assumption loses its `Assumed:`, in §4.5 and §9.1, and any other words there that say it waits for a review, with no new version. A behaviour that it holds stays there: its phase builds and tests it. So does one that the user wants otherwise in a later release: its text stays, since it says what was built, and the change waits in specification §10 (step 2).
- **Left for a later release's planning** ("decide that when we plan 1.1"): the item stays `Assumed`, with a line in specification §10 that names it, and the document's status stays `agreed with assumptions`.
- **The commits:** the specification's and the plan's, each with its new version (step 7), then the phases' documents in one, with the handover rows corrected: `Assumptions reviewed: <what was decided>`.
