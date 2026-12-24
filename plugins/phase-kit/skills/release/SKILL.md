---
name: release
description: For phase-kit projects only. Never use it in a project whose CLAUDE.md doesn't name phase-kit, even when the user asks for a release there. It releases a version of a phase-kit project from main, with the user's go-ahead. Build the release artifact as CLAUDE.md's Release section says, run its checks, take its hashes, write the release notes and show them to the user first, then tag vX.Y.Z, publish the GitHub release with the artifacts, check what was published, and try the release over the previous one. Use when, in a phase-kit project (its CLAUDE.md names phase-kit and its contract), the user asks to release, tag or publish a version, once its changes are merged into main.
---

# Release a version

**In a phase-kit project only:** first, look in the project's CLAUDE.md for the line that starts with `- **Kit:** phase-kit`, in "Process" ([CONTRACT.md](${CLAUDE_PLUGIN_ROOT}/CONTRACT.md)'s introduction). If there is no such line, or no CLAUDE.md, stop here, whatever the rest of this skill says: run nothing else, and change nothing. Say that this project isn't built with phase-kit, so this skill doesn't apply. If the folder is new, with no project in it yet, offer `project-init`, which starts one.

Input: the version, `X.Y.Z` (CONTRACT.md §10: minor for new features, patch for fixes only). **Only with the user's go-ahead:** a tag and a release are public, and no review gate changes that. Steps 1 to 4 publish nothing, and may run before it: the go-ahead is for step 5, and the user gives it on the notes that step 4 shows.

**Scripts:** `<python>` is Python's command from CLAUDE.md's Environment.

CLAUDE.md's "Release" section says how this project's release is built and checked. If it is still the template's placeholder, stop: the release's last phase fills it in first.

**No build:** when the Release section says the release has no build, the release is the tagged commit. Steps 1 and 2 run its checks on `main`, step 3 is skipped, the notes leave out "Verifying", `gh release create` gets no files, and step 6 has none to compare.

## Before

- The release's changes are merged into `main`, the last phase's pull request included, and CI passed there. That phase stays open: `phase-close` closes it after this skill, once the release is published (CONTRACT.md §7).
- The release's acceptance record (`docs/phases/PN-<name>/ACCEPTANCE.md`) says that every requirement passes, or waits only for a check made after publishing (`Waits for A8`), or for a review whose result is the merge, or the user has said which may wait.
- Plan §5.4 has no `Open` wiring item for this release, apart from those the last phase completes (its SPEC §2.2 and its merged handover say which): its `phase-close`, after this skill, marks them `Done`.
- The version is set where CLAUDE.md says, to `X.Y.Z`, with anything else the platform requires raised (a build number, a version code). If not, that change goes through a pull request first.
- Whatever signing needs is in place, as CLAUDE.md says. **Never print a secret,** or put it in a command line, a file in the repository or a commit.
- **An earlier session may have ended between the notes and the go-ahead.** It left nothing to take up: start from step 1, and show the notes again, even if the user saw them there.

## Steps

Work in a scratch folder outside the repository for everything that isn't in it: `<scratch>/release/`.

1. **Build on `main`:** `git switch main && git pull --ff-only`, note the commit (`git rev-parse HEAD`), and run CLAUDE.md's build command, writing its output to a file and checking its exit code.
2. **Run CLAUDE.md's release checks** on the artifact: its signature, its contents, its version. A check that fails stops the release: say what failed.
3. **Copy and hash:** copy each artifact into `<scratch>/release/` with the version in its name (`<project>-X.Y.Z.<ext>`), unless CLAUDE.md's Release section or a requirement fixes its name: then keep that name. Take its SHA-256.
4. **Release notes:** write them to `<scratch>/release/notes.md` from the template below, with no personal data, and **show them to the user before anything is published**, together with whether the version fits and what nobody has reviewed. Then ask, for example with an AskUserQuestion: "Publish as shown", "Change the notes first", "Change the repository first" and, when something waits for a review, "Review that first".
   - **Whether the version fits:** compare `X.Y.Z` with the notes' "What's new". New features raise the minor version, and only fixes raise the patch (CONTRACT.md §10). If it doesn't fit, say so, with the version that would. The user decides. If a file holds the version, another one is a change to the repository, below.
   - **What nobody has reviewed:** run `<python> -I "${CLAUDE_PLUGIN_ROOT}/scripts/check_docs.py" --list-assumed`, and show every item it lists, by document, or say that there is none. Give each one in full, as the command prints it, with its question and its reason, every time the notes are shown: the user can't review a summary. This is the last chance to review them before the version is published. An item that specification §10 names is one that the user left for a later release's planning (CONTRACT.md §10): list those apart, last.
     - **If the user reviews some of them now,** their answers go through `doc-review`, which commits to `main`. Then start again from step 1, as after a change to the repository.
   - **A change to the notes:** make it, and show them again.
   - **A change to the repository** (the code, a document, the version): stop the release. The change goes through a pull request, as a small fix (CONTRACT.md §6), and CI passes on `main`. Then start again from step 1 on the new commit. Keep the notes and the artifact's hash the user saw: if the new ones are the same, their agreement still counts, and step 5 follows without asking again. With no build, the notes alone decide. Otherwise, show the notes again.
5. **Tag and publish,** once the user agrees:

   ```bash
   git tag -a vX.Y.Z -m "<Project> X.Y.Z" <commit> && git push origin vX.Y.Z
   gh release create vX.Y.Z <scratch>/release/<artifacts> --title "<Project> X.Y.Z" --notes-file <scratch>/release/notes.md --verify-tag
   ```

6. **Check what was published,** with or without a build:
   - **The release:** `gh release view vX.Y.Z --json isDraft,isPrerelease,assets` must show it published, not a pre-release unless asked, with every asset.
   - **The assets:** download them into `<scratch>/release/download` (`gh release download vX.Y.Z -D <folder> --clobber`), and compare their SHA-256 with the notes.
   - **The tag:** `gh api "repos/{owner}/{repo}/commits/vX.Y.Z" --jq .sha` must print the commit noted in step 1. Type `{owner}` and `{repo}` as they are: `gh` fills them in. `gh release view` can't tell: it gives the branch as the release's target, whatever the tag's commit.
   - **The notes** must be the ones the user agreed: `gh release view vX.Y.Z --json body --jq .body > <scratch>/release/published.md`, then `git diff --no-index --ignore-space-at-eol --ignore-blank-lines <scratch>/release/notes.md <scratch>/release/published.md` must print nothing. `gh` ends its output with one more line end, which isn't a difference.
   - **If one doesn't match,** stop, and say so. Moving a tag, or changing a published release, needs the user's go-ahead.
7. **Make the checks that come after publishing:** CLAUDE.md's install or upgrade check, and each check that the acceptance record still waits for (`Waits for An`). The record names only the check's ID: the last phase's SPEC §6.2 says what it is, how it is made and who makes it.
   - **From the published release:** the files that step 6 downloaded or, in a session that has none, download them now, as step 6 does, into `<scratch>/release/download`, and compare their SHA-256 with the notes. With no build, the tagged commit.
   - **A check that the SPEC gives to the user:** ask for it, with its steps, and wait for the result.
   - **Over the previous release,** as CLAUDE.md's install or upgrade check says: install or deploy the downloaded artifact where the previous version runs, and check the version, that the user's data is kept, and anything the release notes promise.
   - **A first release** has no earlier one to install it over. Install the downloaded artifact (with no build, the tagged commit) clean: where the project was never installed, or in an empty folder. Then go through its first run: what it asks for, what it creates, and what it shows with no data. CLAUDE.md's install check adds what the project itself needs.
8. **Record it,** straight on `main`, with no new version of any document, and no new "Last updated" (CONTRACT.md §1, §6):
   - **The release's date,** wherever it goes below, is the user's local one (CONTRACT.md §11), and GitHub's is in UTC: `gh release view vX.Y.Z --json publishedAt --jq '.publishedAt | fromdateiso8601 | strflocaltime("%Y-%m-%d")'`.
   - **CLAUDE.md's status line,** rewritten whatever it said: the releases that are out, each with its date, then where the next one is. `**Status:** 1.0.0 (2026-03-14) is released. The next release, if one is being built, and each phase's status are in plan §5.1.` If plan §5.1 already holds a later release's phases, name that release: `1.0.0 (2026-03-14) is released, and 1.1.0 is being built. The phases' status is in plan §5.1.` The line gives no document's status or version.
   - **The specification's header row Releases,** where the new release goes after those before it, and a comma, as `X.Y.Z (<date>, tag vX.Y.Z, commit <short sha>)`. Leave the earlier entries as they are, whatever their form.
   - **The acceptance record,** `ACCEPTANCE.md` in the release's last phase: the result of each check that it waits for, whenever it was made. Those of step 7, and a review whose result is the merge, such as the user's review of the pull request: it passed with the merge. Name the pull request, and the merge's local date: `gh pr view <N> --json mergedAt --jq '.mergedAt | fromdateiso8601 | strflocaltime("%Y-%m-%d")'`. Each result goes in that check's own part, then in the record's Status, and in each row that waited for it, in place of its `Waits for An`.
   - **The last phase's HANDOVER.md,** which says everywhere that the release is out and that `phase-close` comes next: its Status, with the release's date; "Current state", with the tag; its next step; and its prompt, which asks for `phase-close`. A session-log entry for the release has the commit, the tag, and each check and its result. `phase-close` adds its own entry after it.

   Run `<python> -I "${CLAUDE_PLUGIN_ROOT}/scripts/check_docs.py"`, and fix every error. Commit with `Record release X.Y.Z`, and push. Then `phase-close` closes the release's last phase: it checks the release is published, and ticks its done criteria after the merge.

## Release notes template

```markdown
<One or two sentences: what this release is.>

## What's new

- <each change, as the user sees it>

## Installing

<How to install it, and how to update from the previous version keeping the user's data. Anything the first run asks for.>

## Verifying

- SHA-256 of `<artifact>`: `<sha256>`
- <signature or certificate, when there is one>

## How it was checked

<The checks behind this release, in short, and two links to its acceptance record: as it was released, https://github.com/<owner>/<repo>/blob/vX.Y.Z/docs/phases/PN-<name>/ACCEPTANCE.md, and on `main`, https://github.com/<owner>/<repo>/blob/main/docs/phases/PN-<name>/ACCEPTANCE.md, where the results of the checks made after publishing are. Any other link is pinned to the tag.>
```
