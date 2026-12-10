"""Runs unittest discovery and prints "FAILED <test id>" for each failing test, a console line deliberate_bugs.py
reads. Exits 1 unless the run was successful. Usage: python -I unittest_report.py <start folder> <pattern>"""
import io
import sys
import unittest

suite = unittest.TestLoader().discover(sys.argv[1], pattern=sys.argv[2])
result = unittest.TextTestRunner(stream=io.StringIO(), verbosity=0).run(suite)
for test, _ in result.failures + result.errors:
    print("FAILED", test.id())
for test in result.unexpectedSuccesses:
    print("FAILED", test.id(), "- unexpected success")
print(f"ran {result.testsRun}, failed {len(result.failures)}, errors {len(result.errors)}")
sys.exit(0 if result.wasSuccessful() else 1)
