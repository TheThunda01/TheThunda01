"""Exercise the checked-in landing pages as well as the checker fixtures."""
import json
from pathlib import Path
import unittest
from urllib.parse import urlsplit
import re

from scripts.editorial_checks import local_link_errors, without_fences

ROOT = Path(__file__).resolve().parents[1]


class ProfileNavigationTest(unittest.TestCase):
    def test_landing_pages_have_working_local_links(self):
        for name in ("README.md", "PROJECT_GUIDE.md", "PORTFOLIO_PLAN.md",
                     "PORTFOLIO_STANDARDS.md", "MAINTENANCE.md"):
            with self.subTest(page=name):
                self.assertEqual(local_link_errors(ROOT / name), [])

    def test_guide_headings_link_directly_to_all_project_roots(self):
        manifest = json.loads((ROOT / "portfolio.json").read_text(encoding="utf-8"))
        guide = without_fences((ROOT / "PROJECT_GUIDE.md").read_text(encoding="utf-8"))
        urls = re.findall(r"^### \[[^\]]+\]\((https://[^ )]+)\)$", guide, re.MULTILINE)
        links = [urlsplit(url) for url in urls]
        paths = [link.path.strip("/") for link in links if link.netloc == "github.com"]
        projects = manifest["repositories"] + ["colombia-dengue-atlas", "beyond-the-bug"]
        self.assertCountEqual(paths, [f"{manifest['owner']}/{name}" for name in projects])
