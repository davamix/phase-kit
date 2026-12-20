#!/usr/bin/env python3
"""Makes a local copy of a GitHub repository, at a chosen moment, whose pushes stay on this PC.

    python -I .claude/skills/try-kit/copy.py <owner/repo> <folder> [--main <commit>] [--branch <name>=<commit>]...
                                             [--delete <branch or tag>]...

<folder> is the new project, outside this repository, and <folder>.git the copy it pulls from and pushes to, as origin.
GitHub is a second remote, github, for gh to find the repository by; its push address leads nowhere. --main and
--branch move a branch of the copy, or make it, and --delete takes away a branch or a tag that didn't exist yet at that
moment. A commit of a pull request whose branch is gone is there too. A commit needs no full SHA.

Only git's pushes stay here: gh pr merge, gh release create and the like still change the repository on GitHub.

Exit code: 0, or 2 when it can't make the copy. Standard library only; Python 3.9 or later. Run it with -I, as every
script here: the standard library has a module called copy too.
"""
import argparse
import pathlib
import re
import shutil
import subprocess
import sys

CHECKOUT = pathlib.Path(__file__).resolve().parents[3]


class Problem(Exception):
    pass


def main(argv):
    parser = argparse.ArgumentParser(prog="copy.py", description="A local copy of a GitHub repository.")
    parser.add_argument("repository", help="owner/repo, or an address that git can clone")
    parser.add_argument("folder", type=pathlib.Path)
    parser.add_argument("--main", metavar="COMMIT", help="where main is")
    parser.add_argument("--branch", action="append", default=[], metavar="NAME=COMMIT", help="where a branch is")
    parser.add_argument("--delete", action="append", default=[], metavar="NAME", help="a branch or a tag to leave out")
    args = parser.parse_args(argv)
    try:
        make(args)
    except Problem as problem:
        print(f"copy.py: {problem}", file=sys.stderr)
        return 2
    return 0


def make(args):
    git = shutil.which("git")
    if git is None:
        raise Problem("git isn't on PATH")

    def run(*arguments):
        done = subprocess.run([git, *map(str, arguments)], stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                              encoding="utf-8", errors="replace")
        if done.returncode:
            raise Problem(f"git {' '.join(map(str, arguments))}\n{done.stderr.strip()}")
        return done.stdout.strip()

    folder = args.folder.resolve()
    origin = folder.with_name(folder.name + ".git")
    if folder == CHECKOUT or CHECKOUT in folder.parents:
        raise Problem("a try works on a scratch project, outside this repository")
    for place in (folder, origin):
        if place.exists():
            raise Problem(f"{place} is there already")
    wanted = [("main", args.main)] if args.main else []
    for pair in args.branch:
        name, equals, commit = pair.partition("=")
        if not (name and equals and commit):
            raise Problem(f"--branch {pair}: it takes <name>=<commit>")
        wanted.append((name, commit))

    address = args.repository
    if re.fullmatch(r"[\w.-]+/[\w.-]+", address):
        address = f"https://github.com/{address}.git"
    run("clone", "--quiet", "--mirror", address, origin)
    run("-C", origin, "remote", "remove", "origin")
    try:
        # Every commit is looked up before a branch moves: a commit can be given as a branch's name.
        moves = [(name, run("-C", origin, "rev-parse", "--verify", f"{commit}^{{commit}}")) for name, commit in wanted]
        for name, commit in moves:
            run("-C", origin, "update-ref", f"refs/heads/{name}", commit)
        for name in args.delete:
            found = run("-C", origin, "for-each-ref", "--format=%(refname)", f"refs/heads/{name}", f"refs/tags/{name}")
            exact = [ref for ref in found.splitlines() if ref in (f"refs/heads/{name}", f"refs/tags/{name}")]
            if not exact:
                raise Problem(f"--delete {name}: there is no such branch or tag")
            for ref in exact:
                run("-C", origin, "update-ref", "-d", ref)
        # LF files whatever this PC's git says: a script's commit would otherwise hold CRLF ones, which conflict later.
        run("clone", "--quiet", "-c", "core.autocrlf=false", origin, folder)
        run("-C", folder, "remote", "add", "github", address)
        run("-C", folder, "remote", "set-url", "--push", "github", "no-push://nowhere")
    except Problem as problem:
        raise Problem(f"{problem}\nDelete {origin}, and {folder} if it is there, before trying again.") from None

    print(f"{folder}: on {run('-C', folder, 'branch', '--show-current')}, pushes to {origin}")
    print(run("-C", origin, "for-each-ref", "--format=%(refname:short) %(objectname:short) %(subject)",
              "refs/heads", "refs/tags"))


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
