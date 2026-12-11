"""Tests for deliberate_bugs.py. Each test makes a toy repository in a temporary folder: src/plants.py, with Windows
line endings, and a stand-in test runner that writes a JUnit XML report. The bugs file and the output folder are
outside the toy repository."""
import os
import pathlib
import shlex
import shutil
import subprocess
import sys
import tempfile
import unittest

from support import run_script, script

PLANTS = '''"""Plant Water's watering rules: invented, for the deliberate-bugs tests."""


def needs_water(days_since, interval):
    return days_since >= interval


def days_until_watering(days_since, interval):
    return max(interval - days_since, 0)


def label(name, place):
    return f"{name} ({place})"
'''

RUNNER = '''"""A stand-in test runner: runs named checks on src/plants.py and writes reports/junit.xml."""
import pathlib
import sys
import xml.etree.ElementTree as ET

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / "src"))
import plants


def check_needs_water():
    assert plants.needs_water(days_since=7, interval=7)


def check_does_not_need_water():
    assert not plants.needs_water(days_since=2, interval=7)


def check_days_until_watering():
    assert plants.days_until_watering(days_since=2, interval=7) == 5


CHECKS = [check_needs_water, check_does_not_need_water, check_days_until_watering]
suite = ET.Element("testsuite", name="PlantChecks", tests=str(len(CHECKS)))
failed = 0
for check in CHECKS:
    case = ET.SubElement(suite, "testcase", classname="toy.PlantChecks", name=check.__name__)
    try:
        check()
    except AssertionError as error:
        failed += 1
        ET.SubElement(case, "failure", message=repr(error))
        print("check failed:", check.__name__)
pathlib.Path("reports").mkdir(exist_ok=True)
ET.ElementTree(suite).write("reports/junit.xml", encoding="utf-8", xml_declaration=True)
sys.exit(1 if failed else 0)
'''

CAUGHT = """=== caught
file: src/plants.py
--- old
    return days_since >= interval
--- new
    return days_since > interval
"""
TWO_LINES = """=== two-lines
file: src/plants.py
--- old
def needs_water(days_since, interval):
    return days_since >= interval
--- new
def needs_water(days_since, interval):
    return days_since > interval
"""
NOT_CAUGHT = """=== not-caught
file: src/plants.py
--- old
    return f"{name} ({place})"
--- new
    return f"{name} [{place}]"
"""
NOT_ONCE = """=== not-once
file: src/plants.py
--- old
    return
--- new
    return None
"""
NO_FILE = """=== no-file
file: src/missing.py
--- old
    return days_since >= interval
--- new
    return days_since > interval
"""


class DeliberateBugsTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory(prefix="phase-kit-test-")
        self.addCleanup(folder.cleanup)
        base = pathlib.Path(folder.name)
        self.repo, self.out, self.bugs = base / "toy", base / "out", base / "bugs.txt"
        (self.repo / "src").mkdir(parents=True)
        (self.repo / "src" / "plants.py").write_bytes(PLANTS.replace("\n", "\r\n").encode("utf-8"))
        (self.repo / "run_tests.py").write_bytes(RUNNER.encode("utf-8"))
        subprocess.run([shutil.which("git"), "init", "-q", str(self.repo)], check=True, stdin=subprocess.DEVNULL)
        self.before = self.snapshot()
        # run starts the command with `bash -c`: Python's path is quoted, with forward slashes for Git Bash. -B keeps
        # Python from writing bytecode, which could run a bug's code after the restore (FB-25).
        self.command = f"{shlex.quote(sys.executable.replace(os.sep, '/'))} -I -B run_tests.py"

    def snapshot(self):
        """Every file of the toy repository and its bytes, apart from .git and the runner's reports."""
        files = {}
        for path in self.repo.rglob("*"):
            rel = path.relative_to(self.repo).as_posix()
            if path.is_file() and not rel.startswith((".git/", "reports/")):
                files[rel] = path.read_bytes()
        return files

    def run_bugs(self, *bugs):
        self.bugs.write_bytes("".join(bugs).encode("utf-8"))
        return run_script("deliberate_bugs.py", "run", str(self.bugs), str(self.out), self.command, cwd=self.repo)

    def run_bugs_with(self, environment, *bugs, command=None):
        """As run_bugs, with these environment variables changed: a value of None removes the variable."""
        self.bugs.write_bytes("".join(bugs).encode("utf-8"))
        env = dict(os.environ)
        for name, value in environment.items():
            env.pop(name, None)
            if value is not None:
                env[name] = value
        return subprocess.run(
            [sys.executable, "-I", str(script("deliberate_bugs.py")), "run", str(self.bugs), str(self.out),
             command or self.command],
            cwd=str(self.repo), env=env, stdin=subprocess.DEVNULL, capture_output=True,
            text=True, encoding="utf-8", errors="replace", timeout=120,
        )

    def line(self, result, bug):
        lines = [line for line in result.stdout.splitlines() if line.startswith(bug + ": ")]
        self.assertEqual(len(lines), 1, f"no single line for {bug} in:\n{result.stdout}{result.stderr}")
        return lines[0]

    def assert_left_as_before(self):
        """Every file of the toy repository byte for byte as before, and no .original file in the output folder."""
        self.assertEqual(self.snapshot(), self.before)
        self.assertEqual(sorted(p.name for p in self.out.glob("*.original")), [])


class Results(DeliberateBugsTest):
    def test_a_bug_a_check_catches(self):
        result = self.run_bugs(CAUGHT)
        self.assertEqual(self.line(result, "caught"), "caught: caught by PlantChecks > check_needs_water; restored")
        self.assertIn("caught 1 of 1", result.stdout)
        self.assert_left_as_before()

    def test_a_bug_no_check_catches(self):
        result = self.run_bugs(NOT_CAUGHT)
        self.assertEqual(self.line(result, "not-caught"), "not-caught: NOT CAUGHT; restored")
        self.assertIn("caught 0 of 1", result.stdout)
        self.assert_left_as_before()

    def test_a_bug_whose_old_text_is_not_there_once(self):
        result = self.run_bugs(NOT_ONCE)
        line = self.line(result, "not-once")
        self.assertTrue(line.startswith("not-once: not applied (its old text is in "), line)
        self.assertIn(" 3 times, not once", line)
        self.assertTrue(line.endswith("); restored"), line)
        self.assertFalse((self.out / "not-once.log").exists())
        self.assert_left_as_before()

    def test_a_bug_for_a_file_that_does_not_exist(self):
        result = self.run_bugs(NO_FILE)
        self.assertEqual(self.line(result, "no-file"), "no-file: not applied (no file src/missing.py); restored")
        self.assert_left_as_before()


class FindingBash(DeliberateBugsTest):
    """SPEC §4.3.1: PHASE_KIT_BASH, else on Windows the Git Bash next to git, else bash from PATH (NF-1, D-3)."""

    def assert_nothing_ran(self, result):
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertEqual(result.stdout, "", "no bug should be applied")
        self.assertFalse(self.out.exists(), "nothing should run before Bash is found")
        self.assert_left_as_before()

    def test_phase_kit_bash_naming_a_missing_file_is_refused(self):
        missing = str(self.repo.parent / "no-bash-here" / "bash.exe")
        result = self.run_bugs_with({"PHASE_KIT_BASH": missing}, CAUGHT)
        self.assertIn("PHASE_KIT_BASH", result.stderr)
        self.assertIn(missing, result.stderr)
        self.assert_nothing_ran(result)

    def test_phase_kit_bash_names_the_program_that_runs_the_command(self):
        # Python stands in for Bash: it runs the command as `python -c <command>`, so a command written in Python
        # runs only if the variable was used. It keeps Python from writing bytecode, as -B does (FB-25).
        command = ("import runpy, sys; sys.dont_write_bytecode = True; "
                   "runpy.run_path('run_tests.py', run_name='__main__')")
        result = self.run_bugs_with({"PHASE_KIT_BASH": sys.executable}, CAUGHT, NOT_CAUGHT, command=command)
        self.assertEqual(self.line(result, "caught"), "caught: caught by PlantChecks > check_needs_water; restored")
        self.assertEqual(self.line(result, "not-caught"), "not-caught: NOT CAUGHT; restored")
        self.assert_left_as_before()

    def test_with_no_bash_to_find_no_bug_is_applied(self):
        # An empty PATH: on Windows git can't be found, so neither can its Git Bash; elsewhere bash can't be found.
        result = self.run_bugs_with({"PATH": "", "PHASE_KIT_BASH": None}, CAUGHT)
        if os.name == "nt":
            self.assertIn("Git Bash not found: install Git for Windows, or set PHASE_KIT_BASH to bash.exe's full path",
                          result.stderr)
        else:
            self.assertIn("bash not found", result.stderr)
            self.assertIn("PHASE_KIT_BASH", result.stderr)
        self.assert_nothing_ran(result)


class Restoring(DeliberateBugsTest):
    def test_a_file_with_windows_line_endings_is_restored_byte_for_byte(self):
        original = (self.repo / "src" / "plants.py").read_bytes()
        self.assertIn(b"\r\n", original)
        # The bug's text spans two lines, written with LF: the runner must match it to the file's CRLF.
        result = self.run_bugs(TWO_LINES)
        line = self.line(result, "two-lines")
        self.assertNotIn("not applied", line)
        self.assertTrue(line.endswith("; restored"), line)
        self.assertTrue((self.out / "two-lines.log").is_file(), "the bug wasn't applied: it has no log")
        self.assertEqual((self.repo / "src" / "plants.py").read_bytes(), original)
        self.assert_left_as_before()

    def test_a_run_of_several_bugs_leaves_every_file_as_it_was(self):
        result = self.run_bugs(CAUGHT, NOT_CAUGHT, NOT_ONCE, NO_FILE)
        for bug in ("caught", "not-caught", "not-once", "no-file"):
            self.assertTrue(self.line(result, bug).endswith("; restored"))
        self.assertIn(" of 4", result.stdout)
        self.assert_left_as_before()


class BugsFiles(DeliberateBugsTest):
    def test_list_gives_each_bug_and_its_file(self):
        self.bugs.write_bytes((CAUGHT + NOT_CAUGHT + NO_FILE).encode("utf-8"))
        result = run_script("deliberate_bugs.py", "list", str(self.bugs), cwd=self.repo)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.splitlines(),
                         ["caught\tsrc/plants.py", "not-caught\tsrc/plants.py", "no-file\tsrc/missing.py"])

    def test_a_repeated_bug_id_is_refused(self):
        result = self.run_bugs(CAUGHT, CAUGHT.replace("days_since > interval", "days_since < interval"))
        self.assertEqual(result.returncode, 1)
        self.assertIn("a bug ID is empty, repeated", result.stderr)
        self.assertIn("'caught'", result.stderr)
        self.assertFalse(self.out.exists(), "nothing should run before the bugs file is read")
        self.assert_left_as_before()

    def test_a_new_block_without_its_old_block_is_refused(self):
        broken = "=== broken\nfile: src/plants.py\n--- new\n    return None\n"
        result = self.run_bugs(broken)
        self.assertEqual(result.returncode, 1)
        self.assertIn("broken: a '--- new' block without its '--- old' block", result.stderr)
        self.assertFalse(self.out.exists(), "nothing should run before the bugs file is read")
        self.assert_left_as_before()


if __name__ == "__main__":
    unittest.main()
