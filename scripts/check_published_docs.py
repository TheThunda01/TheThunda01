"""Check the public guides without installing or running project code."""
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

try:
    from .check_portfolio_docs import unique_object
    from .editorial_checks import local_link_errors, project_link_errors
except ImportError:  # Run directly from the command line.
    from check_portfolio_docs import unique_object
    from editorial_checks import local_link_errors, project_link_errors

ROOT = Path(__file__).resolve().parents[1]


def project_names(manifest: dict) -> list[str]:
    """Validate the whole inventory before cloning anything."""
    owner = manifest["owner"]
    studies = manifest["repositories"]
    companions = manifest["companion_repositories"]
    if not isinstance(studies, list) or not studies or not isinstance(companions, list):
        raise ValueError("Expected a nonempty repository list and a companion list")
    names = studies + companions
    seen = set()
    for name in [owner, *names]:
        if not isinstance(name, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", name):
            raise ValueError("Invalid GitHub owner or repository name")
        if name.casefold() in seen:
            raise ValueError(f"Duplicate project or profile name: {name}")
        seen.add(name.casefold())
    return names


def tracked_guides(root: Path):
    """Use the Git index so build output and local environments stay out."""
    paths = subprocess.check_output(["git", "ls-files", "-z"], cwd=root, text=True)
    for name in paths.split("\0"):
        path = Path(name)
        if path.suffix.lower() != ".md":
            continue
        if ({"vendor", "third_party"} & set(path.parts)
                or path.name.upper().startswith(("LICENSE", "UPSTREAM_", "TEMPLATE_ORIGIN"))
                or path.name.upper() == "DATA_LICENSE.MD"):
            continue
        yield root / path


def navigation_errors(owner: str, projects: dict[str, Path]) -> list[str]:
    errors = []
    for name, root in projects.items():
        for page in tracked_guides(root):
            if not page.is_file() or not page.resolve().is_relative_to(root.resolve()):
                errors.append(f"{name}/{page.relative_to(root)}: missing or outside checkout")
                continue
            errors.extend(local_link_errors(page, root))
            location = (Path(name) / page.relative_to(root)).parent.as_posix()
            for message in project_link_errors(page, owner, projects, complete_inventory=True):
                errors.append(f"{location}/{message}")
    return errors


def main():
    manifest = json.loads((ROOT / "portfolio.json").read_text(encoding="utf-8"),
                          object_pairs_hook=unique_object)
    names = project_names(manifest)
    owner = manifest["owner"]
    with tempfile.TemporaryDirectory() as directory:
        projects = {owner: ROOT}
        for name in names:
            target = Path(directory) / name
            subprocess.run(["git", "clone", "--quiet", "--depth=1", "--no-tags", "--branch", "main",
                            f"https://github.com/{owner}/{name}.git", str(target)], check=True)
            revision = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=target, text=True)
            print(name, revision.strip(), flush=True)
            projects[name] = target
        errors = navigation_errors(owner, projects)
        for error in errors:
            print(error, file=sys.stderr)
        # The atlas and book use their own layouts. Only the research projects
        # share the guide structure and editorial review contract.
        status = subprocess.call([sys.executable, str(ROOT / "scripts/check_portfolio_docs.py"),
                                  "--root", directory, "--editorial-review", "latest"])
        return status or int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
