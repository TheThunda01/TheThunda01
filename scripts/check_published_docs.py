"""Check the public default branches without installing or running project code."""
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile

try:
    from .editorial_checks import project_link_errors
except ImportError:  # Run directly from the command line.
    from editorial_checks import project_link_errors

ROOT = Path(__file__).resolve().parents[1]


def main():
    manifest = json.loads((ROOT / "portfolio.json").read_text(encoding="utf-8"))
    owner = manifest["owner"]
    with tempfile.TemporaryDirectory() as directory:
        for name in manifest["repositories"]:
            if not all(re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", part)
                       for part in (owner, name)):
                raise ValueError("Invalid GitHub owner or repository name")
            target = Path(directory) / name
            subprocess.run(["git", "clone", "--quiet", "--depth=1", "--no-tags",
                            f"https://github.com/{owner}/{name}.git", str(target)], check=True)
            revision = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=target, text=True)
            print(name, revision.strip(), flush=True)
        projects = {name: Path(directory) / name for name in manifest["repositories"]}
        errors = []
        for page in ("README.md", "PROJECT_GUIDE.md", "PORTFOLIO_PLAN.md", "MAINTENANCE.md"):
            errors.extend(project_link_errors(ROOT / page, owner, projects))
        for error in errors:
            print(error, file=sys.stderr)
        status = subprocess.call([sys.executable, str(ROOT / "scripts/check_portfolio_docs.py"),
                                  "--root", directory, "--editorial-review", "latest"])
        return status or int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
