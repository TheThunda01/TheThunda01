"""Mechanical checks for an editorial review; these do not assess scientific truth."""
from __future__ import annotations

import json
import re
from datetime import date
from pathlib import Path
from urllib.parse import unquote, urlsplit

try:
    from .check_portfolio_docs import unique_object, without_fences
except ImportError:  # Direct invocation through scripts/check_portfolio_docs.py.
    from check_portfolio_docs import unique_object, without_fences

ACCESS_LEVELS = {"full_text", "abstract", "official_documentation", "metadata_only", "unavailable"}
METADATA_STATES = {"verified", "corrected", "unresolved"}
FIELDS = {"id", "source_type", "title", "authors", "year", "url", "checked_on",
          "access_level", "metadata_status", "supported_claims", "limitations", "corrections"}


def heading_ids(text: str) -> set[str]:
    """Approximate GitHub heading slugs for ordinary authored Markdown headings."""
    text = without_fences(text)
    result = set()
    next_number: dict[str, int] = {}
    for title in re.findall(r"^ {0,3}#{1,6}[ \t]+(.+?)[ \t]*#*[ \t]*$", text, re.MULTILINE):
        title = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", title)
        title = re.sub(r"<[^>]+>", "", title).lower().strip()
        slug = re.sub(r"[^\w\- ]", "", title).replace(" ", "-")
        # A previous heading may already use a numbered suffix literally.
        candidate = slug
        number = next_number.get(slug, 1)
        while candidate in result:
            candidate = f"{slug}-{number}"
            number += 1
        next_number[slug] = number
        result.add(candidate)
    # Explicit anchors do not participate in GitHub's heading numbering.
    result.update(re.findall(r'<(?:a|h[1-6])\b[^>]*(?:id|name)=["\']([^"\']+)', text, re.IGNORECASE))
    return result


def local_link_errors(path: Path, root: Path | None = None) -> list[str]:
    errors = []
    if root is not None:
        root = root.resolve()
        if not path.resolve().is_relative_to(root):
            return [f"{path}: document outside checkout"]
    text = without_fences(path.read_text(encoding="utf-8"))
    for raw in re.findall(r"!?\[[^\]]*\]\(([^\s)]+)(?:\s+[^)]*)?\)", text):
        target = urlsplit(raw.strip("<>"))
        if target.scheme or target.netloc:
            continue
        linked = path if not target.path else path.parent / unquote(target.path)
        if root is not None and not linked.resolve().is_relative_to(root):
            errors.append(f"{path}: target outside checkout {raw}")
        elif not linked.exists():
            errors.append(f"{path}: missing local target {raw}")
        elif (target.fragment and linked.is_file() and linked.suffix.lower() == ".md"
              and unquote(target.fragment) not in heading_ids(linked.read_text(encoding="utf-8"))):
            errors.append(f"{path}: missing Markdown heading {raw}")
    return errors


def project_link_errors(page: Path, owner: str, projects: dict[str, Path],
                        *, complete_inventory: bool = False) -> list[str]:
    """Check current GitHub links using only the checkouts already downloaded."""
    errors = []
    text = without_fences(page.read_text(encoding="utf-8"))
    for raw in re.findall(r"!?\[[^\]]*\]\((https://github\.com/[^ )\n]+)\)", text):
        link = urlsplit(raw)
        parts = link.path.strip("/").split("/")
        if len(parts) < 2 or parts[0] != owner:
            continue
        if parts[1] not in projects:
            if complete_inventory:
                errors.append(f"{page.name}: unknown project {raw}")
            continue
        root = projects[parts[1]].resolve()
        if len(parts) == 2:
            kind, target = "blob", root / "README.md"
        elif len(parts) >= 5 and parts[2] in {"blob", "tree"} and parts[3] == "main":
            kind, target = parts[2], root / unquote("/".join(parts[4:]))
        else:
            # Historical revisions, issues and workflow URLs need separate checks.
            continue
        if not target.resolve().is_relative_to(root):
            errors.append(f"{page.name}: target outside checkout {raw}")
            continue
        present = target.is_dir() if kind == "tree" else target.is_file()
        if not present:
            errors.append(f"{page.name}: missing project target {raw}")
            continue
        if kind == "tree":
            target = target / "README.md"
        fragment = unquote(link.fragment)
        if (fragment and fragment != "readme" and target.suffix.lower() == ".md"
                and not re.fullmatch(r"L\d+(?:-L\d+)?", fragment)
                and (not target.resolve().is_relative_to(root) or not target.is_file()
                     or fragment not in heading_ids(target.read_text(encoding="utf-8")))):
            errors.append(f"{page.name}: missing project heading {raw}")
    return errors


def authored_markdown(root: Path) -> list[Path]:
    """Current guides and examples; immutable upstream copies are not edited here."""
    # TEMPLATE_ORIGIN.md is the preserved upstream template, not an active guide.
    roots = [p for p in root.glob("*.md")
             if p.name not in {"LICENSE.md", "TEMPLATE_ORIGIN.md"}]
    for name in ("docs", "examples", "experiments"):
        directory = root / name
        if directory.exists():
            roots.extend(p for p in directory.rglob("*.md")
                         if not any(part.startswith(".") for part in p.relative_to(root).parts)
                         and "results" not in p.relative_to(root).parts)
    data_readme = root / "data" / "README.md"
    if data_readme.is_file():
        roots.append(data_readme)
    return sorted(set(roots))


def audit_errors(path: Path) -> list[str]:
    errors = []
    try:
        data = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_object)
        if not isinstance(data, dict):
            raise TypeError("audit must be an object")
        for key in ("review_date", "scope", "limits", "references"):
            if key not in data:
                errors.append(f"{path.name}: missing {key}")
        if "review_date" in data:
            date.fromisoformat(data["review_date"])
        refs = data.get("references")
        if not isinstance(refs, list) or not refs:
            return errors + [f"{path.name}: references must be a nonempty array"]
        ids = set()
        for index, ref in enumerate(refs):
            label = f"{path.name}: reference {index + 1}"
            if not isinstance(ref, dict):
                errors.append(label + " must be an object")
                continue
            missing = FIELDS - ref.keys()
            if missing:
                errors.append(label + ": missing " + ", ".join(sorted(missing)))
            key = ref.get("id")
            if not isinstance(key, str) or not key.strip() or key in ids:
                errors.append(label + ": id must be nonblank and unique")
            if isinstance(key, str):
                ids.add(key)
            for field in ("source_type", "title"):
                if not isinstance(ref.get(field), str) or not ref[field].strip():
                    errors.append(label + f": {field} must be nonblank")
            if not isinstance(ref.get("authors"), (str, list)) or not ref.get("authors"):
                errors.append(label + ": authors/organization must be recorded")
            year = ref.get("year")
            if year is not None and (type(year) is not int or not 1000 <= year <= 9999):
                errors.append(label + ": year must be a four-digit integer or null")
            url = ref.get("url", "")
            if not isinstance(url, str) or urlsplit(url).scheme not in {"http", "https"} or not urlsplit(url).netloc:
                errors.append(label + ": canonical URL must be HTTP(S)")
            try:
                date.fromisoformat(ref.get("checked_on", ""))
            except (TypeError, ValueError):
                errors.append(label + ": invalid checked_on date")
            if ref.get("access_level") not in ACCESS_LEVELS:
                errors.append(label + ": unknown access_level")
            if ref.get("metadata_status") not in METADATA_STATES:
                errors.append(label + ": unknown metadata_status")
            for field in ("supported_claims", "limitations", "corrections"):
                values = ref.get(field)
                if not isinstance(values, list) or any(not isinstance(v, str) or not v.strip() for v in values):
                    errors.append(label + f": {field} must be an array of nonblank strings")
            if not ref.get("supported_claims"):
                errors.append(label + ": source role/support must be recorded")
            if ref.get("access_level") in {"metadata_only", "unavailable"} and not ref.get("limitations"):
                errors.append(label + ": access limitations must be explicit")
    except (OSError, TypeError, ValueError) as exc:
        errors.append(f"{path.name}: {exc}")
    return errors


def latest_review_date(root: Path) -> str:
    """Find the most recent dated editorial review shipped with this project."""
    dates = []
    for path in (root / "docs").glob("review-*.md"):
        match = re.fullmatch(r"review-(\d{4}-\d{2}-\d{2})\.md", path.name)
        if match and path.is_file():
            try:
                dates.append(date.fromisoformat(match.group(1)))
            except ValueError as error:
                raise ValueError(f"Invalid date in review filename: {path.name}") from error
    if not dates:
        raise ValueError("No dated review found under docs/")
    return max(dates).isoformat()


def inspect_editorial_review(root: Path, review_date: str) -> list[str]:
    errors = []
    try:
        date.fromisoformat(review_date)
    except ValueError:
        return ["Editorial review date must use YYYY-MM-DD"]
    guides = ("docs/glossary.md", "docs/assumptions.md", f"docs/review-{review_date}.md")
    for relative in guides:
        path = root / relative
        if not path.is_file() or not path.read_text(encoding="utf-8").strip():
            errors.append(f"Missing or empty review guide: {relative}")
    errors.extend(audit_errors(root / "docs/reference-audit.json"))
    for path in authored_markdown(root):
        errors.extend(local_link_errors(path, root))
    readme = root / "README.md"
    if readme.is_file():
        text = readme.read_text(encoding="utf-8")
        for relative in (*guides, "docs/reference-audit.json"):
            if relative not in text:
                errors.append(f"README.md: review guide is not linked: {relative}")
    return errors
