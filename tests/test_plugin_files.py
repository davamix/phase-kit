"""The plugin's own files, those that an install carries: the licence, the icon, the README, the manifest, and what the
skills say of the projects they are for (DS-5, DS-6, WF-34). `claude plugin validate --profile directory` checks some
of it too, on a PC: CI has no Claude Code (D-9)."""
import json
import re
import struct
import unittest

from sample_project import KIT, REPO

WORKS_ANYWHERE = {"project-init", "deliberate-bugs"}  # CONTRACT.md's introduction: every other skill stops
KIT_LINE = "- **Kit:** phase-kit"


def read(path):
    return path.read_bytes().decode("utf-8")


def manifest():
    return json.loads(read(KIT / ".claude-plugin" / "plugin.json"))


def skills():
    """{name: its SKILL.md's text}, for every skill of the kit."""
    found = {path.parent.name: read(path) for path in sorted(KIT.glob("skills/*/SKILL.md"))}
    if len(found) < 9:
        raise AssertionError(f"expected the kit's nine skills, found {sorted(found)}")
    return found


class Licence(unittest.TestCase):
    def test_the_two_files_are_the_same(self):
        self.assertEqual((REPO / "LICENSE").read_bytes(), (KIT / "LICENSE").read_bytes())

    def test_it_is_mit_as_the_manifest_says(self):
        self.assertTrue(read(KIT / "LICENSE").startswith("MIT License\n"), "LICENSE isn't the MIT licence")
        self.assertEqual(manifest().get("license"), "MIT")


class Icon(unittest.TestCase):
    def test_it_is_a_square_png_of_the_right_size(self):
        data = (KIT / ".claude-plugin" / "icon.png").read_bytes()
        self.assertEqual(data[:8], b"\x89PNG\r\n\x1a\n", "the icon isn't a PNG")
        self.assertEqual(data[12:16], b"IHDR")
        width, height = struct.unpack(">II", data[16:24])
        self.assertEqual(width, height, "the icon isn't square")
        self.assertGreaterEqual(width, 512)
        self.assertLessEqual(width, 2048)
        self.assertLess(len(data), 2_000_000)


class Readme(unittest.TestCase):
    def test_it_says_enough(self):
        self.assertGreaterEqual(len(read(KIT / "README.md").split()), 40)

    def test_every_link_is_a_full_address(self):
        # An installed copy has no repository around it, so a relative link leads nowhere (P12-D2).
        links = re.findall(r"\]\(([^)\s]+)", read(KIT / "README.md"))
        self.assertTrue(links, "no link found")
        self.assertEqual([link for link in links if not link.startswith(("https://", "#"))], [])


class Manifest(unittest.TestCase):
    def test_it_has_what_a_listing_shows(self):
        data = manifest()
        for field in ("name", "version", "description"):
            self.assertTrue(data.get(field), f"plugin.json has no {field}")
        self.assertTrue((data.get("author") or {}).get("name"), "plugin.json names no author")

    def test_its_addresses_are_https(self):
        data = manifest()
        for field in ("documentationUrl", "supportUrl", "privacyPolicyUrl"):
            self.assertRegex(data.get(field) or "", r"^https://\S+$", field)


class Skills(unittest.TestCase):
    def test_each_description_says_it_is_for_phase_kit(self):
        # The kit can be installed for every project, so what a user says in another one must not match (WF-34).
        silent = []
        for name, text in skills().items():
            description = re.search(r"^description: (.*)$", text, re.M).group(1)
            when = re.search(r"\bUse (?:when|in|at)\b.*", description)
            if not when or "phase-kit" not in when.group(0):
                silent.append(name)
        self.assertEqual(silent, [], "skills whose 'Use when' doesn't name phase-kit")

    def test_each_skill_that_needs_a_project_stops_first_in_any_other(self):
        silent = []
        for name, text in skills().items():
            first = re.search(r"^# .*\n\n(.*)$", text, re.M).group(1)  # the first paragraph under the title
            stops = all(words in first for words in (KIT_LINE, "stop here", "change nothing", "isn't built with phase-kit"))
            if stops == (name in WORKS_ANYWHERE):
                silent.append(name)
        self.assertEqual(silent, [], "skills that don't stop, or that stop and shouldn't")

    def test_the_line_they_look_for_is_the_one_projects_have(self):
        self.assertIn(f"\n{KIT_LINE}, contract ", read(KIT / "templates" / "PROJECT_CLAUDE.md"))
        introduction = read(KIT / "CONTRACT.md").split("\n## ", 1)[0]
        self.assertIn(KIT_LINE, introduction)


if __name__ == "__main__":
    unittest.main()
