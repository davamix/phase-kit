"""Tests for check_docs.py: the templates and the sample project pass, each kind of error and warning is found, and
--list-assumed lists what was taken without review. P1 SPEC §4.3.2 lists 0.1.0's checks; P3 SPEC §6.1 adds
contract 2's; P5 SPEC §6.1 adds the Kit feedback line's; P10 SPEC §6.1 adds a merge's conflict markers, and assumed
items listed whole; P11 SPEC §6.1 adds a change log's order and its newest version."""
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

import sample_project
from support import KIT, edit, run_script

SPEC = "docs/SPECIFICATION.md"
PLAN = "docs/IMPLEMENTATION_PLAN.md"
P1_SPEC = "docs/phases/P1-foundation/SPEC.md"
P1_HANDOVER = "docs/phases/P1-foundation/HANDOVER.md"
P2_SPEC = "docs/phases/P2-watering/SPEC.md"
P2_HANDOVER = "docs/phases/P2-watering/HANDOVER.md"
CLEAN = "0 error(s), 0 warning(s)"
LATER = "| For | What | Where |\n|---|---|---|\n"
LATER_ROW = "| P2 | "
OPEN_QUESTIONS = "| # | Question | Draft assumption |\n|---|---|---|\n"


def kit_contract():
    """The contract version of the kit being tested, from its CONTRACT.md."""
    return int(re.search(r"\*\*Contract version:\*\*\s*(\d+)", (KIT / "CONTRACT.md").read_text(encoding="utf-8")).group(1))


def follow_contract_1(root):
    """Turns a sample project into one on contract 1: the version in CLAUDE.md and the plan, and no handover has
    "For later phases", the section contract 2 added."""
    for path in (root / "CLAUDE.md", root / PLAN):
        text = path.read_bytes().decode("utf-8")
        path.write_bytes(re.sub(r"contract \d+", "contract 1", text).encode("utf-8"))
    for path in (root / "docs" / "phases").glob("*/HANDOVER.md"):
        text = path.read_bytes().decode("utf-8")
        text, count = re.subn(r"\n## For later phases\n.*?(?=\n## How to verify\n)", "", text, flags=re.S)
        assert count == 1, f"{path}: no 'For later phases' section to remove"
        path.write_bytes(text.encode("utf-8"))
OPEN_QUESTION = "| Q2 | Does a plant moved indoors keep its interval? | Yes, until the user changes it. |\n"


def set_kit_feedback(root, line):
    """Replaces CLAUDE.md's `- **Kit feedback:** …` line with line, or removes it when line is None. Returns the
    line's number, counted from 1."""
    path = root / "CLAUDE.md"
    lines = path.read_bytes().decode("utf-8").split("\n")
    found = [i for i, text in enumerate(lines) if text.startswith("- **Kit feedback:**")]
    assert len(found) == 1, f"{path}: expected one Kit feedback line, found {len(found)}"
    if line is None:
        del lines[found[0]]
    else:
        lines[found[0]] = line
    path.write_bytes("\n".join(lines).encode("utf-8"))
    return found[0] + 1


class CheckDocsTest(unittest.TestCase):
    def project(self, crlf=False):
        """A new sample project in a temporary folder, removed when the test ends."""
        folder = tempfile.TemporaryDirectory(prefix="phase-kit-test-")
        self.addCleanup(folder.cleanup)
        return sample_project.build(pathlib.Path(folder.name) / "plant-water", crlf=crlf)

    def check(self, root, *args):
        return run_script("check_docs.py", "--root", str(root), *args, cwd=root)

    def assert_finds(self, result, kind, *phrases, code):
        """The run exited with code, and printed a line of kind ERROR or WARN containing every phrase."""
        lines = [line for line in result.stdout.splitlines() if line.startswith(kind)]
        found = [line for line in lines if all(phrase in line for phrase in phrases)]
        self.assertTrue(found, f"no {kind} line with {phrases} in:\n{result.stdout}{result.stderr}")
        self.assertEqual(result.returncode, code, result.stdout + result.stderr)

    def error(self, root, *phrases):
        self.assert_finds(self.check(root), "ERROR", *phrases, code=1)

    def warning(self, root, *phrases):
        """Warnings alone leave the exit code at 0."""
        result = self.check(root)
        self.assert_finds(result, "WARN", *phrases, code=0)
        self.assertNotIn("ERROR", result.stdout)


class Passes(CheckDocsTest):
    def test_templates_pass(self):
        with tempfile.TemporaryDirectory() as folder:
            result = run_script("check_docs.py", "--templates", cwd=folder)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn(CLEAN, result.stdout)

    def test_sample_project_passes(self):
        result = self.check(self.project())
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn(CLEAN, result.stdout)

    def test_sample_project_passes_with_windows_line_endings(self):
        root = self.project(crlf=True)
        self.assertIn(b"\r\n", (root / SPEC).read_bytes())
        result = self.check(root)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn(CLEAN, result.stdout)

    def test_list_assumed_lists_what_was_taken_without_review(self):
        result = self.check(self.project(), "--list-assumed")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        lines = result.stdout.splitlines()
        expected = [(SPEC, "PL-3 |"), (SPEC, "Q1 |"), (P1_HANDOVER, "P1-D2 |"), (P2_HANDOVER, "P2-D2 |")]
        for document, item in expected:
            self.assertTrue([line for line in lines if line.startswith(document + ":") and item in line],
                            f"{item} of {document} not listed in:\n{result.stdout}")
        self.assertIn("4 item(s) taken without review", result.stdout)

    def test_list_assumed_reads_a_row_with_a_backslash_in_code(self):
        """F41: inside a code span a backslash is literal, so `\\` ends at its backtick, and the rest of the row keeps
        its cells. A pipe stays in its cell inside a code span, and escaped as `\\|` outside one."""
        for reason in ("on Windows every `/` is a `\\`.", "its rows look like `\\| a \\| b \\|`.", "a \\| b."):
            with self.subTest(reason=reason):
                root = self.project()
                edit(root / P1_HANDOVER, "in a session. | To review |", f"in a session: {reason} | To review |")
                result = self.check(root, "--list-assumed")
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                listed = [line for line in result.stdout.splitlines() if line.startswith(P1_HANDOVER + ":")]
                self.assertEqual(len(listed), 1, result.stdout)
                self.assertTrue(listed[0].endswith(f"{reason.replace('`', '')} | To review"), listed[0])
                self.assertIn("4 item(s) taken without review", result.stdout)

    def test_list_assumed_lists_a_long_item_whole(self):
        """CT-6: an item is one line, however long it is."""
        reason = " ".join(f"reason {n}" for n in range(1, 81)) + ", and the last word"
        self.assertGreater(len(reason), 600)
        root = self.project()
        edit(root / P1_HANDOVER, "in a session. | To review |", f"in a session: {reason}. | To review |")
        result = self.check(root, "--list-assumed")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        listed = [line for line in result.stdout.splitlines() if line.startswith(P1_HANDOVER + ":")]
        self.assertEqual(len(listed), 1, result.stdout)
        self.assertTrue(listed[0].endswith(f"in a session: {reason}. | To review"), listed[0])
        self.assertEqual(len(result.stdout.splitlines()), 5, result.stdout)

    def test_kit_feedback_off_with_an_explanation_or_no_line_at_all(self):
        """P5-D4: only the line's first word counts. LS-6: a project with no line, such as one started with 0.1.0, is
        valid. The template's `on` line passes in test_sample_project_passes."""
        lines = [
            "- **Kit feedback:** off",
            "- **Kit feedback:** `off`",
            "- **Kit feedback:** Off. This repository is the kit: its problems go to its own register.",
            None,
        ]
        for line in lines:
            with self.subTest(line=line):
                root = self.project()
                set_kit_feedback(root, line)
                result = self.check(root)
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                self.assertIn(CLEAN, result.stdout)


class FindsInTheSpecification(CheckDocsTest):
    def test_a_renamed_heading(self):
        root = self.project()
        edit(root / SPEC, "\n## 4. Concepts\n", "\n## 4. Ideas\n")
        self.error(root, SPEC, "missing heading '## 4. Concepts'")

    def test_a_repeated_requirement_id(self):
        root = self.project()
        edit(root / SPEC, "| WT-2 |", "| WT-1 |")
        self.error(root, SPEC, "requirement ID 'WT-1' is used twice")

    def test_a_source_that_is_not_one_of_the_four(self):
        root = self.project()
        edit(root / SPEC, "next watering. | Agreed |", "next watering. | Approved |")
        self.error(root, SPEC, "Source 'Approved' should be one of")

    def test_a_discarded_id_still_listed_as_a_requirement(self):
        root = self.project()
        edit(root / SPEC, "| PL-3 | An archived plant gets no reminders. | Assumed |",
             "| PL-3 | An archived plant gets no reminders. | Assumed |\n| PL-4 | A photo of each plant. | Requested |")
        self.error(root, SPEC, "PL-4 is discarded in §9.2 and still listed as a requirement")

    def test_a_requirement_no_phase_covers(self):
        root = self.project()
        edit(root / SPEC, "in millilitres. | Proposed |",
             "in millilitres. | Proposed |\n| WT-3 | A plant's history lists its waterings. | Requested |")
        self.warning(root, PLAN, "WT-3 isn't covered by any phase in §5.3")


class FindsInThePlan(CheckDocsTest):
    def test_a_phase_in_progress_without_its_folder(self):
        root = self.project()
        edit(root / PLAN, "| P2 | Planned |", "| P2 | In progress |")
        self.error(root, PLAN, "P3 is 'In progress' but docs/phases/P3-reminders/SPEC.md doesn't exist")

    def test_a_dependency_on_a_phase_that_is_not_listed(self):
        root = self.project()
        edit(root / PLAN, "| P2 | Planned |", "| P9 | Planned |")
        self.error(root, PLAN, "P3 depends on P9, which isn't in §5.1")

    def test_a_wiring_item_for_a_phase_that_is_not_listed(self):
        root = self.project()
        edit(root / PLAN, "| W-2 | P2 | P3 |", "| W-2 | P2 | P9 |")
        self.error(root, PLAN, "wiring For 'P9' isn't a phase in §5.1")

    def test_a_wiring_status_that_is_not_valid(self):
        root = self.project()
        edit(root / PLAN, "next watering date. | Open |", "next watering date. | Pending |")
        self.error(root, PLAN, "wiring status 'Pending' should be Open, Done (PN) or Dropped")

    def test_a_kit_row_on_another_contract_version(self):
        # A newer contract than the kit's (CT-3): the kit needs updating.
        root = self.project()
        row = next(line for line in (root / PLAN).read_text(encoding="utf-8").splitlines()
                   if line.startswith("| **Kit** |"))
        version = int(re.search(r"contract (\d+)", row).group(1))
        edit(root / PLAN, row, row.replace(f"contract {version}", f"contract {version + 1}"))
        self.error(root, PLAN, f"Kit row follows contract {version + 1}, but this kit is contract {version}",
                   "update the kit")

    def test_a_project_on_an_older_contract(self):
        # CT-9: a project on contract 1 is named as one, with the way to move it, at each place that records its
        # version; the other checks still run, so the sections the move adds show as missing (P3-D2).
        root = self.project()
        follow_contract_1(root)
        result = self.check(root)
        move = "with the user's go-ahead, move the project as CONTRACT.md §12 says"
        self.assert_finds(result, "ERROR", "CLAUDE.md", "Process section follows contract 1, but this kit is "
                          f"contract {kit_contract()}", move, code=1)
        self.assert_finds(result, "ERROR", PLAN, f"Kit row follows contract 1, but this kit is contract {kit_contract()}",
                          move, code=1)
        self.assert_finds(result, "ERROR", P1_HANDOVER, "missing heading '## For later phases'", code=1)

    def test_a_phase_folder_the_plan_does_not_list(self):
        root = self.project()
        (root / "docs" / "phases" / "P9-extra").mkdir()
        self.warning(root, "docs/phases/P9-extra", "folder isn't a phase in plan §5.1")


class FindsInThePhases(CheckDocsTest):
    def test_a_handover_wiring_id_not_in_the_plan(self):
        root = self.project()
        edit(root / P2_HANDOVER, "| W-2 |", "| W-9 |")
        self.error(root, P2_HANDOVER, "W-9 isn't in plan §5.4")

    def test_a_handover_review_value_that_is_not_valid(self):
        root = self.project()
        edit(root / P1_HANDOVER, "in a session. | To review |", "in a session. | Maybe |")
        self.error(root, P1_HANDOVER, "Review 'Maybe' should be —, To review or Agreed")

    def test_a_review_value_after_a_backslash_in_code(self):
        """F41: a backslash in a code span doesn't hide the cells after it from the checks."""
        for reason in ("on Windows every `/` is a `\\`.", "its rows look like `\\| a \\| b \\|`.", "a \\| b."):
            with self.subTest(reason=reason):
                root = self.project()
                edit(root / P1_HANDOVER, "in a session. | To review |", f"in a session: {reason} | Maybe |")
                self.error(root, P1_HANDOVER, "Review 'Maybe' should be —, To review or Agreed")

    def test_a_repeated_task_id(self):
        root = self.project()
        edit(root / P2_SPEC, "| T3 |", "| T2 |")
        self.error(root, P2_SPEC, "task 'T2' is used twice")

    def test_a_table_with_its_columns_swapped(self):
        root = self.project()
        edit(root / P1_SPEC, "| ID | Task |", "| Task | ID |")
        self.error(root, P1_SPEC, "table under '7. Tasks' has columns ['Task', 'ID'], expected ['ID', 'Task']")

    def test_a_handover_without_for_later_phases(self):
        # WF-16: contract 2's required section.
        root = self.project()
        edit(root / P2_HANDOVER, "\n## For later phases\n", "\n## Later\n")
        self.error(root, P2_HANDOVER, "missing heading '## For later phases'")

    def test_a_for_later_phases_row_for_a_phase_that_is_not_listed(self):
        # D-6: For is a phase in plan §5.1, several, or Any.
        root = self.project()
        edit(root / P1_HANDOVER, LATER + LATER_ROW, LATER + "| P9 | ")
        self.error(root, P1_HANDOVER, "For 'P9' should be phases in plan §5.1, or Any")

    def test_a_for_later_phases_row_without_its_phase(self):
        root = self.project()
        edit(root / P1_HANDOVER, LATER + LATER_ROW, LATER + "|  | ")
        self.error(root, P1_HANDOVER, "For '' should be phases in plan §5.1, or Any")

    def test_a_for_later_phases_table_with_its_columns_swapped(self):
        # D-6: the columns come from CONTRACT.md's block.
        root = self.project()
        edit(root / P1_HANDOVER, "| For | What | Where |", "| What | For | Where |")
        self.error(root, P1_HANDOVER, "table under 'For later phases' has columns ['What', 'For', 'Where'], "
                   "expected ['For', 'What', 'Where']")

    def test_for_later_phases_rows_for_several_phases_or_any(self):
        root = self.project()
        edit(root / P1_HANDOVER, LATER + LATER_ROW, LATER + "| P2, P3 | ")
        edit(root / P2_HANDOVER, LATER, LATER + "| Any | Each watering keeps its own date. | P2-D1 |\n")
        result = self.check(root)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn(CLEAN, result.stdout)

    def test_an_open_question_in_a_done_phase(self):
        # CT-8: P1 is Done in the sample plan.
        root = self.project()
        edit(root / P1_SPEC, OPEN_QUESTIONS, OPEN_QUESTIONS + OPEN_QUESTION)
        self.warning(root, P1_SPEC, "Q2 is still open, but P1 is Done: answer it, and move it to §9.1")

    def test_an_open_question_in_a_phase_in_progress(self):
        # CT-8 warns only for Done phases: P2 is In progress in the sample plan.
        root = self.project()
        edit(root / P2_SPEC, OPEN_QUESTIONS, OPEN_QUESTIONS + OPEN_QUESTION)
        result = self.check(root)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn(CLEAN, result.stdout)


class FindsInClaudeMd(CheckDocsTest):
    def test_a_review_gate_that_does_not_exist(self):
        root = self.project()
        edit(root / "CLAUDE.md", "- **Review gates:** spec, plan, pr", "- **Review gates:** spec, plan, nope")
        self.error(root, "CLAUDE.md", "unknown review gate 'nope'")

    def test_a_kit_feedback_value_that_is_neither_on_nor_off(self):
        """LS-6: the line says on or off. The error names what it says, at its line."""
        for value, said in (("yes. Keep the file.", "says 'yes.'"), ("", "says nothing")):
            with self.subTest(value=value):
                root = self.project()
                number = set_kit_feedback(root, f"- **Kit feedback:** {value}".rstrip())
                self.error(root, f"CLAUDE.md:{number}:", f"Kit feedback line {said}: use on or off")

    def test_claude_md_over_its_budget(self):
        root = self.project()
        contract = (KIT / "CONTRACT.md").read_text(encoding="utf-8")
        budget = int(re.search(r"\*\*CLAUDE\.md budget:\*\*\s*(\d+)\s*KB", contract).group(1))
        claude = root / "CLAUDE.md"
        padding = budget * 1024 - claude.stat().st_size + 100
        with open(claude, "ab") as file:
            file.write(("\n- A note that every session needs.\n" * (padding // 30 + 1)).encode("utf-8"))
        self.warning(root, "CLAUDE.md", f"over the {budget} KB budget")


class FindsAMergesConflictMarkers(CheckDocsTest):
    """CT-10: a conflict settled by a session on `main` is checked by this script (CONTRACT.md §6)."""

    def conflict(self, path, text, other="Another session's text."):
        """Turns the line text of a file into a conflict between it and other, as git writes one. Returns the numbers of
        its two markers' lines."""
        edit(path, f"\n{text}\n", f"\n<<<<<<< HEAD\n{text}\n=======\n{other}\n>>>>>>> 1a2b3c4 (Plan v0.3)\n")
        lines = path.read_bytes().decode("utf-8").replace("\r\n", "\n").split("\n")
        return lines.index("<<<<<<< HEAD") + 1, lines.index(">>>>>>> 1a2b3c4 (Plan v0.3)") + 1

    def assert_names(self, result, where, numbers):
        """The run's first two lines are the errors for a conflict's markers, in the file called where."""
        advice = "settle the conflict, and remove its markers"
        self.assertEqual(result.stdout.splitlines()[:2], [
            f"ERROR {where}:{numbers[0]}: a merge's conflict marker, '<<<<<<< HEAD': {advice}",
            f"ERROR {where}:{numbers[1]}: a merge's conflict marker, '>>>>>>> 1a2b3c4 (Plan v0.3)': {advice}",
        ], result.stdout + result.stderr)
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)

    def assert_finds_a_conflict(self, root, where, text):
        """A conflict around the line text of the file called where gives its two errors, and nothing else."""
        numbers = self.conflict(root / where, text)
        result = self.check(root)
        self.assert_names(result, where, numbers)
        self.assertIn("2 error(s), 0 warning(s)", result.stdout)

    def test_a_marker_of_each_kind_before_the_errors_that_follow_from_them(self):
        root = self.project()
        row = "| PL-1 | A plant has a name, a place and a watering interval in days. | Requested |"
        numbers = self.conflict(root / SPEC, row, row.replace("in days", "in weeks"))
        result = self.check(root)
        self.assert_names(result, SPEC, numbers)
        self.assertNotIn("=======", result.stdout)

    def test_a_marker_that_breaks_the_structure_comes_first(self):
        root = self.project()
        numbers = self.conflict(root / P2_HANDOVER, "## For later phases", "## Later")
        edit(root / SPEC, "\n## 4. Concepts\n", "\n## 4. Ideas\n")
        result = self.check(root)
        self.assert_names(result, P2_HANDOVER, numbers)
        self.assert_finds(result, "ERROR", SPEC, "missing heading '## 4. Concepts'", code=1)

    def test_a_marker_inside_a_code_block(self):
        root = self.project()
        prompt = (root / P1_HANDOVER).read_bytes().decode("utf-8").split("```text\n")[1].split("\n")[0]
        self.assert_finds_a_conflict(root, P1_HANDOVER, prompt)

    def test_a_marker_in_a_file_the_contract_does_not_name(self):
        """P10-D1: the kit feedback file, any other Markdown file under docs/, CLAUDE.md and README.md."""
        for where in ("docs/PHASE_KIT_FEEDBACK.md", "docs/research/soil/NOTES.md", "CLAUDE.md", "README.md"):
            with self.subTest(where=where):
                root = self.project()
                path = root / where
                path.parent.mkdir(parents=True, exist_ok=True)
                with open(path, "ab") as file:
                    file.write(b"\nA line of the user's.\n")
                self.assert_finds_a_conflict(root, where, "A line of the user's.")

    def test_a_marker_in_a_file_with_windows_line_endings(self):
        root = self.project(crlf=True)
        numbers = self.conflict(root / SPEC, "## 4. Concepts")
        self.assertIn(b"<<<<<<< HEAD\r\n", (root / SPEC).read_bytes())
        self.assert_names(self.check(root), SPEC, numbers)

    def test_a_long_marker_is_cut_at_40_characters(self):
        root = self.project()
        edit(root / SPEC, "\n## 4. Concepts\n", "\n## 4. Concepts\n\n>>>>>>> 1a2b3c4 (Specification v0.24 agreed, as drafted)\n")
        self.error(root, SPEC, "marker, '>>>>>>> 1a2b3c4 (Specification v0.24 agr': settle")

    def test_a_marker_in_the_middle_of_a_line_or_a_line_of_equals_signs(self):
        root = self.project()
        edit(root / SPEC, "\n## 4. Concepts\n", "\n## 4. Concepts\n\nA conflict has `<<<<<<<` and `>>>>>>>` lines.\n\n"
             " <<<<<<< HEAD\n\nA heading with a line under it\n=======\n")
        result = self.check(root)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn(CLEAN, result.stdout)

    def test_a_marker_in_the_kits_own_files(self):
        """--templates looks in CONTRACT.md and in every template: here, in a copy of the kit."""
        for where, text in (("CONTRACT.md", "## 6. Git"), ("templates/phase/SPEC.md", "## 7. Tasks"),
                            ("templates/BRIEF.md", "## What it is")):
            with self.subTest(where=where), tempfile.TemporaryDirectory(prefix="phase-kit-test-") as folder:
                kit = pathlib.Path(folder) / "phase-kit"
                for part in ("scripts", "templates"):
                    shutil.copytree(KIT / part, kit / part, ignore=shutil.ignore_patterns("__pycache__"))
                shutil.copy(KIT / "CONTRACT.md", kit)
                numbers = self.conflict(kit / where, text)
                result = subprocess.run([sys.executable, "-I", str(kit / "scripts" / "check_docs.py"), "--templates"],
                                        cwd=folder, stdin=subprocess.DEVNULL, capture_output=True, text=True,
                                        encoding="utf-8", timeout=120)
                self.assert_names(result, where, numbers)


def set_change_log(path, heading, versions):
    """Rewrites the rows of the change log under `## heading` with one row per version, in the order given, keeping
    the file's line endings. Returns {version: line number}, counted from 1."""
    path = pathlib.Path(path)
    text = path.read_bytes().decode("utf-8")
    newline = "\r\n" if "\r\n" in text else "\n"
    lines = text.split(newline)
    start = lines.index(f"## {heading}")
    header = next(i for i in range(start, len(lines)) if lines[i].startswith("| Version |"))
    end = header + 2
    while end < len(lines) and lines[end].startswith("|"):
        end += 1
    rows = [f"| {version} | 2026-01-0{n % 9 + 1} | Changes of {version}. |" for n, version in enumerate(versions)]
    lines[header + 2:end] = rows
    path.write_bytes(newline.join(lines).encode("utf-8"))
    return {version: header + 3 + n for n, version in enumerate(versions)}


class FindsInTheChangeLog(CheckDocsTest):
    """CT-12: a change log runs one way, newest first or oldest first, and its newest version is the header's
    (P11 SPEC §4.3.1)."""

    def test_a_row_between_the_first_two_in_a_log_oldest_first(self):
        """FB-131: the new row went between the first two, in a specification whose log has its oldest version first."""
        root = self.project()
        lines = set_change_log(root / SPEC, "11. Change log", ["0.1", "0.3", "0.2"])
        self.error(root, f"{SPEC}:{lines['0.2']}", f"change log: 0.2 (line {lines['0.2']}) comes after 0.3 "
                   f"(line {lines['0.3']})", "run oldest first")

    def test_a_row_out_of_place_in_a_log_newest_first_in_the_plan(self):
        root = self.project()
        edit(root / PLAN, "| **Status** | v0.2, agreed |", "| **Status** | v0.4, agreed |")
        lines = set_change_log(root / PLAN, "9. Change log", ["0.4", "0.2", "0.3", "0.1"])
        self.error(root, f"{PLAN}:{lines['0.3']}", "change log: 0.3", "comes after 0.2", "run newest first")

    def test_a_row_out_of_place_in_a_phase_spec(self):
        root = self.project()
        edit(root / P1_SPEC, "| **Status** | Ready v0.2 |", "| **Status** | Ready v0.3 |")
        lines = set_change_log(root / P1_SPEC, "10. Change log", ["0.3", "0.1", "0.2"])
        self.error(root, f"{P1_SPEC}:{lines['0.2']}", "change log: 0.2", "comes after 0.1")

    def test_a_version_listed_twice(self):
        root = self.project()
        lines = set_change_log(root / SPEC, "11. Change log", ["0.3", "0.2", "0.2", "0.1"])
        second = lines["0.2"]  # the dict keeps the last row of a repeated version
        self.error(root, f"{SPEC}:{second}", f"change log: 0.2 is listed twice (lines {second - 1} and {second})")

    def test_a_header_newer_than_the_newest_row(self):
        """A version whose row was forgotten."""
        root = self.project()
        edit(root / SPEC, "| **Status** | v0.3, draft for review |", "| **Status** | v0.4, draft for review |")
        self.error(root, SPEC, "header Status says v0.4, but the change log's newest version is 0.3")

    def test_a_header_older_than_the_newest_row(self):
        root = self.project()
        lines = set_change_log(root / SPEC, "11. Change log", ["0.4", "0.3", "0.2", "0.1"])
        self.error(root, SPEC, f"header Status says v0.3, but the change log's newest version is 0.4 "
                   f"(line {lines['0.4']})")

    def test_versions_as_numbers_with_a_v_in_a_log_oldest_first(self):
        """0.9 comes before 0.10, and `v0.10` is read as 0.10, the header's version (P11-D3): no error, with Windows
        line endings too."""
        for crlf in (False, True):
            with self.subTest(crlf=crlf):
                root = self.project(crlf=crlf)
                edit(root / SPEC, "| **Status** | v0.3, draft for review |", "| **Status** | v0.10, draft for review |")
                set_change_log(root / SPEC, "11. Change log", ["0.1", "0.8", "0.9", "v0.10"])
                result = self.check(root)
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                self.assertIn(CLEAN, result.stdout)


if __name__ == "__main__":
    unittest.main()
