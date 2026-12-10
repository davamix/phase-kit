"""Helpers shared by the tests. The tests run the kit's scripts as users do: as subprocesses, with `python -I`
(P1-D1). Standard library only; Python 3.9 or later."""
import pathlib
import subprocess
import sys

from sample_project import KIT  # plugins/phase-kit, defined once


def script(name):
    """The path of one of the kit's scripts: plugins/phase-kit/scripts/<name>."""
    return KIT / "scripts" / name


def run_script(name, *args, cwd, timeout=120):
    """Runs a kit script with this Python, in isolated mode, in cwd. Returns the CompletedProcess, with text output
    (stdout and stderr apart), whatever its exit code."""
    return subprocess.run(
        [sys.executable, "-I", str(script(name)), *args],
        cwd=str(cwd), stdin=subprocess.DEVNULL, capture_output=True,
        text=True, encoding="utf-8", errors="replace", timeout=timeout,
    )


def edit(path, old, new):
    """Replaces old with new in a file, keeping its line endings. old must occur exactly once."""
    path = pathlib.Path(path)
    text = path.read_bytes().decode("utf-8")
    if "\r\n" in text:
        old, new = old.replace("\n", "\r\n"), new.replace("\n", "\r\n")
    count = text.count(old)
    if count != 1:
        raise AssertionError(f"{path.name}: expected {old!r} once, found it {count} times")
    path.write_bytes(text.replace(old, new).encode("utf-8"))
