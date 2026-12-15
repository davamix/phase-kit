---
name: release
description: Release a version of a phase-kit project from main, with the user's go-ahead. Build the release artifact as CLAUDE.md's Release section says, run its checks, take its hashes, write the release notes and show them to the user first, then tag vX.Y.Z, publish the GitHub release with the artifacts, check what was published, and try the release over the previous one. Use when the user asks to release, tag or publish a version, once its changes are merged into main.
---

# Release a version

Input: the version, `X.Y.Z` (CONTRACT.md §10: minor for new features, patch for fixes only). **Only with the user's go-ahead:** a tag and a release are public, and no review gate changes that.

CLAUDE.md's "Release" section says how this project's release is built and checked. If it is still the template's placeholder, stop: the release's last phase fills it in first.

**No build:** when the Release section says the release has no build, the release is the tagged commit. Steps 1 and 2 run its checks on `main`, step 3 is skipped, the notes leave out "Verifying", `gh release create` gets no files, and step 6 checks only that the release is published.

## Before

- The release's changes are merged into `main`, the last phase's pull request included, and CI passed there. That phase stays open: `phase-close` closes it after this skill, once the release is published (CONTRACT.md §7).
- The release's acceptance record (`docs/phases/PN-<name>/ACCEPTANCE.md`) says every requirement passes, or the user has said which may wait.
- Plan §5.4 has no `Open` wiring item for this release, apart from those the last phase completes (its SPEC §2.2 and its merged handover say which): its `phase-close`, after this skill, marks them `Done`.
- The version is set where CLAUDE.md says, to `X.Y.Z`, with anything else the platform requires raised (a build number, a version code). If not, that change goes through a pull request first.
- Whatever signing needs is in place, as CLAUDE.md says. **Never print a secret,** or put it in a command line, a file in the repository or a commit.

## Steps

Work in a scratch folder outside the repository for everything that isn't in it: `<scratch>/release/`.

1. **Build on `main`:** `git switch main && git pull --ff-only`, note the commit (`git rev-parse HEAD`), and run CLAUDE.md's build command, writing its output to a file and checking its exit code.
2. **Run CLAUDE.md's release checks** on the artifact: its signature, its contents, its version. A check that fails stops the release: say what failed.
3. **Copy and hash:** copy each artifact into `<scratch>/release/` with the version in its name (`<project>-X.Y.Z.<ext>`), unless CLAUDE.md's Release section or a requirement fixes its name: then keep that name. Take its SHA-256.
4. **Release notes:** write them to `<scratch>/release/notes.md` from the template below, and **show them to the user before anything is published**, for example as an AskUserQuestion with "Publish as shown", "Change the notes first" and "Change the repository first". In a public repository: no personal data.
   - **A change to the notes:** make it, and show them again.
   - **A change to the repository** (the code, a document, the version): stop the release. The change goes through a pull request, as a small fix (CONTRACT.md §6), and CI passes on `main`. Then start again from step 1 on the new commit. Keep the notes and the artifact's hash the user saw: if the new ones are the same, their agreement still counts, and step 5 follows without asking again. With no build, the notes alone decide. Otherwise, show the notes again.
5. **Tag and publish,** once the user agrees:

   ```bash
   git tag -a vX.Y.Z -m "<Project> X.Y.Z" <commit> && git push origin vX.Y.Z
   gh release create vX.Y.Z <scratch>/release/<artifacts> --title "<Project> X.Y.Z" --notes-file <scratch>/release/notes.md --verify-tag
   ```

6. **Check what was published:** download the assets into `<scratch>/release/download` (`gh release download vX.Y.Z -D <folder> --clobber`) and compare their SHA-256 with the notes. `gh release view vX.Y.Z --json isDraft,isPrerelease,assets` must show the release published, not a pre-release unless asked, with every asset.
7. **Try it over the previous release,** as CLAUDE.md's install or upgrade check says: install or deploy the downloaded artifact where the previous version runs, and check the version, that the user's data is kept, and anything the release notes promise.
8. **Record it,** straight on `main`, with no new version of any document, and no new "Last updated" (CONTRACT.md §1, §6):
   - **CLAUDE.md's status line,** rewritten whatever it said: the releases that are out, each with its date, then where the next one is. `**Status:** 1.0.0 (2026-03-14) is released. The next release, if one is being built, and each phase's status are in plan §5.1.` If plan §5.1 already holds a later release's phases, name that release: `1.0.0 (2026-03-14) is released, and 1.1.0 is being built. The phases' status is in plan §5.1.` The line gives no document's status or version.
   - **The specification's header row Releases,** where the new release goes after those before it as `X.Y.Z (<date>, tag vX.Y.Z, commit <short sha>)`.
   - **The acceptance record,** `ACCEPTANCE.md` in the release's last phase: the result of each check made after the merge, such as the install or upgrade check, in that check's own part, then in the record's Status and in the rows that waited for it.
   - **The last phase's HANDOVER.md:** a session-log entry for the release, with the commit, the tag, and each check and its result. `phase-close` adds its own entry after it.

   Commit with `Record release X.Y.Z`, and push. Then `phase-close` closes the release's last phase: it checks the release is published, and ticks its done criteria after the merge.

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

<The acceptance record and the checks behind this release, with links pinned to the tag: https://github.com/<owner>/<repo>/blob/vX.Y.Z/…>
```
