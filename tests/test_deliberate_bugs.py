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
import time
import unittest

from support import edit, run_script, script

PLANTS = '''"""Plant Water's watering rules: invented, for the deliberate-bugs tests."""


def needs_water(days_since, interval):
    return days_since >= interval


def days_until_watering(days_since, interval):
    return max(interval - days_since, 0)


def label(name, place):
    return f"{name} ({place})"
'''

RUNNER = '''"""A stand-in test runner: runs named checks on src/plants.py and writes reports/junit.xml.

--trx writes reports/results.trx instead. --classname sets the JUnit cases' class name. If src/plants.py doesn't
load, the runner crashes, or with --unloaded writes a report whose one failed case is the file, as some runners do:
named like its class (--unloaded class), or by its path (--unloaded path).
"""
import argparse
import pathlib
import sys
import xml.etree.ElementTree as ET

parser = argparse.ArgumentParser()
parser.add_argument("--trx", action="store_true")
parser.add_argument("--classname", default="toy.PlantChecks")
parser.add_argument("--unloaded", choices=["class", "path"])
args = parser.parse_args()
pathlib.Path("reports").mkdir(exist_ok=True)


def write_junit(cases):
    """cases: [(class name, name, message or None)]."""
    suite = ET.Element("testsuite", name="PlantChecks", tests=str(len(cases)))
    for classname, name, message in cases:
        case = ET.SubElement(suite, "testcase", classname=classname, name=name)
        if message:
            ET.SubElement(case, "failure" if message.startswith("AssertionError") else "error", message=message)
    ET.ElementTree(suite).write("reports/junit.xml", encoding="utf-8", xml_declaration=True)


def write_trx(cases):
    ns = "{http://microsoft.com/schemas/VisualStudio/TeamTest/2010}"
    run = ET.Element(ns + "TestRun")
    results = ET.SubElement(run, ns + "Results")
    for classname, name, message in cases:
        result = ET.SubElement(results, ns + "UnitTestResult", testName=f"{classname}.{name}",
                               outcome="Failed" if message else "Passed")
        if message:
            info = ET.SubElement(ET.SubElement(result, ns + "Output"), ns + "ErrorInfo")
            ET.SubElement(info, ns + "Message").text = message
    ET.ElementTree(run).write("reports/results.trx", encoding="utf-8", xml_declaration=True)


sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / "src"))
try:
    import plants
except Exception as error:
    if not args.unloaded:
        raise
    message = f"{type(error).__name__}: {error}"
    if args.unloaded == "class":
        write_junit([(args.classname, args.classname.split(".")[-1], message)])
    else:
        write_junit([("", "checks/plant_checks.py", message)])
    sys.exit(1)


def check_needs_water():
    assert plants.needs_water(days_since=7, interval=7), "7 days since, interval 7"


def check_does_not_need_water():
    assert not plants.needs_water(days_since=2, interval=7), "2 days since, interval 7"


def check_days_until_watering():
    days = plants.days_until_watering(days_since=2, interval=7)
    assert days == 5, f"{days} days until watering, expected 5"


cases = []
for check in [check_needs_water, check_does_not_need_water, check_days_until_watering]:
    try:
        check()
        cases.append((args.classname, check.__name__, None))
    except Exception as error:
        cases.append((args.classname, check.__name__, f"{type(error).__name__}: {error}"))
        print("check failed:", check.__name__)
(write_trx if args.trx else write_junit)(cases)
sys.exit(1 if any(message for _, _, message in cases) else 0)
'''
# A real unittest module (P2-D4), run with `python -m unittest`, so that the runner reads unittest's own lines, in the
# form of the Python running the tests: 3.9's and 3.11's differ (TE-12).
UNIT_TESTS = '''"""Plant Water's watering rules, as unittest tests: invented, for the deliberate-bugs tests."""
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "src"))
import plants


class PlantTest(unittest.TestCase):
    def test_needs_water_on_the_day(self):
        self.assertTrue(plants.needs_water(days_since=7, interval=7), "7 days since, interval 7")

    def test_does_not_need_water_before_the_day(self):
        for days in (0, 6):
            with self.subTest(days=days):
                self.assertFalse(plants.needs_water(days_since=days, interval=7))

    def test_days_until_watering(self):
        self.assertEqual(plants.days_until_watering(days_since=2, interval=7), 5)
'''
# As UNIT_TESTS, with descriptions, which unittest prints between a failure's FAIL: line and its traceback (FB-29).
DOCUMENTED_TESTS = '''"""Plant Water's watering rules again, as unittest tests with descriptions: invented."""
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "src"))
import plants


class DocumentedTest(unittest.TestCase):
    def test_needs_water_on_the_day(self):
        """A plant needs water on its day.

        Only the line above is the test's description."""
        self.assertTrue(plants.needs_water(days_since=7, interval=7), "7 days since, interval 7")

    def test_does_not_need_water_before_the_day(self):
        """A plant needs no water before its day."""
        for days in (0, 6):
            with self.subTest(days=days):
                self.assertFalse(plants.needs_water(days_since=days, interval=7))

    def test_days_until_watering(self):
        """The days left are counted."""
        self.assertEqual(plants.days_until_watering(days_since=2, interval=7), 5)


class LongDescriptionTest(unittest.TestCase):
    def shortDescription(self):
        return "A description of its own,\\non two lines."

    def test_needs_water_on_the_day(self):
        self.assertTrue(plants.needs_water(days_since=7, interval=7), "still 7 days since")
'''
# Prints a unittest log whose first failure has lost its traceback, as a cut log would, when the bug is applied.
CUT_LOG = '''import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / "src"))
import plants

if plants.needs_water(days_since=7, interval=7):
    sys.exit(0)
print("=" * 70)
print("FAIL: test_cut (toy.CutTest.test_cut)")
print("Its traceback is missing.")
print("=" * 70)
print("FAIL: test_whole (toy.CutTest.test_whole)")
print("-" * 70)
print("Traceback (most recent call last):")
print('  File "toy.py", line 1, in test_whole')
print("AssertionError: the second failure's own line")
print()
print("-" * 70)
print("FAILED (failures=2)")
print("FAIL: test_last (toy.CutTest.test_last)")
print("The log ends here.")
sys.exit(1)
'''
TIMEOUT = """=== timeout
file: src/plants.py
--- old
    return days_since >= interval
--- new
    raise TimeoutError("Test timed out in 5000ms.")
"""
NONE_MAX = """=== none-max
file: src/plants.py
--- old
    return max(interval - days_since, 0)
--- new
    return max(interval - days_since, None)
"""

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
SYNTAX = """=== syntax
file: src/plants.py
--- old
    return days_since >= interval
--- new
    return days_since >=
"""
NO_IMPORT = """=== no-import
file: src/plants.py
--- old
def needs_water(days_since, interval):
--- new
def needs_water(days_since, interval)
"""
# Two bugs that keep the file's size, for Python's bytecode cache (TE-11).
SAME_SIZE = """=== flipped
file: src/plants.py
--- old
    return days_since >= interval
--- new
    return days_since <= interval
=== plus
file: src/plants.py
--- old
    return max(interval - days_since, 0)
--- new
    return max(interval + days_since, 0)
"""
OLD_REPORT = """<?xml version="1.0" encoding="utf-8"?>
<testsuite name="OldChecks" tests="1"><testcase classname="toy.OldChecks" name="check_from_an_old_run">
<failure message="AssertionError()"/></testcase></testsuite>
"""
# TE-13: blank lines around bugs and between blocks aren't part of a bug's text; blank lines inside a block are.
# `partial` changes part of a line: a blank line kept after its new text would split the line. `inside` holds blank
# lines within its blocks, and the file ends with a blank line after its new text.
BLANKS = """# Blank lines here, and around each bug and block, are ignored.

=== partial
file: src/plants.py

--- old
    return days_since >=

--- new
    return days_since >


=== inside
file: src/plants.py
--- old
    return max(interval - days_since, 0)


def label
--- new
    return max(interval - days_since, 0) + 1


def label

"""


class DeliberateBugsTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory(prefix="phase-kit-test-")
        self.addCleanup(folder.cleanup)
        base = pathlib.Path(folder.name)
        self.repo, self.out, self.bugs = base / "toy", base / "out", base / "bugs.txt"
        (self.repo / "src").mkdir(parents=True)
        (self.repo / "src" / "plants.py").write_bytes(PLANTS.replace("\n", "\r\n").encode("utf-8"))
        # Written a minute ago, as a project's files usually are: a bug's write then never waits for the clock's
        # next second (TE-11), and only the restore after a quick command does.
        a_minute_ago = time.time() - 60
        os.utime(self.repo / "src" / "plants.py", (a_minute_ago, a_minute_ago))
        (self.repo / "run_tests.py").write_bytes(RUNNER.encode("utf-8"))
        (self.repo / "unit_tests").mkdir()
        (self.repo / "unit_tests" / "test_plants.py").write_bytes(UNIT_TESTS.encode("utf-8"))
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


class ResultsFile(DeliberateBugsTest):
    """P10 SPEC §4.3.2: results.txt, in the output folder, holds every line of the console as the run printed it
    (TE-14)."""

    def results(self):
        return (self.out / "results.txt").read_bytes().decode("utf-8")

    def test_it_holds_what_the_console_showed(self):
        result = self.run_bugs(CAUGHT, NOT_CAUGHT, NOT_ONCE, NO_FILE, SYNTAX)
        self.assertEqual(self.results(), result.stdout)
        # The first run, a line for each bug, the one under the caught bug, and the total.
        self.assertEqual(len(result.stdout.splitlines()), 8, result.stdout)
        self.assertIn("caught 1 of 5\n", self.results())

    def test_it_is_there_after_a_first_run_that_fails(self):
        edit(self.repo / "src" / "plants.py", "days_since >= interval", "days_since > interval")
        result = self.run_bugs(CAUGHT)
        self.assertEqual(self.results(), f"first run: FAILED (exit 1): the tests must pass before any bug; see "
                                         f"{self.out / 'first-run.log'}\n")
        self.assertEqual(self.results(), result.stdout)

    def test_a_second_run_starts_it_again(self):
        self.run_bugs(CAUGHT, NOT_CAUGHT)
        result = self.run_bugs(NO_FILE)
        self.assertEqual(self.results(), result.stdout)
        self.assertNotIn("not-caught", self.results())

    def test_it_is_utf_8_with_lf_line_endings(self):
        bug = CAUGHT.replace("    return days_since > interval", '    raise AssertionError("Pâté and jalapeños: 7 days")')
        python = shlex.quote(sys.executable.replace(os.sep, "/"))
        self.command = f"{python} -I -B -m unittest discover -s unit_tests"
        self.run_bugs(bug)
        data = (self.out / "results.txt").read_bytes()
        self.assertNotIn(b"\r", data)
        self.assertIn("test_needs_water_on_the_day: AssertionError: Pâté and jalapeños: 7 days\n".encode("utf-8"), data)

    def test_each_line_is_there_as_soon_as_it_is_printed(self):
        """A run that is cut short leaves what it had: the second bug's command reads the file as it is then."""
        copy = "import shutil; shutil.copy(r'%s', r'%s')" % (self.out / "results.txt", self.out.with_name("seen.txt"))
        python = shlex.quote(sys.executable.replace(os.sep, "/"))
        self.command += f" && {python} -I -c {shlex.quote(copy)}"
        result = self.run_bugs(CAUGHT, NOT_CAUGHT)
        self.assertEqual(self.out.with_name("seen.txt").read_bytes().decode("utf-8").splitlines(),
                         result.stdout.splitlines()[:3], result.stdout + result.stderr)

    def test_a_file_that_was_not_restored(self):
        """The run stops, and says where the original is: on the console's error output, and in results.txt."""
        # With the bug applied, a folder takes the file's place, so that nothing can write the file back.
        trap = ("import os, pathlib, sys\np = pathlib.Path('src/plants.py')\n"
                "if b'days_since > interval' in p.read_bytes():\n    os.remove(p)\n    p.mkdir()\n    sys.exit(1)\n")
        (self.repo / "trap.py").write_bytes(trap.encode("utf-8"))
        self.command = self.command.replace("run_tests.py", "trap.py")
        result = self.run_bugs(CAUGHT, NOT_CAUGHT)
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        original = self.out / "caught.original"
        self.assertEqual(result.stderr,
                         f"deliberate_bugs.py: src/plants.py NOT RESTORED: stopping; its original is {original}\n")
        self.assertEqual(self.results(), result.stdout + result.stderr)
        self.assertNotIn("not-caught", self.results())
        self.assertEqual(original.read_bytes(), self.before["src/plants.py"])

    def test_list_and_a_refused_run_write_nothing(self):
        self.bugs.write_bytes(CAUGHT.encode("utf-8"))
        run_script("deliberate_bugs.py", "list", str(self.bugs), cwd=self.repo)
        self.run_bugs("# Bugs to come.\n")
        self.assertEqual(sorted(p.name for p in self.repo.parent.rglob("results.txt")), [])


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


class FirstRun(DeliberateBugsTest):
    """SPEC §4.3.2: a run before any bug (TE-3), and --by-exit-code (TE-9)."""

    def test_a_passing_first_run_comes_first(self):
        result = self.run_bugs(CAUGHT)
        self.assertRegex(result.stdout.splitlines()[0], r"^first run: passed \(exit 0, \d+ s\)$")
        self.assertTrue((self.out / "first-run.log").is_file())

    def test_a_command_that_fails_before_any_bug_applies_no_bug(self):
        edit(self.repo / "src" / "plants.py", "days_since >= interval", "days_since > interval")
        self.before = self.snapshot()
        result = self.run_bugs(NOT_CAUGHT, NOT_ONCE)
        log = self.out / "first-run.log"
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertEqual(result.stdout.splitlines(),
                         [f"first run: FAILED (exit 1): the tests must pass before any bug; see {log}"])
        self.assertIn("check failed: check_needs_water", log.read_text(encoding="utf-8"))
        self.assertEqual(sorted(p.name for p in self.out.iterdir()), ["first-run.log", "results.txt"])
        self.assert_left_as_before()

    def test_by_exit_code_a_failing_command_without_tests_catches_a_bug(self):
        # A check without tests, as a type check would be: Python compiles the file, and writes no report.
        check = 'compile(open("src/plants.py", encoding="utf-8").read(), "plants.py", "exec")'
        command = f"{shlex.quote(sys.executable.replace(os.sep, '/'))} -I -B -c {shlex.quote(check)}"
        self.bugs.write_bytes((SYNTAX + NOT_CAUGHT).encode("utf-8"))
        result = run_script("deliberate_bugs.py", "run", str(self.bugs), str(self.out), command, "--by-exit-code",
                            cwd=self.repo)
        self.assertEqual(self.line(result, "syntax"), "syntax: caught by the exit code (exit 1); restored")
        self.assertEqual(self.line(result, "not-caught"), "not-caught: NOT CAUGHT; restored")
        self.assertIn("caught 1 of 2", result.stdout)
        self.assertEqual(result.returncode, 1)
        self.assert_left_as_before()

    def test_without_by_exit_code_a_failure_with_no_test_is_not_a_catch(self):
        result = self.run_bugs(SYNTAX)
        self.assertTrue(self.line(result, "syntax").startswith("syntax: failed with no failing test found (exit 1"))
        self.assertEqual(result.returncode, 1)
        self.assert_left_as_before()


class ExitCode(DeliberateBugsTest):
    """SPEC §4.2 and §4.3.6: 0 only when every bug was applied and caught (TE-5)."""

    def test_every_bug_caught_exits_0(self):
        result = self.run_bugs(CAUGHT)
        self.assertIn("caught 1 of 1", result.stdout)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_a_bug_not_caught_exits_1(self):
        result = self.run_bugs(CAUGHT, NOT_CAUGHT)
        self.assertIn("caught 1 of 2", result.stdout)
        self.assertEqual(result.returncode, 1)

    def test_a_bug_not_applied_exits_1(self):
        result = self.run_bugs(CAUGHT, NOT_ONCE)
        self.assertIn("caught 1 of 2", result.stdout)
        self.assertEqual(result.returncode, 1)


class OwnReports(DeliberateBugsTest):
    """SPEC §4.3.4: a bug is credited only with the reports its own run wrote or changed (TE-4)."""

    def test_a_bug_with_no_report_is_not_credited_with_the_previous_bugs_report(self):
        result = self.run_bugs(CAUGHT, NO_IMPORT)
        self.assertEqual(self.line(result, "caught"), "caught: caught by PlantChecks > check_needs_water; restored")
        self.assertTrue(self.line(result, "no-import").startswith("no-import: failed with no failing test found"))
        self.assertIn("SyntaxError", (self.out / "no-import.log").read_text(encoding="utf-8"))
        self.assert_left_as_before()

    def test_a_failing_report_left_from_an_old_run_is_not_credited(self):
        old = self.repo / "reports" / "old-run.xml"
        old.parent.mkdir()
        old.write_bytes(OLD_REPORT.encode("utf-8"))
        # Its time is in the future, so that only what the run changed, not timing, keeps it out.
        future = time.time() + 30
        os.utime(old, (future, future))
        result = self.run_bugs(NO_IMPORT)
        self.assertTrue(self.line(result, "no-import").startswith("no-import: failed with no failing test found"))
        self.assertNotIn("check_from_an_old_run", result.stdout)
        self.assert_left_as_before()


class Timestamps(DeliberateBugsTest):
    """SPEC §4.3.3: each write of a bug's file lands in a later whole second than the one before it (TE-11)."""

    def test_python_never_runs_a_bugs_bytecode_after_its_file_is_restored(self):
        plants = self.repo / "src" / "plants.py"
        # Written just now, so that the bug's write, not only the restore, can fall in the same second as the last.
        os.utime(plants, None)
        second_before = plants.stat().st_mtime_ns // 10**9
        # Without -B, Python writes bytecode for src/plants.py, which it trusts while the file's size and its
        # modification time in whole seconds are unchanged (FB-25). The command takes well under a second.
        python = shlex.quote(sys.executable.replace(os.sep, "/"))
        self.command = f"{python} -I run_tests.py"
        result = self.run_bugs(SAME_SIZE)
        after = subprocess.run([sys.executable, "-I", "run_tests.py"], cwd=str(self.repo), stdin=subprocess.DEVNULL,
                               capture_output=True, text=True)
        self.assertEqual(self.line(result, "flipped"),
                         "flipped: caught by PlantChecks > check_does_not_need_water; restored")
        self.assertEqual(self.line(result, "plus"), "plus: caught by PlantChecks > check_days_until_watering; restored")
        self.assertEqual(after.returncode, 0, "a run after the restore used a bug's bytecode:\n" + after.stdout)
        self.assertGreater(plants.stat().st_mtime_ns // 10**9, second_before)
        self.assertTrue(any((self.repo / "src" / "__pycache__").glob("plants.*.pyc")), "Python wrote no bytecode")
        files = {name: data for name, data in self.snapshot().items() if "__pycache__" not in name}
        self.assertEqual(files, self.before)


class ReadingFailures(DeliberateBugsTest):
    """SPEC §4.3.5: each catching test's first line (TE-6), files that didn't load (TE-7), class names that are file
    paths (TE-8), and unittest's lines, never its summary line (TE-12)."""

    def under(self, result, bug):
        """The indented lines under a bug's line."""
        lines = result.stdout.splitlines()
        start = lines.index(self.line(result, bug)) + 1
        found = []
        for line in lines[start:]:
            if not line.startswith("  "):
                break
            found.append(line)
        return found

    def test_each_catching_tests_first_line_from_junit(self):
        result = self.run_bugs(CAUGHT, NONE_MAX)
        self.assertEqual(self.under(result, "caught"),
                         ["  PlantChecks > check_needs_water: AssertionError: 7 days since, interval 7"])
        self.assertEqual(self.under(result, "none-max"), [
            "  PlantChecks > check_days_until_watering: TypeError: '>' not supported between instances of"
            " 'NoneType' and 'int'"])
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assert_left_as_before()

    def test_each_catching_tests_first_line_from_trx(self):
        self.command += " --trx"
        result = self.run_bugs(CAUGHT)
        self.assertEqual(self.line(result, "caught"), "caught: caught by toy.PlantChecks.check_needs_water; restored")
        self.assertEqual(self.under(result, "caught"),
                         ["  toy.PlantChecks.check_needs_water: AssertionError: 7 days since, interval 7"])
        self.assert_left_as_before()

    def test_a_timeout_is_shown_as_it_is(self):
        result = self.run_bugs(TIMEOUT)
        self.assertEqual(self.line(result, "timeout"),
                         "timeout: caught by PlantChecks > check_needs_water; PlantChecks > check_does_not_need_water;"
                         " restored")
        self.assertEqual(self.under(result, "timeout"), [
            "  PlantChecks > check_needs_water: TimeoutError: Test timed out in 5000ms.",
            "  PlantChecks > check_does_not_need_water: TimeoutError: Test timed out in 5000ms.",
        ])
        self.assert_left_as_before()

    def test_by_exit_code_still_shows_the_failing_tests(self):
        self.bugs.write_bytes(CAUGHT.encode("utf-8"))
        result = run_script("deliberate_bugs.py", "run", str(self.bugs), str(self.out), self.command,
                            "--by-exit-code", cwd=self.repo)
        self.assertEqual(self.line(result, "caught"), "caught: caught by the exit code (exit 1); restored")
        self.assertEqual(self.under(result, "caught"),
                         ["  PlantChecks > check_needs_water: AssertionError: 7 days since, interval 7"])

    def test_a_case_named_like_its_class_is_a_file_that_did_not_load(self):
        self.command += " --unloaded class"
        result = self.run_bugs(NO_IMPORT)
        self.assertEqual(self.line(result, "no-import"),
                         "no-import: failed with no failing test found (exit 1; a file didn't load: toy.PlantChecks;"
                         f" see {self.out / 'no-import.log'}); restored")
        self.assertEqual(self.under(result, "no-import"), [])
        self.assertEqual(result.returncode, 1)
        self.assert_left_as_before()

    def test_a_case_named_by_a_file_path_is_a_file_that_did_not_load(self):
        self.command += " --unloaded path"
        result = self.run_bugs(NO_IMPORT)
        self.assertEqual(self.line(result, "no-import"),
                         "no-import: failed with no failing test found (exit 1; a file didn't load:"
                         f" checks/plant_checks.py; see {self.out / 'no-import.log'}); restored")
        self.assert_left_as_before()

    def test_a_class_name_that_is_a_file_path_keeps_its_files_name(self):
        command = self.command
        for number, classname in enumerate(("checks/plant_checks.test.py", "checks\\plant_checks.test.py")):
            with self.subTest(classname=classname):
                self.out = self.out.with_name(f"out-{number}")
                self.command = f"{command} --classname {shlex.quote(classname)}"
                result = self.run_bugs(CAUGHT)
                self.assertEqual(self.line(result, "caught"),
                                 "caught: caught by plant_checks.test.py > check_needs_water; restored")
                self.assert_left_as_before()

    def test_unittest_for_real(self):
        # Python's own unittest, as this Python writes its lines: FAIL: and ERROR: name each failing test, a
        # subtest's parameters follow the brackets, and FAILED (failures=1) names none.
        python = shlex.quote(sys.executable.replace(os.sep, "/"))
        self.command = f"{python} -I -B -m unittest discover -s unit_tests"
        flipped = SAME_SIZE.split("=== plus")[0]
        result = self.run_bugs(CAUGHT, flipped, NONE_MAX, NO_IMPORT)
        self.assertEqual(self.line(result, "caught"), "caught: caught by PlantTest > test_needs_water_on_the_day; restored")
        self.assertEqual(self.under(result, "caught"), [
            "  PlantTest > test_needs_water_on_the_day: AssertionError: False is not true : 7 days since, interval 7"])
        self.assertEqual(self.line(result, "flipped"),
                         "flipped: caught by PlantTest > test_does_not_need_water_before_the_day; restored")
        self.assertEqual(self.under(result, "flipped"),
                         ["  PlantTest > test_does_not_need_water_before_the_day: AssertionError: True is not false"])
        self.assertEqual(self.line(result, "none-max"), "none-max: caught by PlantTest > test_days_until_watering; restored")
        self.assertEqual(self.under(result, "none-max"), [
            "  PlantTest > test_days_until_watering: TypeError: '>' not supported between instances of 'NoneType'"
            " and 'int'"])
        self.assertEqual(self.line(result, "no-import"),
                         "no-import: failed with no failing test found (exit 1; a file didn't load: test_plants;"
                         f" see {self.out / 'no-import.log'}); restored")
        self.assertNotIn("(failures=", result.stdout)
        self.assertNotIn("(errors=", result.stdout)
        self.assertEqual(result.returncode, 1)
        self.assert_left_as_before()

    def test_unittest_tests_with_a_description(self):
        # unittest prints a test's description, its docstring's first line, before the traceback's dashed line
        # (FB-29): for a failure, for each failed subtest and for an error.
        (self.repo / "unit_tests" / "test_plants.py").write_bytes(DOCUMENTED_TESTS.encode("utf-8"))
        self.before = self.snapshot()
        python = shlex.quote(sys.executable.replace(os.sep, "/"))
        self.command = f"{python} -I -B -m unittest discover -s unit_tests"
        flipped = SAME_SIZE.split("=== plus")[0]
        result = self.run_bugs(CAUGHT, flipped, NONE_MAX)
        self.assertEqual(self.under(result, "caught"), [
            "  DocumentedTest > test_needs_water_on_the_day: AssertionError: False is not true : 7 days since, interval 7",
            "  LongDescriptionTest > test_needs_water_on_the_day: AssertionError: False is not true : still 7 days since"])
        self.assertEqual(self.under(result, "flipped"), [
            "  DocumentedTest > test_does_not_need_water_before_the_day: AssertionError: True is not false"])
        self.assertEqual(self.under(result, "none-max"), [
            "  DocumentedTest > test_days_until_watering: TypeError: '>' not supported between instances of 'NoneType'"
            " and 'int'"])
        self.assertNotIn("(no message)", result.stdout)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assert_left_as_before()

    def test_a_unittest_failure_in_the_systems_own_encoding(self):
        # F31: on Windows, Python writes its output to a file in the ANSI code page, such as cp1252, and -I ignores
        # PYTHONIOENCODING. A failure's first line keeps its letters wherever the tests run, and in UTF-8 too.
        python = shlex.quote(sys.executable.replace(os.sep, "/"))
        bug = CAUGHT.replace("    return days_since > interval",
                             '    raise AssertionError("Pâté and jalapeños: 7 days")')
        for number, option in enumerate(("", "-X utf8 ")):
            with self.subTest(option=option):
                self.out = self.out.with_name(f"out-{number}")
                self.command = f"{python} -I -B {option}-m unittest discover -s unit_tests"
                result = self.run_bugs(bug)
                self.assertEqual(self.under(result, "caught"), [
                    "  PlantTest > test_does_not_need_water_before_the_day: AssertionError: Pâté and jalapeños: 7 days",
                    "  PlantTest > test_needs_water_on_the_day: AssertionError: Pâté and jalapeños: 7 days"])
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                self.assert_left_as_before()

    def test_a_unittest_failure_without_its_traceback_takes_no_other_ones(self):
        (self.repo / "cut_log.py").write_bytes(CUT_LOG.encode("utf-8"))
        self.before = self.snapshot()
        self.command = self.command.replace("run_tests.py", "cut_log.py")
        result = self.run_bugs(CAUGHT)
        self.assertEqual(self.under(result, "caught"), [
            "  CutTest > test_cut: (no message)",
            "  CutTest > test_whole: AssertionError: the second failure's own line",
            "  CutTest > test_last: (no message)"])
        self.assert_left_as_before()

    def test_a_long_first_line_is_cut_at_160_characters(self):
        long_message = "x" * 200
        bug = CAUGHT.replace("    return days_since > interval",
                             f"    raise AssertionError({long_message!r})")
        result = self.run_bugs(bug)
        cut = ("AssertionError: " + long_message)[:160]
        self.assertEqual(self.under(result, "caught"),
                         [f"  PlantChecks > check_needs_water: {cut}", f"  PlantChecks > check_does_not_need_water: {cut}"])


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

    def test_blank_lines_that_end_a_block_are_not_part_of_the_bug(self):
        # The command prints the file first, so each bug's log shows the file as the bug left it.
        self.command = "cat src/plants.py && " + self.command
        result = self.run_bugs(BLANKS)
        self.assertEqual(self.line(result, "partial"), "partial: caught by PlantChecks > check_needs_water; restored")
        self.assertEqual(self.line(result, "inside"),
                         "inside: caught by PlantChecks > check_days_until_watering; restored")
        self.assertIn(b"    return days_since > interval\r\n\r\n\r\ndef days_until_watering",
                      (self.out / "partial.log").read_bytes())
        self.assertIn(b"    return max(interval - days_since, 0) + 1\r\n\r\n\r\ndef label(name, place):",
                      (self.out / "inside.log").read_bytes())
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assert_left_as_before()

    def test_a_bugs_file_with_no_bug_is_refused(self):
        result = self.run_bugs("# Bugs to come.\n\n")
        self.assertEqual(result.returncode, 1)
        self.assertIn("no bugs in", result.stderr)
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
