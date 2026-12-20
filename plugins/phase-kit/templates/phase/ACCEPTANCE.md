# <Project> X.Y.Z: Acceptance record

| | |
|---|---|
| **Status** | In progress / Every requirement passes, apart from those that wait for An / Every requirement passes, as each row of §4 says (YYYY-MM-DD) |
| **Version** | X.Y.Z, the release build |
| **Commit** | The code as of `<sha>`; later commits change documents only |
| **Specification** | [SPECIFICATION.md](../../SPECIFICATION.md) vX.Y |
| **How** | [SPEC.md](SPEC.md) §6.2: checks A1–An |

This record says how each requirement this release adds or changes was checked before release X.Y.Z: by the automated tests of the phase that built it, and by hand, with the release build. It holds results and conditions only, never personal data.

## 1. Environment

The devices or environments the checks ran on, with their versions and the settings that matter.

| Device | Details |
|---|---|
| | |

## 2. The build

How the release build was made, and what identifies it: version, hash, signature.

## 3. Automated tests

The test suites run at the release's code, with their counts and results, on which device or in CI.

## 4. Requirements

Result: `Pass`, or `Waits for An` while a check that it needs is still to come, such as one made after the release is published.

| ID | How it was checked | Result |
|---|---|---|
| | Tests (phase, test class) and checks (An) | Pass |

Discarded before the release: none, or each ID, with a link to specification §9.2.

## 5. Checks

One subsection per check, `### An. <What> (date)`: the steps taken, what was seen, and the result. A finding that led to a fix gets its own subsection.
