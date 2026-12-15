---
name: doc-review
description: Apply a review round to a phase-kit project's specification (docs/SPECIFICATION.md) or implementation plan (docs/IMPLEMENTATION_PLAN.md). It handles answered questions, accepted, changed and discarded proposals and new requirements, keeps the rest of the document consistent, raises the version with a change-log entry, then commits and pushes to main. Also lists and reviews what was assumed while a review gate was off. Use when the user answers open questions (Q1, PQ-2, …), accepts or rejects proposals, asks for a change to the specification or the plan, or asks to review the assumptions.
---

# Apply a review to the specification or the plan

Input: the user's answers, usually in the conversation ("Q1: yes. Q4: move them. TR-5: discard it. Add …"). Answers about `Qn` or requirement IDs are for the specification; answers about `PQ-n`, `D-n`, `W-n`, phases or skills are for the plan. A phase's SPEC.md is reviewed with the `phase-docs` skill instead.

The IDs, their sources and the gates are in [CONTRACT.md](${CLAUDE_PLUGIN_ROOT}/CONTRACT.md) §3 and §5. Check CLAUDE.md's Process line first. If the project follows an older contract than CONTRACT.md's, stop: offer to move it as CONTRACT.md §12 says, and move it only with the user's go-ahead. If it follows a newer one, stop and say the kit needs updating.

## Steps

1. **Read the document as it is now:** its header (version and status), its open questions, and the sections the answers touch.
2. **Apply each answer:**
   - **A question answered:** remove it from the open questions, and add it to the answered table (specification §9.1, plan §8.1) as `| Qn | <short topic> | <the decision, naming the IDs it affects> |`. It keeps its number.
   - **A proposal accepted as written:** set its Source to `Agreed`.
   - **A proposal accepted with changes:** rewrite it, and set its Source to `Agreed`.
   - **A proposal discarded:** remove its row and add it to specification §9.2 as `| ID | <the proposal> | <the reason> |`. If the user still wants it some day, add it to §10 too.
   - **A draft assumption confirmed:** the requirements that rest on it become `Agreed`.
   - **A new requirement from the user:** the next free ID in its group, Source `Requested`.
   - **A new suggestion of yours** that the answers call for: Source `Proposed`. Say so in the report.
   - **Still unclear, or a new consequence of an answer:** a new question, numbered after the highest ever used, with the assumption the document uses meanwhile. Never settle it silently.
3. **Make the rest of the document agree** with each change. In the specification: the glossary and structure (§4.1, §4.2), the rules (§4.3), the worked example (§4.4, whose numbers you work out again), the scope (§2), the interface (§6), the non-functional requirements (§7), the future ideas (§10), and every place that mentions a changed or discarded ID: search for it. In the plan: the decisions, the phase summaries (§5.2), the coverage (§5.3) and the register (§5.4).
4. **Version and change log:**
   - Raise the minor version: v0.1 → v0.2, v0.9 → v0.10. The versions are the document's own and keep counting across releases.
   - Set "Last updated" to today.
   - Add a change-log row naming what the round decided, by ID: "First review: Q1–Q6 answered. TR-5 discarded. Added TR-14. New questions Q19 and Q20." For a release after the first, name the release ("For 1.1: …").
   - New requirements for a release also go under that release in specification §2, and the idea they come from leaves §10.
   - The plan's header names the specification version it is based on: update it when the plan changes in the same round.
   - **Status:** with no open question and no `Proposed` item left, `vX.Y, agreed`; with items taken as `Assumed`, `vX.Y, agreed with assumptions`; otherwise `vX.Y, draft for review`.
5. **Flow down.** Once the plan or phase documents exist, list what the change affects below it: plan decisions or phases, a phase SPEC.md (which quotes requirement text and must quote the new version), code already merged. Change those only if the user agrees, in this session or as a task for a phase.
6. **Check the documents:** `<python> -I "${CLAUDE_PLUGIN_ROOT}/scripts/check_docs.py"` from the repository's root, with Python's command from CLAUDE.md's Environment. Fix every error.
7. **Commit and push to `main`,** with the message `Specification v0.N: <summary>` or `Plan v0.N: <summary>`. If this working copy is on a phase branch, don't switch it: commit from a worktree on `origin/main` (`git worktree add --detach ../<repo>-docs origin/main`), and remove it afterwards.
8. **Report and go on:** the new version, what changed by ID, any new proposals of yours, and the questions still open, each with its draft assumption. Then, by the gates in CLAUDE.md:
   - **Questions or proposals still open, and the document's gate on** (`spec` or `plan`): stop for the next round.
   - **Specification agreed, no plan yet:** with the `plan` gate on, say that `plan-draft` comes next; with it off, carry on with `plan-draft`.
   - **Plan agreed:** say that `phase-docs` writes P1's documents next, or for a later release, its first phase's; with the `phase-spec` gate off, carry on with it.

## Rounds with a gate off

When the `spec` or `plan` gate is off, or the user says "take your assumptions", apply the round as if the user had answered every open question with its draft assumption and accepted every proposal as written, with these marks:

- an answered question's decision starts with `Assumed:`;
- an accepted proposal's Source is `Assumed`, not `Agreed`;
- in a plan round, each decision `D-n` that the round adds or changes in §1.1 starts with `Assumed:` too: nobody has reviewed it (CONTRACT.md §5);
- the change-log row says "Gate off: Q3–Q7 taken as their draft assumptions; XX-4, XX-9 assumed".

## Reviewing the assumptions

When the user asks what was assumed, or to review it: run `<python> -I "${CLAUDE_PLUGIN_ROOT}/scripts/check_docs.py" --list-assumed`. It lists every `Assumed` requirement, answer and decision, and every handover decision marked `To review`, in every document. A row longer than its line is cut: read the item in its document. Show them grouped by document, then apply the user's answers as an ordinary round: a confirmed item becomes `Agreed` (its decision loses the `Assumed:` prefix); a changed one is rewritten and flows down as in step 5. A handover decision the user confirms becomes `Agreed` in its Review column, on the phase branch if the phase isn't merged.
