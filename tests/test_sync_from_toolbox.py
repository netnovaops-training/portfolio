"""Tests for scripts/sync_from_toolbox.py. Run: python -I -m unittest discover -s tests"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import sync_from_toolbox as s  # noqa: E402


class CleanBody(unittest.TestCase):
    def test_removes_closed_frontmatter_comments_and_title(self):
        raw = "---\ntitle: x\n---\n# Title\n<!-- hint -->\nBody\n"
        self.assertEqual(s.clean_body(raw), "Body\n")

    def test_closing_dashes_at_end_of_file(self):
        # Bug fixed 2026-12-09: this used to leave "a: b" and "---" in the output.
        self.assertEqual(s.clean_body("---\na: b\n---"), "\n")

    def test_unclosed_frontmatter_is_left_alone(self):
        # Bug fixed 2026-12-09: the old code chopped 4 characters off the front.
        self.assertEqual(s.clean_body("---\nno end here\n"), "---\nno end here\n")


if __name__ == "__main__":
    unittest.main()
