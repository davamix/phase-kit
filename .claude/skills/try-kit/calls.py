#!/usr/bin/env python3
"""Lists the tool calls of a try's session that name a word, with what each returned, from the session's transcript.

    python -I .claude/skills/try-kit/calls.py <folder> <word> [--width N]

<folder> is the scratch project that the session worked in; it needn't exist any more. Claude Code keeps the
folder's transcripts in ~/.claude/projects/<the folder's path, each character that isn't a letter or a digit a
hyphen>/, one .jsonl file per session. <folder> may also be that transcripts folder itself. Every call whose input
names <word> is printed, with its tool and input, then what it returned: a refusal shows there, which the session's
report may only sum up. --width cuts each line to N characters (default 400; 0 for whole lines).

Exit code: 0, or 2 when no transcript is found. Standard library only; Python 3.9 or later.
"""
import argparse
import json
import pathlib
import re
import sys


def transcripts(folder):
    """The transcripts folder of a project folder, or the folder itself if it holds transcripts."""
    if folder.is_dir() and any(folder.glob("*.jsonl")):
        return folder
    name = re.sub(r"[^A-Za-z0-9]", "-", str(folder.resolve()))
    return pathlib.Path.home() / ".claude" / "projects" / name


def main(argv):
    parser = argparse.ArgumentParser(prog="calls.py", description="A try's tool calls that name a word.")
    parser.add_argument("folder", type=pathlib.Path)
    parser.add_argument("word")
    parser.add_argument("--width", type=int, default=400, help="cut each line to N characters; 0 for whole lines")
    args = parser.parse_args(argv)
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="replace")

    found = transcripts(args.folder)
    paths = sorted(found.glob("*.jsonl")) if found.is_dir() else []
    if not paths:
        print(f"calls.py: no transcript in {found}", file=sys.stderr)
        return 2

    def cut(text):
        text = " ".join(text.split())
        return text if args.width <= 0 or len(text) <= args.width else text[: args.width] + " …"

    for path in paths:
        print(f"== {path.name}")
        calls = set()
        for line in path.open(encoding="utf-8", errors="replace"):
            try:
                entry = json.loads(line)
            except ValueError:
                continue
            content = (entry.get("message") or {}).get("content")
            for part in content if isinstance(content, list) else []:
                if not isinstance(part, dict):
                    continue
                if part.get("type") == "tool_use":
                    given = json.dumps(part.get("input"), ensure_ascii=False)
                    if args.word in given:
                        calls.add(part.get("id"))
                        print(cut(f"CALL {part.get('name')} {given}"))
                elif part.get("type") == "tool_result" and part.get("tool_use_id") in calls:
                    result = part.get("content")
                    if isinstance(result, list):
                        result = " ".join(str(item.get("text", item)) if isinstance(item, dict) else str(item)
                                          for item in result)
                    print(cut(f"  -> {result}"))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
