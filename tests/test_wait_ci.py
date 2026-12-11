"""Tests for wait_ci.py. Each test makes a toy repository with one commit, in a temporary folder, and puts a
stand-in for gh first on PATH (P2-D5): `gh` on Linux and macOS, `gh.cmd` on Windows, both starting gh_stub.py. The
stand-in answers each `gh run list` with the next state of states.json, repeating the last, and records its calls.
The real gh is never started, and nothing uses the network."""
import json
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile
import unittest

from support import script

STUB = '''"""A stand-in for gh: answers with the next state of states.json, repeating the last, and records each call."""
import json
import pathlib
import sys

here = pathlib.Path(__file__).resolve().parent
states = json.loads((here / "states.json").read_text(encoding="utf-8"))
calls = here / "calls.txt"
with open(calls, "a", encoding="utf-8") as log:
    log.write(" ".join(sys.argv[1:]) + "\\n")
count = len(calls.read_text(encoding="utf-8").splitlines())
state = states[min(count, len(states)) - 1]
if isinstance(state, dict):
    print(state["error"], file=sys.stderr)
    sys.exit(1)
print(json.dumps(state))
'''


def run(run_id, workflow="CI", status="completed", conclusion="success"):
    """One run as `gh run list --json databaseId,workflowName,status,conclusion` gives it."""
    return {"databaseId": run_id, "workflowName": workflow, "status": status,
            "conclusion": conclusion if status == "completed" else ""}


class WaitCiTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory(prefix="phase-kit-test-")
        self.addCleanup(folder.cleanup)
        base = pathlib.Path(folder.name)
        self.repo, self.stub = base / "toy", base / "stub"
        self.repo.mkdir()
        self.stub.mkdir()
        git = shutil.which("git")
        for command in (["init", "-q"],
                        ["-c", "user.name=Plant Water", "-c", "user.email=plants@example.invalid",
                         "commit", "-q", "--allow-empty", "-m", "Water the fern"]):
            subprocess.run([git, *command], cwd=str(self.repo), check=True, stdin=subprocess.DEVNULL,
                           capture_output=True)
        self.sha = subprocess.run([git, "rev-parse", "HEAD"], cwd=str(self.repo), check=True, capture_output=True,
                                  text=True).stdout.strip()
        (self.stub / "gh_stub.py").write_text(STUB, encoding="utf-8")
        if os.name == "nt":
            (self.stub / "gh.cmd").write_text(f'@"{sys.executable}" -I "%~dp0gh_stub.py" %*\r\n', encoding="utf-8")
        else:
            gh = self.stub / "gh"
            gh.write_text(f'#!/bin/sh\nexec "{sys.executable}" -I "$(dirname "$0")/gh_stub.py" "$@"\n',
                          encoding="utf-8")
            gh.chmod(0o755)

    def wait(self, states, *args, timeout="5"):
        """Runs wait_ci.py in the toy repository, polling every 0.05 s, with the stand-in answering these states."""
        (self.stub / "states.json").write_text(json.dumps(states), encoding="utf-8")
        env = dict(os.environ)
        env["PATH"] = str(self.stub) + os.pathsep + env.get("PATH", "")
        return subprocess.run(
            [sys.executable, "-I", str(script("wait_ci.py")), *args, "--interval", "0.05", "--timeout", timeout],
            cwd=str(self.repo), env=env, stdin=subprocess.DEVNULL, capture_output=True,
            text=True, encoding="utf-8", errors="replace", timeout=60,
        )

    def calls(self):
        path = self.stub / "calls.txt"
        return path.read_text(encoding="utf-8").splitlines() if path.exists() else []

    def test_every_run_passes(self):
        result = self.wait([[run(101), run(102, "Docs", conclusion="skipped")]])
        self.assertEqual(result.stdout.splitlines(), [
            f"run 101 (CI) for {self.sha[:7]}: success",
            f"run 102 (Docs) for {self.sha[:7]}: skipped",
            "CI exit=0",
        ])
        self.assertEqual(result.returncode, 0)
        self.assertEqual(self.calls()[0], f"run list --commit {self.sha} --json databaseId,workflowName,status,conclusion")
        self.assertGreaterEqual(len(self.calls()), 2, "the list is read once more after the first run appears")

    def test_a_run_that_fails(self):
        result = self.wait([[run(101), run(102, "Lint", conclusion="failure")]])
        self.assertEqual(result.stdout.splitlines(), [
            f"run 101 (CI) for {self.sha[:7]}: success",
            f"run 102 (Lint) for {self.sha[:7]}: failure",
            "see why with: gh run view 102 --log-failed",
            "CI exit=1",
        ])
        self.assertEqual(result.returncode, 1)

    def test_a_cancelled_run_is_a_failure(self):
        result = self.wait([[run(101, conclusion="cancelled")]])
        self.assertIn(f"run 101 (CI) for {self.sha[:7]}: cancelled", result.stdout)
        self.assertEqual(result.returncode, 1)

    def test_no_run_before_the_timeout(self):
        result = self.wait([[]], timeout="0.3")
        lines = result.stdout.splitlines()
        self.assertEqual(lines[-1], "CI exit=2")
        self.assertIn(f"no CI run for {self.sha[:7]} after 0.3 seconds: is a pull request open for this branch, and"
                      " does CI run on it?", lines)
        self.assertEqual(result.returncode, 2)
        self.assertGreaterEqual(len(self.calls()), 2, "it polls until the timeout")

    def test_a_failing_gh_counts_as_no_run_and_its_message_is_shown(self):
        result = self.wait([{"error": "error connecting to api.github.com"}], timeout="0.3")
        self.assertIn("gh said: error connecting to api.github.com", result.stdout)
        self.assertEqual(result.stdout.splitlines()[-1], "CI exit=2")
        self.assertEqual(result.returncode, 2)

    def test_a_run_in_progress_is_waited_for(self):
        result = self.wait([[run(101, status="queued")], [run(101, status="in_progress")],
                            [run(101, status="in_progress")], [run(101)]])
        self.assertEqual(result.stdout.splitlines(), [f"run 101 (CI) for {self.sha[:7]}: success", "CI exit=0"])
        self.assertGreaterEqual(len(self.calls()), 4)

    def test_a_workflow_that_registers_late_is_waited_for(self):
        # The first poll lists one finished run; the second workflow of the same push shows up only on the next.
        result = self.wait([[run(101)], [run(101), run(102, "Lint", status="in_progress")],
                            [run(101), run(102, "Lint", conclusion="failure")]])
        self.assertEqual(result.stdout.splitlines(), [
            f"run 101 (CI) for {self.sha[:7]}: success",
            f"run 102 (Lint) for {self.sha[:7]}: failure",
            "see why with: gh run view 102 --log-failed",
            "CI exit=1",
        ])
        self.assertEqual(result.returncode, 1)

    def test_a_commit_that_does_not_exist(self):
        result = self.wait([[run(101)]], "no-such-commit")
        self.assertEqual(result.stdout.splitlines(), ["no commit no-such-commit in this repository", "CI exit=2"])
        self.assertEqual(result.returncode, 2)
        self.assertEqual(self.calls(), [], "gh shouldn't be asked about a commit that doesn't exist")

    def test_a_commit_given_by_name(self):
        result = self.wait([[run(101)]], "HEAD")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn(f"--commit {self.sha} ", self.calls()[0])


if __name__ == "__main__":
    unittest.main()
