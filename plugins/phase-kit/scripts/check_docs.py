#!/usr/bin/env python3
"""Checks a phase-kit project's documents against the kit's CONTRACT.md.

    python3 -I check_docs.py [--root DIR]           check the project at DIR (default: the current folder)
    python3 -I check_docs.py --list-assumed [--root DIR]
                                                    list every answer, requirement and decision taken
                                                    without review (a review gate was off), each one whole,
                                                    on one line
    python3 -I check_docs.py --templates            check the kit's own templates against the contract

It looks for the conflict markers that a merge leaves in CLAUDE.md, README.md and every Markdown file under docs/.
Then it reads the required headings, header rows and table columns from the fenced blocks in CONTRACT.md, and checks
IDs, statuses, phase folders, requirement coverage, the pending-wiring register, questions left open in Done
phases, the order of each change log, the contract version and the CLAUDE.md budget. It prints one ERROR or WARN line per finding, then a summary,
and exits 1 if there is an error.
Standard library only; Python 3.9 or later.
"""
import argparse
import fnmatch
import pathlib
import re
import sys

KIT = pathlib.Path(__file__).resolve().parent.parent
CONTRACT = KIT / "CONTRACT.md"
TEMPLATES = {
    "docs/SPECIFICATION.md": "SPECIFICATION.md",
    "docs/IMPLEMENTATION_PLAN.md": "IMPLEMENTATION_PLAN.md",
    "docs/phases/*/SPEC.md": "phase/SPEC.md",
    "docs/phases/*/HANDOVER.md": "phase/HANDOVER.md",
    "docs/phases/*/ACCEPTANCE.md": "phase/ACCEPTANCE.md",
    "CLAUDE.md": "PROJECT_CLAUDE.md",
}
PHASE_STATUSES = ["Planned", "Spec draft", "Ready", "In progress", "Done"]
HANDOVER_STATUSES = ["Not started", "In progress", "Blocked", "Done"]
SOURCES = ["Requested", "Agreed", "Proposed", "Assumed"]
REVIEW_VALUES = ["", "—", "-", "To review", "Agreed"]
EMPTY = ("", "—", "-")
FENCE = re.compile(r"^\s{0,3}(```|~~~)")
HEADING = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
CONFLICT_MARKERS = ("<<<<<<<", ">>>>>>>")  # not "=======": it also underlines a heading
VERSION = re.compile(r"v?(\d+)\.(\d+)")
RANGE = re.compile(r"\b([A-Z]{2,3})-(\d+)`?\s*[–—]\s*`?([A-Z]{2,3})-(\d+)\b")
REQ_ID = re.compile(r"\b([A-Z]{2,3})-(\d+)\b")


class Report:
    def __init__(self):
        self.errors = 0
        self.warnings = 0

    def error(self, where, message):
        self.errors += 1
        print(f"ERROR {where}: {message}")

    def warn(self, where, message):
        self.warnings += 1
        print(f"WARN  {where}: {message}")


def clean(cell):
    """A table cell or heading as plain text: no bold, no backticks, single spaces."""
    cell = cell.replace("**", "").replace("`", "")
    return re.sub(r"\s+", " ", cell).strip()


def split_row(line):
    """A table row's cells. A pipe inside a code span stays in its cell, and so does `\\|` outside one. Outside a code
    span a backslash escapes the next character; inside one it is a backslash, as in GitHub's Markdown, so `\\` ends at
    its backtick (F41)."""
    text = line.strip().strip("|")
    cells, current, in_code, i = [], "", False, 0
    while i < len(text):
        ch = text[i]
        if ch == "\\" and not in_code and i + 1 < len(text):
            current += text[i:i + 2]
            i += 2
            continue
        if ch == "`":
            in_code = not in_code
        elif ch == "|" and not in_code:
            cells.append(current)
            current = ""
            i += 1
            continue
        current += ch
        i += 1
    cells.append(current)
    return [c.strip() for c in cells]


class Doc:
    """A Markdown document's headings and tables, outside code blocks."""

    def __init__(self, path, rel):
        self.path = path
        self.rel = rel
        self.text = path.read_text(encoding="utf-8")
        self.headings = []  # (level, text, line number)
        self.tables = []  # dict: line, heading (index into headings, or -1), header, rows
        in_fence = False
        table = None
        for number, raw in enumerate(self.text.split("\n"), 1):
            line = raw.rstrip("\r")
            if FENCE.match(line):
                in_fence = not in_fence
                table = None
                continue
            if in_fence:
                continue
            match = HEADING.match(line)
            if match:
                self.headings.append((len(match.group(1)), clean(match.group(2)), number))
                table = None
                continue
            if line.lstrip().startswith("|"):
                cells = split_row(line)
                if table is None:
                    table = {"line": number, "heading": len(self.headings) - 1, "header": cells, "rows": []}
                    self.tables.append(table)
                elif all(re.fullmatch(r":?-{2,}:?", c.strip()) for c in cells if c.strip()):
                    continue
                else:
                    table["rows"].append((number, cells))
            else:
                table = None

    def where(self, line=None):
        return f"{self.rel}:{line}" if line else self.rel

    def heading_index(self, text):
        for i, (_, heading, _) in enumerate(self.headings):
            if heading == text:
                return i
        return None

    def tables_under(self, index):
        return [t for t in self.tables if t["heading"] == index]

    def section_tables(self, prefix):
        """Every table under a heading whose number starts with prefix (e.g. '5.' for 5.1, 5.2, ...)."""
        found = []
        for i, (_, heading, _) in enumerate(self.headings):
            if heading.startswith(prefix) and re.match(re.escape(prefix) + r"\d", heading):
                found.extend(self.tables_under(i))
        return found

    def header_table(self):
        first_h2 = next((line for level, _, line in self.headings if level == 2), None)
        for table in self.tables:
            if first_h2 is None or table["line"] < first_h2:
                return table
        return None

    def header_value(self, key):
        table = self.header_table()
        if not table:
            return None
        for _, cells in [(table["line"], table["header"])] + table["rows"]:
            if len(cells) >= 2 and clean(cells[0]) == key:
                return clean(cells[1])
        return None


class Contract:
    def __init__(self, path):
        text = path.read_text(encoding="utf-8")
        version = re.search(r"\*\*Contract version:\*\*\s*(\d+)", text)
        budget = re.search(r"\*\*CLAUDE\.md budget:\*\*\s*(\d+)\s*KB", text)
        self.version = int(version.group(1)) if version else None
        self.budget_kb = int(budget.group(1)) if budget else None
        self.headings, self.header, self.columns, self.gates = {}, {}, {}, []
        block, target, lines = None, None, []
        for raw in text.split("\n"):
            line = raw.rstrip("\r")
            if block is None:
                match = re.match(r"^```(headings|header|columns|gates)\s*(\S*)\s*$", line)
                if match:
                    block, target, lines = match.group(1), match.group(2), []
                continue
            if line.startswith("```"):
                self._store(block, target, lines)
                block = None
                continue
            if line.strip():
                lines.append(line.strip())
        if self.version is None:
            raise SystemExit(f"{path}: no 'Contract version' line")

    def _store(self, block, target, lines):
        if block == "gates":
            self.gates = lines
        elif block == "headings":
            self.headings[target] = [(len(l.split()[0]), clean(l.split(None, 1)[1])) for l in lines]
        elif block == "header":
            self.header[target] = [clean(l) for l in lines]
        elif block == "columns":
            rules = []
            for l in lines:
                parts = [clean(p) for p in l.split("|")]
                rules.append((parts[0], parts[1:]))
            self.columns[target] = rules

    def patterns(self):
        return sorted(set(self.headings) | set(self.header) | set(self.columns))


def check_conflicts(base, paths, report):
    """CT-10: a line that starts with a merge's conflict marker, inside a code block too, since a merge doesn't know
    where those are. The files are named from base; one that doesn't exist is skipped."""
    for path in paths:
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8", errors="replace")  # a file the contract doesn't name can be anything
        for number, line in enumerate(text.split("\n"), 1):
            if line.startswith(CONFLICT_MARKERS):
                report.error(f"{path.relative_to(base).as_posix()}:{number}",
                             f"a merge's conflict marker, '{line[:40].rstrip()}': settle the conflict, and remove its markers")


def check_structure(doc, pattern, contract, report):
    """Headings in order, header rows, table columns."""
    required = contract.headings.get(pattern, [])
    position = 0
    for level, text in required:
        found = None
        for i in range(position, len(doc.headings)):
            if doc.headings[i][0] == level and doc.headings[i][1] == text:
                found = i
                break
        if found is None:
            elsewhere = [h for h in doc.headings if h[1] == text]
            if elsewhere:
                report.error(doc.where(elsewhere[0][2]), f"heading '{'#' * level} {text}' is out of order or at the wrong level")
            else:
                report.error(doc.where(), f"missing heading '{'#' * level} {text}'")
        else:
            position = found + 1
    required_h2 = {text for level, text in required if level == 2}
    for level, text, line in doc.headings:
        if level == 2 and re.match(r"^\d+\.", text) and text not in required_h2 and required_h2:
            report.warn(doc.where(line), f"numbered section '{text}' isn't in the contract: add subsections or lettered appendices instead")

    keys = contract.header.get(pattern, [])
    if keys:
        table = doc.header_table()
        if table is None:
            report.error(doc.where(), "no header table before the first section")
        else:
            present = {clean(cells[0]) for _, cells in [(table["line"], table["header"])] + table["rows"] if cells}
            for key in keys:
                if key not in present:
                    report.error(doc.where(table["line"]), f"header table has no '{key}' row")

    for heading, columns in contract.columns.get(pattern, []):
        if heading.endswith("*"):
            tables = doc.section_tables(heading[:-1])
            if not tables:
                report.error(doc.where(), f"no table under any '{heading}' section")
        else:
            index = doc.heading_index(heading)
            if index is None:
                continue  # already reported as a missing heading
            tables = doc.tables_under(index)[:1]
            if not tables:
                report.error(doc.where(doc.headings[index][2]), f"no table under '{heading}' (keep its header row even when empty)")
        for table in tables:
            have = [clean(c).lower() for c in table["header"]]
            want = [c.lower() for c in columns]
            if have[: len(want)] != want:
                report.error(doc.where(table["line"]), f"table under '{heading}' has columns {table['header']}, expected {columns}")


def first_cells(doc, table, name=None):
    """(line, value) of each row's ID cell: the column called name, or the first column. None if that column is missing."""
    index = 0 if name is None else column(table, name)
    if index is None:
        return []
    return [(line, clean(cells[index])) for line, cells in table["rows"] if index < len(cells) and clean(cells[index])]


def column(table, name):
    names = [clean(c).lower() for c in table["header"]]
    return names.index(name.lower()) if name.lower() in names else None


def rows_with(table, name):
    index = column(table, name)
    if index is None:
        return []
    return [(line, clean(cells[index]) if index < len(cells) else "", cells) for line, cells in table["rows"]]


def unique(doc, items, label, report, pattern=None):
    seen = {}
    for line, value in items:
        if value in EMPTY:
            continue
        if pattern and not re.fullmatch(pattern, value):
            report.error(doc.where(line), f"{label} '{value}' doesn't look like {pattern}")
        if value in seen:
            report.error(doc.where(line), f"{label} '{value}' is used twice (also line {seen[value]})")
        seen.setdefault(value, line)
    return set(seen)


def table_at(doc, heading):
    index = doc.heading_index(heading)
    if index is None:
        return None
    tables = doc.tables_under(index)
    return tables[0] if tables else None


def expand(cell):
    """The requirement IDs a coverage cell names, ranges such as `TR-1`–`TR-3` included."""
    ids = set()
    for a, start, b, end in RANGE.findall(cell):
        if a == b and int(start) <= int(end):
            ids.update(f"{a}-{n}" for n in range(int(start), int(end) + 1))
    ids.update(f"{a}-{n}" for a, n in REQ_ID.findall(cell))
    return ids


def check_change_log(doc, heading, report):
    """The versions of the change log under heading run one way, newest first or oldest first, and the newest is the
    header Status's version (CT-12). Versions compare as numbers, so 0.9 comes before 0.10. A row whose Version isn't
    X.Y or vX.Y is left out, and a log with no version isn't checked (P11 SPEC, P11-D3)."""
    table = table_at(doc, heading)
    if not table:
        return
    rows = []
    for line, cell, _ in rows_with(table, "Version"):
        match = VERSION.fullmatch(cell)
        if match:
            rows.append((line, (int(match.group(1)), int(match.group(2))), f"{match.group(1)}.{match.group(2)}"))
    if not rows:
        return
    seen = {}
    for line, number, text in rows:
        if number in seen:
            report.error(doc.where(line), f"change log: {text} is listed twice (lines {seen[number]} and {line})")
        seen.setdefault(number, line)
    rising = None  # True once the rows run oldest first, False once newest first
    for (above_line, above, above_text), (line, number, text) in zip(rows, rows[1:]):
        if number == above:
            continue  # reported above
        if rising is None:
            rising = number > above
        elif (number > above) != rising:
            order = "oldest" if rising else "newest"
            report.error(doc.where(line), f"change log: {text} (line {line}) comes after {above_text} (line {above_line}), "
                         f"while the rows above it run {order} first: the versions run one way, newest first or oldest "
                         f"first, throughout")
    header = VERSION.search(doc.header_value("Status") or "")
    if header:
        stated = (int(header.group(1)), int(header.group(2)))
        newest_line, newest, newest_text = max(rows, key=lambda row: row[1])
        if stated != newest:
            report.error(doc.where(), f"header Status says v{header.group(1)}.{header.group(2)}, but the change log's "
                         f"newest version is {newest_text} (line {newest_line})")


def check_version(where, text, contract, report, what):
    match = re.search(r"contract\s+(\d+)", text or "")
    if not match:
        report.error(where, f"{what} doesn't say which phase-kit contract it follows ('phase-kit, contract {contract.version}')")
        return
    version = int(match.group(1))
    if version < contract.version:
        # CT-9: the move needs the user's go-ahead, so a skill that fixes every error mustn't just change the number.
        report.error(where, f"{what} follows contract {version}, but this kit is contract {contract.version}: with the user's go-ahead, move the project as CONTRACT.md §12 says. Don't change the number by hand.")
    elif version > contract.version:
        report.error(where, f"{what} follows contract {version}, but this kit is contract {contract.version}: update the kit.")


def check_kit_feedback(doc, report):
    """CLAUDE.md's `- **Kit feedback:** on` or `off` line (CONTRACT.md §9). Only its first word counts, in any case,
    in backticks or not, with the punctuation after it: the line may explain itself after its value (P5-D4)."""
    line = re.search(r"^\s*-\s*\*\*Kit feedback:\*\*(.*)$", doc.text, re.M)
    if not line:
        return  # LS-6: valid, as in a project started with kit 0.1.0; the first skill that would add an item asks
    words = line.group(1).split()
    first = words[0] if words else ""
    value = re.fullmatch(r"`?(\w+)`?[.,;:]?", first)
    if value and value.group(1).lower() in ("on", "off"):
        return
    number = doc.text.count("\n", 0, line.start()) + 1
    said = f"'{first}'" if first else "nothing"
    report.error(doc.where(number), f"CLAUDE.md's Kit feedback line says {said}: use on or off (CONTRACT.md §9)")


def check_claude(doc, contract, report, template=False):
    size = len(doc.text.encode("utf-8"))
    if contract.budget_kb and size > contract.budget_kb * 1024 and not template:
        report.warn(doc.where(), f"{size / 1024:.1f} KB, over the {contract.budget_kb} KB budget: move what only one layer or a few phases need into project skills (CONTRACT.md §9)")
    process = doc.heading_index("Process")
    kit_line = re.search(r"^\s*-\s*\*\*Kit:\*\*(.*)$", doc.text, re.M)
    check_version(doc.where(doc.headings[process][2] if process is not None else None), kit_line.group(1) if kit_line else "", contract, report, "CLAUDE.md's Process section")
    check_kit_feedback(doc, report)
    gates = re.search(r"^\s*-\s*\*\*Review gates:\*\*(.*)$", doc.text, re.M)
    if not gates:
        report.error(doc.where(), "no '- **Review gates:** …' line in the Process section")
        return
    values = [g.strip().strip("`").lower() for g in gates.group(1).split(",") if g.strip()]
    if values in (["all"], ["none"]):
        return
    for value in values:
        if value not in contract.gates:
            report.error(doc.where(), f"unknown review gate '{value}': use all, none, or some of {', '.join(contract.gates)}")


def check_spec(doc, report):
    status = doc.header_value("Status") or ""
    if not re.match(r"v\d+\.\d+", status):
        report.error(doc.where(), f"header Status '{status}' should start with its version, e.g. 'v0.3, draft for review'")
    requirements = []
    for table in doc.section_tables("5.") + doc.tables_under(doc.heading_index("7. Non-functional requirements") or -2):
        for line, value, _ in rows_with(table, "ID"):
            requirements.append((line, value))
        for line, source, _ in rows_with(table, "Source"):
            if source and source not in SOURCES:
                report.error(doc.where(line), f"Source '{source}' should be one of {', '.join(SOURCES)}")
    active = unique(doc, requirements, "requirement ID", report, r"[A-Z]{2,3}-\d+")
    questions = []
    for heading in ("8. Open questions", "9.1 Answered questions"):
        table = table_at(doc, heading)
        if table:
            questions += first_cells(doc, table, "#")
    unique(doc, questions, "question", report, r"Q\d+")
    discarded = table_at(doc, "9.2 Discarded proposals")
    if discarded:
        for line, value in first_cells(doc, discarded, "ID"):
            if value in active:
                report.error(doc.where(line), f"{value} is discarded in §9.2 and still listed as a requirement")
    check_change_log(doc, "11. Change log", report)
    return active


def check_plan(doc, root, contract, report):
    status = doc.header_value("Status") or ""
    if not re.match(r"v\d+\.\d+", status):
        report.error(doc.where(), f"header Status '{status}' should start with its version, e.g. 'v0.2, agreed'")
    check_version(doc.where(), doc.header_value("Kit"), contract, report, "The plan's Kit row")
    check_change_log(doc, "9. Change log", report)
    decisions = table_at(doc, "1.1 Technical decisions")
    if decisions:
        unique(doc, first_cells(doc, decisions, "ID"), "decision", report, r"D-\d+")
    phases = {}
    overview = table_at(doc, "5.1 Overview")
    if overview:
        ids = unique(doc, first_cells(doc, overview, "Phase"), "phase", report, r"P\d+")
        folder_col, status_col, deps_col = column(overview, "Folder"), column(overview, "Status"), column(overview, "Depends on")
        for line, cells in overview["rows"]:
            if not cells or not clean(cells[0]):
                continue
            phase = clean(cells[0])
            folder = clean(cells[folder_col]).rstrip("/") if folder_col is not None and folder_col < len(cells) else ""
            state = clean(cells[status_col]) if status_col is not None and status_col < len(cells) else ""
            phases[phase] = (folder, state, line)
            if not re.fullmatch(rf"docs/phases/{re.escape(phase)}-[a-z0-9-]+", folder):
                report.error(doc.where(line), f"{phase}'s folder '{folder}' should be docs/phases/{phase}-<name>/ (lower case, hyphens)")
            if state not in PHASE_STATUSES:
                report.error(doc.where(line), f"{phase}'s status '{state}' should be one of {', '.join(PHASE_STATUSES)}")
            elif state != "Planned":
                for name in ("SPEC.md", "HANDOVER.md"):
                    if not (root / folder / name).is_file():
                        report.error(doc.where(line), f"{phase} is '{state}' but {folder}/{name} doesn't exist")
            if deps_col is not None and deps_col < len(cells):
                for dep in re.findall(r"P\d+", cells[deps_col]):
                    if dep not in ids:
                        report.error(doc.where(line), f"{phase} depends on {dep}, which isn't in §5.1")
        known = {pathlib.PurePosixPath(f).name for f, _, _ in phases.values()}
        phases_dir = root / "docs" / "phases"
        if phases_dir.is_dir():
            for child in sorted(phases_dir.iterdir()):
                if child.is_dir() and not child.name.startswith("_") and child.name not in known:
                    report.warn(f"docs/phases/{child.name}", "folder isn't a phase in plan §5.1")
    wiring = table_at(doc, "5.4 Pending wiring")
    w_ids = set()
    if wiring:
        w_ids = unique(doc, first_cells(doc, wiring, "ID"), "wiring item", report, r"W-\d+")
        for line, value, _ in rows_with(wiring, "Status"):
            if value and not re.fullmatch(r"Open|Done \(P\d+\)|Dropped.*", value):
                report.error(doc.where(line), f"wiring status '{value}' should be Open, Done (PN) or Dropped")
        for name in ("From", "For"):
            for line, value, _ in rows_with(wiring, name):
                if value not in EMPTY and value not in phases:
                    report.error(doc.where(line), f"wiring {name} '{value}' isn't a phase in §5.1")
    skills = table_at(doc, "7. Skills and context")
    if skills:
        unique(doc, first_cells(doc, skills, "ID"), "skill", report, r"SK-\d+")
    questions = []
    for heading in ("8. Open questions", "8.1 Answered questions"):
        table = table_at(doc, heading)
        if table:
            questions += first_cells(doc, table, "#")
    unique(doc, questions, "plan question", report, r"PQ-\d+")
    return phases, w_ids


def check_coverage(spec_doc, active, plan_doc, report):
    coverage = table_at(plan_doc, "5.3 Requirement coverage")
    if not coverage:
        return
    covered = set()
    for _, cells in coverage["rows"]:
        if cells:
            covered |= expand(cells[0])
    for requirement in sorted(active - covered, key=lambda r: (r.split("-")[0], int(r.split("-")[1]))):
        report.warn(plan_doc.where(coverage["line"]), f"{requirement} isn't covered by any phase in §5.3")
    for requirement in sorted(covered - active):
        report.warn(plan_doc.where(coverage["line"]), f"§5.3 names {requirement}, which isn't an active requirement in the specification")


def phase_of(doc):
    match = re.match(r"(P\d+)-", doc.path.parent.name)
    return match.group(1) if match else None


def check_phase_spec(doc, report, phases=None):
    """A phase SPEC's status and IDs. phases is the plan's {phase: (folder, status, line)}, to find open questions
    in Done phases (CT-8)."""
    phase = phase_of(doc)
    status = doc.header_value("Status") or ""
    if not re.fullmatch(r"(Draft|Ready),? v\d+\.\d+.*", status):
        report.error(doc.where(), f"header Status '{status}' should be 'Draft vX.Y' or 'Ready vX.Y'")
    check_change_log(doc, "10. Change log", report)
    tasks = table_at(doc, "7. Tasks")
    if tasks:
        unique(doc, first_cells(doc, tasks, "ID"), "task", report, r"T\d+")
    decisions = table_at(doc, "4.5 Decisions made in this phase")
    if decisions and phase:
        unique(doc, first_cells(doc, decisions, "ID"), "decision", report, rf"{phase}-D\d+")
    questions = []
    for heading in ("9. Open questions", "9.1 Answered questions"):
        table = table_at(doc, heading)
        if table:
            questions += first_cells(doc, table, "#")
    unique(doc, questions, "question", report, r"Q\d+")
    still_open = table_at(doc, "9. Open questions")
    if still_open and phase and (phases or {}).get(phase, (None, None, None))[1] == "Done":
        for line, question in first_cells(doc, still_open, "#"):
            report.warn(doc.where(line), f"{question} is still open, but {phase} is Done: answer it, and move it to §9.1")


def check_handover(doc, w_ids, report, phases=None):
    """A handover's status, decisions, pending wiring and "For later phases". phases is the plan's
    {phase: (folder, status, line)}, or None without a plan."""
    phase = phase_of(doc)
    status = doc.header_value("Status") or ""
    if not any(status.startswith(s) for s in HANDOVER_STATUSES):
        report.error(doc.where(), f"header Status '{status}' should start with one of {', '.join(HANDOVER_STATUSES)}")
    decisions = table_at(doc, "Decisions and deviations")
    if decisions and phase:
        unique(doc, first_cells(doc, decisions, "ID"), "decision", report, rf"{phase}-D\d+")
        for line, value, _ in rows_with(decisions, "Review"):
            if value not in REVIEW_VALUES:
                report.error(doc.where(line), f"Review '{value}' should be —, To review or Agreed")
    wiring = table_at(doc, "Pending wiring")
    if wiring:
        for line, value in first_cells(doc, wiring, "ID"):
            if value in EMPTY:
                continue
            if not re.fullmatch(r"W-\d+", value):
                report.error(doc.where(line), f"wiring ID '{value}' should be — or W-n")
            elif w_ids is not None and value not in w_ids:
                report.error(doc.where(line), f"{value} isn't in plan §5.4")
    later = table_at(doc, "For later phases")
    if later:
        # D-6: For is Any, or one or more phases of plan §5.1. An empty table is fine (P3-D3).
        for line, value, cells in rows_with(later, "For"):
            if not any(clean(c) for c in cells):
                continue
            names = [n.strip() for n in value.split(",")]
            known = phases is None or all(n in phases for n in names)
            if value != "Any" and not (all(re.fullmatch(r"P\d+", n) for n in names) and known):
                report.error(doc.where(line), f"For '{value}' should be phases in plan §5.1, or Any")


def list_assumed(root):
    found = 0
    paths = [root / "docs" / "SPECIFICATION.md", root / "docs" / "IMPLEMENTATION_PLAN.md"]
    paths += sorted((root / "docs" / "phases").glob("*/SPEC.md")) + sorted((root / "docs" / "phases").glob("*/HANDOVER.md"))
    for path in paths:
        if not path.is_file():
            continue
        doc = Doc(path, path.relative_to(root).as_posix())
        for table in doc.tables:
            source, decision, review = column(table, "Source"), column(table, "Decision"), column(table, "Review")
            for line, cells in table["rows"]:
                text = " | ".join(clean(c) for c in cells)
                hit = (source is not None and source < len(cells) and clean(cells[source]) == "Assumed") \
                    or (decision is not None and decision < len(cells) and clean(cells[decision]).startswith("Assumed:")) \
                    or (review is not None and review < len(cells) and clean(cells[review]) == "To review")
                if hit:
                    found += 1
                    print(f"{doc.where(line)}: {text}")
    print(f"{found} item(s) taken without review")


def check_templates(contract, report):
    for pattern in contract.patterns():
        name = TEMPLATES.get(pattern)
        if name is None:
            report.error("CONTRACT.md", f"no template is mapped to '{pattern}'")
            continue
        path = KIT / "templates" / name
        if not path.is_file():
            report.error(f"templates/{name}", "missing")
            continue
        doc = Doc(path, f"templates/{name}")
        check_structure(doc, pattern, contract, report)
        if pattern == "CLAUDE.md":
            check_claude(doc, contract, report, template=True)
        if pattern == "docs/IMPLEMENTATION_PLAN.md":
            check_version(doc.where(), doc.header_value("Kit"), contract, report, "The plan template's Kit row")


def check_project(root, contract, report):
    docs = {}
    for pattern in contract.patterns():
        matches = sorted(p for p in root.glob(pattern) if p.is_file())
        if not matches and "*" not in pattern:
            if pattern == "docs/IMPLEMENTATION_PLAN.md" and (root / "docs" / "SPECIFICATION.md").is_file():
                continue  # written once the specification is agreed
            report.error(pattern, "missing")
        for path in matches:
            rel = path.relative_to(root).as_posix()
            if not fnmatch.fnmatch(rel, pattern):
                continue
            doc = Doc(path, rel)
            docs[rel] = doc
            check_structure(doc, pattern, contract, report)
    if "CLAUDE.md" in docs:
        check_claude(docs["CLAUDE.md"], contract, report)
    active = check_spec(docs["docs/SPECIFICATION.md"], report) if "docs/SPECIFICATION.md" in docs else set()
    phases, w_ids = {}, None
    if "docs/IMPLEMENTATION_PLAN.md" in docs:
        phases, w_ids = check_plan(docs["docs/IMPLEMENTATION_PLAN.md"], root, contract, report)
        if "docs/SPECIFICATION.md" in docs:
            check_coverage(docs["docs/SPECIFICATION.md"], active, docs["docs/IMPLEMENTATION_PLAN.md"], report)
    for rel, doc in sorted(docs.items()):
        if fnmatch.fnmatch(rel, "docs/phases/*/SPEC.md"):
            check_phase_spec(doc, report, phases)
            if not (doc.path.parent / "HANDOVER.md").is_file():
                report.error(rel, "has no HANDOVER.md beside it")
        elif fnmatch.fnmatch(rel, "docs/phases/*/HANDOVER.md"):
            check_handover(doc, w_ids, report, phases if "docs/IMPLEMENTATION_PLAN.md" in docs else None)


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", default=".", help="the project's root folder")
    parser.add_argument("--templates", action="store_true", help="check the kit's templates instead of a project")
    parser.add_argument("--list-assumed", action="store_true", help="list what was taken without review")
    args = parser.parse_args()
    report = Report()
    root = pathlib.Path(args.root).resolve()
    # The markers come first: the other errors can follow from them, and so can a CONTRACT.md that can't be read.
    if args.templates:
        check_conflicts(KIT, [CONTRACT, *sorted((KIT / "templates").rglob("*.md"))], report)
        contract = Contract(CONTRACT)
        check_templates(contract, report)
    elif args.list_assumed:
        list_assumed(root)
        return
    else:
        check_conflicts(root, [root / "CLAUDE.md", root / "README.md", *sorted((root / "docs").rglob("*.md"))], report)
        contract = Contract(CONTRACT)
        check_project(root, contract, report)
    print(f"check_docs: {report.errors} error(s), {report.warnings} warning(s), contract {contract.version}")
    sys.exit(1 if report.errors else 0)


if __name__ == "__main__":
    main()
