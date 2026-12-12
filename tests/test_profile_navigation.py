"""Exercise the checked-in landing pages as well as the checker fixtures."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from urllib.parse import urlsplit
import re

from scripts.editorial_checks import heading_ids, local_link_errors, project_link_errors, without_fences

ROOT = Path(__file__).resolve().parents[1]


class ProfileNavigationTest(unittest.TestCase):
    def test_short_or_decorated_fences_do_not_close_a_longer_example(self):
        for mark in ("`", "~"):
            with self.subTest(mark=mark):
                snippet = "\n".join((
                    "## Start", mark * 4 + "md", mark * 3,
                    "[Example](missing.md)", mark * 4 + "text", "## Example",
                    mark * 5 + "  ", "## Finish",
                ))
                self.assertEqual(without_fences(snippet), "## Start\n## Finish")

    def test_a_code_sample_cannot_supply_an_anchor(self):
        text = '~~~html\n<a id="demo"></a>\n~~~\n<a id="live"></a>\n'
        self.assertEqual(heading_ids(text), {"live"})

    def test_numbered_heading_cannot_steal_another_heading_link(self):
        text = "## Results\n\n## Results-1\n\n## Results\n\n## Results-1"
        self.assertEqual(heading_ids(text), {"results", "results-1", "results-2", "results-1-1"})

    def test_landing_pages_have_working_local_links(self):
        for name in ("README.md", "PROJECT_GUIDE.md", "PORTFOLIO_PLAN.md",
                     "PORTFOLIO_STANDARDS.md", "MAINTENANCE.md", "REFERENCES.md"):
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

    def test_published_links_use_the_named_project_and_main_branch(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            docs = root / "docs"
            docs.mkdir()
            (root / "README.md").write_text("# Overview\n\n## Findings\n", encoding="utf-8")
            (docs / "Read me.md").write_text("# Results\n\n## Trial 1\n", encoding="utf-8")
            base = "https://github.com/example/study"
            page = root / "guide.md"
            page.write_text(
                f"[Home]({base}#findings)\n"
                f"[Table]({base}/blob/main/docs/Read%20me.md#trial-1)\n"
                f"[Folder]({base}/tree/main/docs)\n"
                f"[Archived]({base}/blob/v1/old.md)\n"
                f"[External](https://github.com/other/study/blob/main/results.md)\n"
                f"```md\n[Example]({base}/blob/main/example.md)\n```\n",
                encoding="utf-8",
            )
            self.assertEqual(project_link_errors(page, "example", {"study": root}), [])

    def test_missing_or_mistyped_project_targets_are_reported(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "README.md").write_text("# Overview\n", encoding="utf-8")
            base = "https://github.com/example/study"
            page = root / "guide.md"
            for suffix, expected in [
                ("#missing", "missing project heading"),
                ("/blob/main/missing.csv", "missing project target"),
                ("/tree/main/README.md", "missing project target"),
                ("/blob/main/%2e%2e/other.md", "outside checkout"),
            ]:
                with self.subTest(suffix=suffix):
                    page.write_text(f"[Test]({base}{suffix})\n", encoding="utf-8")
                    errors = project_link_errors(page, "example", {"study": root})
                    self.assertEqual(len(errors), 1)
                    self.assertIn(expected, errors[0])
                    self.assertIn(suffix, errors[0])
