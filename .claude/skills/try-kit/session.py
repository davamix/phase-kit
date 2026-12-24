#!/usr/bin/env python3
"""Runs one try of the kit being built in a new Claude Code session, which loads this checkout's kit.

    python -I .claude/skills/try-kit/session.py <folder> <prompt file> [--github] [--continue] [--max-turns N]
        [--allow '<tool>']...

<folder> is the scratch project the session works in, outside this repository. The session's report goes beside the
prompt file, as <prompt>.out, and its errors as <prompt>.err. The session may edit files, and run git and python;
--github adds gh, and --allow adds another tool, such as 'Bash(npm *)'. --continue takes up the folder's last session.
--max-turns ends the session after N turns, with an exit code that isn't 0: enough to see which skill starts.

Exit code: the session's own, or 2 when it can't start. Standard library only; Python 3.9 or later.
"""
import argparse
import pathlib
import shutil
import subprocess
import sys
import time

CHECKOUT = pathlib.Path(__file__).resolve().parents[3]
KIT = CHECKOUT / "plugins" / "phase-kit"


def main(argv):
    parser = argparse.ArgumentParser(prog="session.py", description="One try of the kit in a new session.")
    parser.add_argument("folder", type=pathlib.Path)
    parser.add_argument("prompt", type=pathlib.Path)
    parser.add_argument("--github", action="store_true", help="let the session run gh")
    parser.add_argument("--continue", dest="resume", action="store_true", help="take up the folder's last session")
    parser.add_argument("--allow", action="append", default=[], metavar="TOOL", help="another tool it may use")
    parser.add_argument("--max-turns", type=int, metavar="N", help="end the session after N turns")
    args = parser.parse_args(argv)

    folder, prompt = args.folder.resolve(), args.prompt.resolve()
    claude = shutil.which("claude")
    problem = None
    if claude is None:
        problem = "claude isn't on PATH"
    elif not folder.is_dir():
        problem = f"{folder} isn't a folder"
    elif folder == CHECKOUT or CHECKOUT in folder.parents:
        problem = "a try works on a scratch project, outside this repository"
    elif not prompt.is_file() or not prompt.read_text(encoding="utf-8").strip():
        problem = f"{prompt} isn't a file with a prompt in it"
    if problem:
        print(f"session.py: {problem}", file=sys.stderr)
        return 2

    kit = KIT.as_posix()
    tools = ["Bash(git *)", "Bash(python *)", "Bash(python3 *)"] + (["Bash(gh *)"] if args.github else []) + args.allow
    command = [claude, "-p", "--plugin-dir", kit, "--add-dir", kit, "--permission-mode", "acceptEdits"]
    command += ["--continue"] if args.resume else []
    command += ["--max-turns", str(args.max_turns)] if args.max_turns else []
    command += ["--allowedTools", *tools]
    report, errors = prompt.with_suffix(".out"), prompt.with_suffix(".err")
    began = time.monotonic()
    print(f"{prompt.stem}: started {time.strftime('%H:%M:%S')} in {folder}", flush=True)
    # The prompt goes in on standard input: it can hold quotes and several lines, and nothing is left to wait for.
    with prompt.open("rb") as given, report.open("wb") as out, errors.open("wb") as err:
        code = subprocess.run(command, cwd=folder, stdin=given, stdout=out, stderr=err).returncode
    print(f"{prompt.stem}: exit {code} after {(time.monotonic() - began) / 60:.1f} min; "
          f"report {report} ({report.stat().st_size} bytes)")
    if errors.stat().st_size:
        print(f"{prompt.stem}: errors in {errors}")
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
