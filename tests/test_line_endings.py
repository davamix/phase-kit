"""NF-8: every text file git tracks has LF line endings in this checkout (P1-D4). Only a Windows checkout, where
core.autocrlf is often on, can show it: CI's Windows jobs do."""
import pathlib
import shutil
import subprocess
import unittest

from sample_project import REPO


def tracked_files():
    git = shutil.which("git")
    listing = subprocess.run([git, "ls-files", "-z"], cwd=str(REPO), capture_output=True, check=True).stdout
    return [REPO / name for name in listing.decode("utf-8").split("\0") if name]


class LineEndings(unittest.TestCase):
    maxDiff = None  # show every file with a carriage return

    def test_no_tracked_text_file_has_a_carriage_return(self):
        files = tracked_files()
        self.assertTrue(files, "git lists no tracked file")
        with_cr = []
        for path in files:
            if not path.is_file():
                continue  # deleted in the working copy, not yet committed
            data = path.read_bytes()
            if b"\0" not in data and b"\r" in data:  # a file with no NUL byte counts as text
                with_cr.append(path.relative_to(REPO).as_posix())
        self.assertEqual(with_cr, [], "text files with a carriage return: see .gitattributes")


if __name__ == "__main__":
    unittest.main()
