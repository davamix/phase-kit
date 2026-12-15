#!/usr/bin/env python3
"""Builds the sample project that the tests and the `try-kit` skill start from: Plant Water, an invented app that
reminds you to water your plants, as a phase-kit project made from the kit's templates (P1-D2). Its data is
invented (NF-5). It passes check_docs.py with no error and no warning.

    python3 -I tests/sample_project.py <folder>

As a module, from the tests: build(root, crlf=False). The builder keeps each template's text and structure, and
fills in only header rows, the tables under given headings and the placeholders. When a template no longer has what
it fills in, it stops with TemplateChanged, naming the template: update the builder to match.

Standard library only; Python 3.9 or later.
"""
import pathlib
import re
import shutil
import subprocess
import sys

REPO = pathlib.Path(__file__).resolve().parent.parent
KIT = REPO / "plugins" / "phase-kit"
TEMPLATES = KIT / "templates"
NAME = "Plant Water"
DATE = "2026-03-14"
HEADING = re.compile(r"^(#{1,6})\s+(.*?)\s*$")
FENCE = re.compile(r"^\s{0,3}(```|~~~)")


class TemplateChanged(Exception):
    """A template no longer has what the builder fills in."""


class Template:
    """A template's text, with LF line endings, and the edits the builder makes to it."""

    def __init__(self, name):
        self.name = name
        self.text = (TEMPLATES / name).read_text(encoding="utf-8").replace("\r\n", "\n")

    def fail(self, message):
        raise TemplateChanged(f"templates/{self.name}: {message}")

    def placeholders(self, mapping):
        """Replaces every occurrence of each placeholder, if any."""
        for old, new in mapping.items():
            self.text = self.text.replace(old, new)

    def sub(self, pattern, new):
        """Replaces the one line that matches pattern with the text new, taken literally."""
        text, count = re.subn(pattern, lambda _: new, self.text, flags=re.M)
        if count != 1:
            self.fail(f"expected one line matching {pattern!r}, found {count}")
        self.text = text

    def header(self, key, value):
        """Sets the value of a header table's row: | **key** | value |."""
        self.sub(rf"^\| \*\*{re.escape(key)}\*\* \|.*\|$", f"| **{key}** | {value} |")

    def _table(self, heading):
        """(lines, index of the table's header line, index after its last row) of the first table under heading."""
        lines = self.text.split("\n")
        in_fence, start = False, None
        for i, line in enumerate(lines):
            if FENCE.match(line):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            match = HEADING.match(line)
            if start is None:
                if match and match.group(2) == heading:
                    start = i
            elif match:
                break
            elif line.startswith("|"):
                end = i
                while end < len(lines) and lines[end].startswith("|"):
                    end += 1
                return lines, i, end
        self.fail(f"no table under the heading '{heading}'" if start is not None else f"no heading '{heading}'")

    def table(self, heading, rows):
        """Replaces the rows of the first table under heading. Each row is a list with one cell per column."""
        lines, head, end = self._table(heading)
        self.text = "\n".join(lines[: head + 2] + self._rows(heading, lines[head], rows) + lines[end:])

    def add_section(self, after, heading_line, rows):
        """Adds a section after the table under the heading `after`, with a table like that one's and rows."""
        lines, head, end = self._table(after)
        block = ["", heading_line, ""] + lines[head : head + 2] + self._rows(heading_line, lines[head], rows)
        self.text = "\n".join(lines[:end] + block + lines[end:])

    def _rows(self, heading, header_line, rows):
        columns = len(header_line.strip().strip("|").split("|"))
        for row in rows:
            if len(row) != columns:
                self.fail(f"the table under '{heading}' has {columns} columns, the builder gives {len(row)}: {row}")
        return ["| " + " | ".join(row) + " |" for row in rows]


def claude_md():
    t = Template("PROJECT_CLAUDE.md")
    t.placeholders({"<Project>": NAME, "<project>": NAME})
    about = f"{NAME} is an invented app that reminds you to water your plants: the phase-kit tests' sample project."
    t.text = re.sub(r"^<One paragraph:.*>$", lambda _: about, t.text, flags=re.M)
    t.sub(r"^\*\*Status:\*\* No release yet: <X\.Y\.Z> is being built\..*$",
          "**Status:** No release yet: 1.0.0 is being built. The phases' status is in plan §5.1.")
    t.sub(r"^- \*\*Review gates:\*\*.*$", "- **Review gates:** spec, plan, pr")
    return t.text


def kit_feedback():
    """The kit feedback file, as project-init writes it: the sample's CLAUDE.md keeps the template's
    `Kit feedback: on` (P5-D13)."""
    t = Template("PHASE_KIT_FEEDBACK.md")
    t.placeholders({"<Project>": NAME})
    return t.text


REQUIREMENTS = {
    "PL-1": "A plant has a name, a place and a watering interval in days.",
    "PL-2": "The plant list shows each plant with the days until its next watering.",
    "PL-3": "An archived plant gets no reminders.",
    "WT-1": "Watering a plant records the date and restarts its interval.",
    "WT-2": "A watering can record the amount of water, in millilitres.",
    "NF-1": "A reminder arrives within a minute of its time, offline too.",
}


def requirement_rows(ids, sources):
    return [[i, REQUIREMENTS[i], source] for i, source in zip(ids, sources)]


def specification():
    t = Template("SPECIFICATION.md")
    t.placeholders({"<Project>": NAME, "<project>": NAME})
    t.header("Status", "v0.3, draft for review")
    t.header("Last updated", DATE)
    t.table("4.1 Glossary", [
        ["**Plant**", "A plant the user looks after, in one place of the home."],
        ["**Watering**", "One time the user watered a plant."],
    ])
    t.table("5. Functional requirements", [["`PL`", "§5.1 Plants"], ["`WT`", "§5.2 Watering"]])
    t.table("5.1 <Area>", requirement_rows(["PL-1", "PL-2", "PL-3"], ["Requested", "Agreed", "Assumed"]))
    t.sub(r"^### 5\.1 <Area>$", "### 5.1 Plants")
    t.add_section("5.1 Plants", "### 5.2 Watering", requirement_rows(["WT-1", "WT-2"], ["Requested", "Proposed"]))
    t.table("6. User interface", [["Plant list", "Every plant and its next watering.", "Add a plant, water a plant"]])
    t.table("7. Non-functional requirements", requirement_rows(["NF-1"], ["Requested"]))
    t.table("8. Open questions", [["Q2", "Does a reminder repeat when the plant isn't watered?", "Yes, once a day."]])
    t.table("9.1 Answered questions", [["Q1", "The unit for the amount of water", "Assumed: millilitres, in `WT-2`."]])
    t.table("9.2 Discarded proposals", [["PL-4", "A photo of each plant.", "Not needed for the first release."]])
    t.table("11. Change log", [
        ["0.3", DATE, "`WT-2` proposed. New question Q2."],
        ["0.2", DATE, "Q1 answered. `PL-4` discarded."],
        ["0.1", DATE, "First draft, from the brief."],
    ])
    return t.text


PHASES = [
    # phase, folder name, name, status in the plan, depends on
    ("P1", "foundation", "Foundation", "Done", "—"),
    ("P2", "watering", "Watering", "In progress", "P1"),
    ("P3", "reminders", "Reminders", "Planned", "P2"),
]


def plan():
    t = Template("IMPLEMENTATION_PLAN.md")
    t.placeholders({"<Project>": NAME, "<project>": NAME})
    t.header("Status", "v0.2, agreed")
    t.header("Last updated", DATE)
    t.header("Based on", "[SPECIFICATION.md](SPECIFICATION.md) v0.3")
    t.table("1.1 Technical decisions", [
        ["D-1", "Reminders are scheduled with the system's alarm service.", "They must arrive while the app is closed (`NF-1`)."],
        ["D-2", "The plants are kept in a local database.", "No account and no network (`PL-1`)."],
    ])
    t.table("5.1 Overview", [[p, name, f"`docs/phases/{p}-{slug}/`", "1.0", deps, status]
                             for p, slug, name, status, deps in PHASES])
    t.table("5.3 Requirement coverage", [
        ["`PL-1`–`PL-3`", "P1"],
        ["`WT-1`, `WT-2`", "P2"],
        ["`NF-1`", "P3"],
    ])
    t.table("5.4 Pending wiring", [
        ["W-1", "P1", "P2", "The plant list opens the watering screen.", "Done (P2)"],
        ["W-2", "P2", "P3", "Reminders use each plant's next watering date.", "Open"],
    ])
    t.table("7. Skills and context", [["SK-1", "`run-app`", "Builds the app and starts it on the emulator.", "Done (P1)"]])
    t.table("9. Change log", [
        ["0.2", DATE, "PQ-1 answered. The plan is agreed."],
        ["0.1", DATE, "First draft, based on specification v0.3."],
    ])
    return t.text


def phase_template(name, phase, slug, title):
    t = Template(name)
    t.placeholders({
        "<Phase name>": title, "PN-<name>": f"{phase}-{slug}", "pN-<name>": f"{phase.lower()}-{slug}",
        "<Project>": NAME, "<project>": NAME, "YYYY-MM-DD": DATE, "vX.Y": "v0.3",
    })
    t.text = re.sub(r"\bPN\b", phase, t.text)
    return t


PHASE_DOCS = {
    "P1": {
        "requirements": ["PL-1", "PL-2", "PL-3"],
        "decision": "Each plant's next watering date is computed when the list is shown, not stored.",
        "tasks": [("T1", "The app's skeleton, with CI.", "Done"), ("T2", "The plant list.", "Done")],
        "handover": ("Done", "Plants are sorted by their next watering date.", "The user asked for it in a session."),
        "wiring": ["W-1", "The plant list opens the watering screen.", "P2"],
        "later": [["P2", "The next watering date is computed when shown, so a watering only records its date.",
                   "P1-D1"]],
    },
    "P2": {
        "requirements": ["WT-1", "WT-2"],
        "decision": "A watering's amount is optional.",
        "tasks": [("T1", "Record a watering.", "Done"), ("T2", "The amount of water.", "In progress"),
                  ("T3", "The watering history.", "To do")],
        "handover": ("In progress", "The history shows the last 30 waterings.", "A longer list was slow to draw."),
        "wiring": ["W-2", "Reminders use each plant's next watering date.", "P3"],
        "later": [],
    },
}


def phase_spec(phase, slug, title, deps):
    data = PHASE_DOCS[phase]
    t = phase_template("phase/SPEC.md", phase, slug, title)
    t.header("Status", "Ready v0.2")
    t.header("Depends on", deps)
    t.table("2. Requirements covered", [[i, REQUIREMENTS[i], "Built and tested."] for i in data["requirements"]])
    t.table("4.5 Decisions made in this phase", [[f"{phase}-D1", data["decision"], "It keeps the rules in one place."]])
    t.table("6.1 Automated tests", [[f"{title} rules", "unit", ", ".join(f"`{i}`" for i in data["requirements"])]])
    t.table("7. Tasks", [[task, text] for task, text, _ in data["tasks"]])
    t.table("10. Change log", [["0.2", DATE, "Review: agreed, Ready."], ["0.1", DATE, "First draft"]])
    return t.text


def handover(phase, slug, title):
    data = PHASE_DOCS[phase]
    status, decision, reason = data["handover"]
    t = phase_template("phase/HANDOVER.md", phase, slug, title)
    t.header("Status", status)
    t.header("Spec", "[SPEC.md](SPEC.md), version v0.2")
    t.table("Tasks", [[task, state, ""] for task, _, state in data["tasks"]])
    t.table("Decisions and deviations", [[f"{phase}-D2", DATE, decision, reason, "To review"]])
    t.table("Pending wiring", [data["wiring"]])
    t.table("For later phases", data["later"])
    return t.text


def files():
    """The sample project's files: {relative path: text with LF line endings}."""
    result = {
        "CLAUDE.md": claude_md(),
        "docs/SPECIFICATION.md": specification(),
        "docs/IMPLEMENTATION_PLAN.md": plan(),
        "docs/PHASE_KIT_FEEDBACK.md": kit_feedback(),
    }
    for phase, slug, title, _, deps in PHASES:
        if phase in PHASE_DOCS:
            folder = f"docs/phases/{phase}-{slug}"
            result[f"{folder}/SPEC.md"] = phase_spec(phase, slug, title, deps)
            result[f"{folder}/HANDOVER.md"] = handover(phase, slug, title)
    return result


def build(root, *, crlf=False):
    """Writes the sample project into root, which must be empty or not exist, and runs `git init` there.
    Returns root. With crlf=True, every Markdown file gets Windows line endings."""
    root = pathlib.Path(root)
    if root.exists() and (not root.is_dir() or any(root.iterdir())):
        raise FileExistsError(f"{root} exists and isn't an empty folder")
    content = files()
    for rel, text in content.items():
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        if crlf:
            text = text.replace("\n", "\r\n")
        path.write_bytes(text.encode("utf-8"))
    git = shutil.which("git")
    if git is None:
        raise RuntimeError("git isn't on PATH")
    subprocess.run([git, "init", "-q", str(root)], check=True, stdin=subprocess.DEVNULL)
    return root


def main(argv):
    if len(argv) != 1 or argv[0].startswith("-"):
        print(__doc__.strip().split("\n\n")[1].strip(), file=sys.stderr)
        return 2
    try:
        root = build(pathlib.Path(argv[0]).resolve())
    except (FileExistsError, TemplateChanged, RuntimeError) as error:
        print(f"sample_project.py: {error}", file=sys.stderr)
        return 1
    print(root)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
