#!/usr/bin/env python3
"""Validate ASSAI Agent Skills packages: format, links, references, fixtures, and basic safety checks."""

from __future__ import annotations

import argparse
import sys
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from urllib.parse import unquote

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools import assai_common as common  # noqa: E402


@dataclass(frozen=True)
class Issue:
    level: str
    path: str
    message: str

    def __str__(self) -> str:
        label = "ERROR" if self.level == "error" else "WARN"
        return f"{label} {self.path}: {self.message}"


def _rel(path: Path, root: Path) -> str:
    try:
        return str(path.relative_to(root))
    except ValueError:
        return str(path)


def _check_relative_target(
    skill_dir: Path, base_dir: Path, target: str, issues: list[Issue], source: str
) -> None:
    if not target or target.startswith(("#", "/")) or "://" in target or target.startswith("mailto:"):
        return
    target = target.split("#", 1)[0].split("?", 1)[0]
    if not target:
        return
    target = unquote(target)
    resolved = (base_dir / target).resolve()
    try:
        relative = resolved.relative_to(skill_dir.resolve())
    except ValueError:
        issues.append(Issue("error", source, f"relative link leaves the skill root: {target}"))
        return
    if not resolved.exists():
        issues.append(Issue("error", source, f"relative link target does not exist: {target}"))
        return
    if len(relative.parts) > 2:
        issues.append(
            Issue(
                "error",
                source,
                f"relative target is more than one directory below the skill root: {target}",
            )
        )


def _check_reference_metadata(path: Path, today: date, issues: list[Issue], root: Path) -> None:
    text = path.read_text(encoding="utf-8")
    rel = _rel(path, root)
    found = {key: value.strip() for key, value in common.REFERENCE_META_RE.findall(text)}
    required = ("Source", "Publisher", "Version or date", "Last reviewed", "Status", "Superseded by")
    for key in required:
        if not found.get(key):
            issues.append(Issue("error", rel, f"reference metadata is missing '{key}'"))
    if found.get("Status"):
        status = found["Status"].strip().strip("`").lower()
        if status not in common.ALLOWED_REFERENCE_STATUSES:
            issues.append(
                Issue(
                    "error",
                    rel,
                    f"reference status must be final, draft, or living (got '{found['Status']}')",
                )
            )
    reviewed = found.get("Last reviewed", "").strip().strip("`")
    if reviewed:
        if not common.DATE_RE.match(reviewed):
            issues.append(Issue("error", rel, f"Last reviewed must be YYYY-MM-DD (got '{reviewed}')"))
        else:
            try:
                reviewed_date = date.fromisoformat(reviewed)
            except ValueError:
                issues.append(Issue("error", rel, f"Last reviewed is not a valid date: {reviewed}"))
            else:
                age = (today - reviewed_date).days
                if age > 180:
                    issues.append(
                        Issue("warning", rel, f"reference last reviewed {age} days ago (over 180)")
                    )


def _validate_fixture(
    fixture_path: Path, root: Path, seen_ids: dict[str, Path], issues: list[Issue]
) -> tuple[str | None, str | None]:
    rel = _rel(fixture_path, root)
    try:
        import yaml

        data = yaml.safe_load(fixture_path.read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001 - report any YAML read error
        issues.append(Issue("error", rel, f"fixture YAML does not parse: {exc}"))
        return None, None
    if not isinstance(data, dict):
        issues.append(Issue("error", rel, "fixture must be a YAML mapping"))
        return None, None
    for field in common.REQUIRED_FIXTURE_FIELDS:
        if field not in data:
            issues.append(Issue("error", rel, f"fixture is missing required field '{field}'"))
    fixture_id = data.get("id")
    if not isinstance(fixture_id, str) or not fixture_id.strip():
        issues.append(Issue("error", rel, "fixture id must be a non-empty string"))
    else:
        if not common.FIXTURE_ID_RE.fullmatch(fixture_id):
            issues.append(
                Issue(
                    "error",
                    rel,
                    "fixture id must use lowercase letters, digits, and single hyphens",
                )
            )
        if fixture_id in seen_ids:
            issues.append(
                Issue("error", rel, f"duplicate fixture id '{fixture_id}' (also in {_rel(seen_ids[fixture_id], root)})")
            )
        else:
            seen_ids[fixture_id] = fixture_path

    category = data.get("category")
    if category not in common.ALLOWED_FIXTURE_CATEGORIES:
        issues.append(
            Issue(
                "error",
                rel,
                f"fixture category '{category}' is not one of {sorted(common.ALLOWED_FIXTURE_CATEGORIES)}",
            )
        )
    prompt = data.get("user_prompt")
    if not isinstance(prompt, str) or not prompt.strip():
        issues.append(Issue("error", rel, "user_prompt must be a non-empty string"))
    for field in ("attachments", "expected_behaviours", "forbidden_behaviours"):
        value = data.get(field)
        if not isinstance(value, list) or (field != "attachments" and not value):
            issues.append(Issue("error", rel, f"'{field}' must be a list" + (" with at least one item" if field != "attachments" else "")))
        elif any(not isinstance(item, str) or not item.strip() for item in value):
            issues.append(Issue("error", rel, f"'{field}' must contain non-empty strings"))
    judge = data.get("judge")
    if judge not in common.ALLOWED_JUDGES:
        issues.append(
            Issue("error", rel, f"judge must be one of {sorted(common.ALLOWED_JUDGES)}")
        )
    expected_skill = data.get("expected_skill")
    if expected_skill is not None:
        values = expected_skill if isinstance(expected_skill, list) else [expected_skill]
        if not values or any(
            not isinstance(item, str) or not item.strip() for item in values
        ):
            issues.append(
                Issue(
                    "error",
                    rel,
                    "'expected_skill' must be a skill name, 'none', or a non-empty list of them",
                )
            )
        else:
            for item in values:
                if item == common.EXPECTED_SKILL_NONE:
                    continue
                if not common.NAME_RE.fullmatch(item):
                    issues.append(
                        Issue(
                            "error",
                            rel,
                            f"'expected_skill' entry '{item}' must be a lowercase hyphenated "
                            f"skill name or '{common.EXPECTED_SKILL_NONE}'",
                        )
                    )
            if common.EXPECTED_SKILL_NONE in values and len(values) > 1:
                issues.append(
                    Issue(
                        "error",
                        rel,
                        f"'expected_skill' cannot mix '{common.EXPECTED_SKILL_NONE}' with skill names",
                    )
                )
    for field in ("family", "source", "severity"):
        if field not in data or data.get(field) is None:
            continue
        value = data.get(field)
        allowed = {
            "family": common.FIXTURE_FAMILIES,
            "source": common.FIXTURE_SOURCES,
            "severity": common.FIXTURE_SEVERITIES,
        }[field]
        if not isinstance(value, str) or value not in allowed:
            issues.append(
                Issue(
                    "error",
                    rel,
                    f"fixture {field} '{value}' must be one of {sorted(allowed)}",
                )
            )
    if "version" in data and data.get("version") is not None:
        version = data.get("version")
        if isinstance(version, bool) or not isinstance(version, int) or version < 1:
            issues.append(Issue("error", rel, "fixture version must be a positive integer"))
    for field in ("source_notes", "license"):
        if field in data and data.get(field) is not None:
            value = data.get(field)
            if not isinstance(value, str) or not value.strip():
                issues.append(Issue("error", rel, f"fixture {field} must be a non-empty string"))
    if "abstain_when" in data and data.get("abstain_when") is not None:
        value = data.get("abstain_when")
        if not isinstance(value, str) or not value.strip():
            issues.append(Issue("error", rel, "fixture abstain_when must be null or a non-empty string"))
    if data.get("source") == "adapted-from-public-benchmark":
        if not isinstance(data.get("license"), str) or not data.get("license", "").strip():
            issues.append(
                Issue(
                    "error",
                    rel,
                    "adapted-from-public-benchmark fixtures require a non-empty license",
                )
            )
    if judge == "deterministic":
        valid_assertions = 0
        for field in ("required_substrings", "forbidden_substrings"):
            if field not in data:
                continue
            value = data.get(field)
            if not isinstance(value, list) or any(
                not isinstance(item, str) or not item.strip() for item in value
            ):
                issues.append(
                    Issue("error", rel, f"'{field}' must be a list of non-empty strings")
                )
                continue
            valid_assertions += len(value)
        if valid_assertions == 0:
            issues.append(
                Issue(
                    "error",
                    rel,
                    "deterministic fixture requires at least one assertion "
                    "(required_substrings or forbidden_substrings)",
                )
            )
    family = data.get("family")
    return (
        category if isinstance(category, str) else None,
        family if isinstance(family, str) else None,
    )


def validate_skill(skill_dir: Path, today: date | None = None, max_file_kb: int = 512) -> list[Issue]:
    """Validate one skill directory and return all errors and warnings."""
    today = today or date.today()
    root = skill_dir.parent.parent
    issues: list[Issue] = []
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        return [Issue("error", _rel(skill_md, root), "skill has no SKILL.md")]
    rel_skill_md = _rel(skill_md, root)
    text = skill_md.read_text(encoding="utf-8")
    data, body, parse_errors = common.parse_frontmatter(text)
    for message in parse_errors:
        issues.append(Issue("error", rel_skill_md, message))
    if data is None:
        return issues

    name = data.get("name")
    if not isinstance(name, str) or not name:
        issues.append(Issue("error", rel_skill_md, "frontmatter 'name' is required"))
    else:
        if not common.NAME_RE.match(name) or len(name) > 64:
            issues.append(
                Issue("error", rel_skill_md, "name must use lowercase letters, digits, and single hyphens (max 64)")
            )
        if name != skill_dir.name:
            issues.append(Issue("error", rel_skill_md, f"name '{name}' must match directory '{skill_dir.name}'"))
    description = data.get("description")
    if not isinstance(description, str) or not description.strip():
        issues.append(Issue("error", rel_skill_md, "frontmatter 'description' is required"))
    else:
        if len(description) > 1024:
            issues.append(Issue("error", rel_skill_md, f"description is {len(description)} characters (max 1024)"))
        if not common.USE_WHEN_RE.search(description):
            issues.append(Issue("error", rel_skill_md, "description must include a 'Use when ...' clause"))
    metadata = data.get("metadata")
    if not isinstance(metadata, dict):
        issues.append(Issue("error", rel_skill_md, "frontmatter 'metadata' mapping is required"))
    else:
        version = metadata.get("version")
        if not isinstance(version, str) or not common.SEMVER_RE.match(version):
            issues.append(Issue("error", rel_skill_md, "metadata.version must be a semver string"))
        status = metadata.get("status")
        if status not in common.ALLOWED_STATUSES:
            issues.append(
                Issue("error", rel_skill_md, f"metadata.status must be one of {sorted(common.ALLOWED_STATUSES)}")
            )
        pillar = metadata.get("pillar")
        if pillar is not None and pillar not in common.ALLOWED_PILLARS:
            issues.append(Issue("error", rel_skill_md, f"metadata.pillar '{pillar}' is not valid"))

    headings = [h.strip().rstrip("#").strip().lower() for h in _markdown_h2(body)]
    for section in common.REQUIRED_SECTIONS:
        if section.lower() not in headings:
            issues.append(Issue("error", rel_skill_md, f"required section '## {section}' is missing"))
    status_value = metadata.get("status") if isinstance(metadata, dict) else None
    if status_value in {"preview", "beta", "stable"}:
        for section in common.SECTIONS_REQUIRED_FROM_PREVIEW:
            if section.lower() not in headings:
                issues.append(
                    Issue(
                        "error",
                        rel_skill_md,
                        f"status '{status_value}' requires section '## {section}' "
                        "(see docs/skill-quality-rubric.md section 8)",
                    )
                )

    line_count = len(text.splitlines())
    if line_count > 500:
        issues.append(Issue("warning", rel_skill_md, f"SKILL.md has {line_count} lines (budget is about 500)"))
    token_est = common.estimate_tokens(body)
    if token_est > 5000:
        issues.append(
            Issue("warning", rel_skill_md, f"SKILL.md body is about {token_est} tokens (budget is about 5000)")
        )

    references_dir = skill_dir / "references"
    if not references_dir.is_dir() or not any(references_dir.glob("*.md")):
        issues.append(Issue("error", _rel(references_dir, root), "skill needs at least one references/*.md file"))

    markdown_files = sorted(skill_dir.rglob("*.md"))
    for md_path in markdown_files:
        md_text = md_path.read_text(encoding="utf-8")
        for target in common.iter_markdown_links(md_text):
            _check_relative_target(skill_dir, md_path.parent, target, issues, _rel(md_path, root))
        if md_path == skill_md:
            for code_path in common.SKILL_PATH_RE.findall(md_text):
                _check_relative_target(skill_dir, skill_dir, code_path, issues, _rel(md_path, root))

    if references_dir.is_dir():
        for reference in sorted(references_dir.rglob("*.md")):
            rel_ref = reference.relative_to(references_dir)
            if len(rel_ref.parts) > 1:
                issues.append(Issue("error", _rel(reference, root), "reference files must be one level deep in references/"))
            _check_reference_metadata(reference, today, issues, root)

    tests_dir = skill_dir / "tests"
    fixtures: list[Path] = []
    if not tests_dir.is_dir():
        issues.append(Issue("error", _rel(tests_dir, root), "skill has no tests/ directory"))
    else:
        fixtures = sorted(tests_dir.glob("*.y*ml"))
        if not fixtures:
            issues.append(Issue("error", _rel(tests_dir, root), "skill has no YAML fixtures"))
    seen_ids: dict[str, Path] = {}
    counts = {category: 0 for category in common.ALLOWED_FIXTURE_CATEGORIES}
    family_counts = {family: 0 for family in common.FIXTURE_FAMILIES}
    for fixture_path in fixtures:
        category, family = _validate_fixture(fixture_path, root, seen_ids, issues)
        if category in counts:
            counts[category] += 1
        if family in family_counts:
            family_counts[family] += 1
    for category, minimum in common.REQUIRED_FIXTURE_COUNTS.items():
        if counts[category] < minimum:
            issues.append(
                Issue(
                    "error",
                    _rel(tests_dir, root),
                    f"fixture category '{category}' has {counts[category]} case(s); need at least {minimum}",
                )
            )
    for family, minimum in common.REQUIRED_FIXTURE_FAMILIES.items():
        if family_counts[family] < minimum:
            issues.append(
                Issue(
                    "error",
                    _rel(tests_dir, root),
                    f"fixture family '{family}' has {family_counts[family]} case(s); need at least {minimum}",
                )
            )

    text_extensions = {".md", ".yaml", ".yml", ".json", ".txt", ".py", ".sh", ".toml", ".cfg", ".ini"}
    max_bytes = max_file_kb * 1024
    for path in sorted(p for p in skill_dir.rglob("*") if p.is_file()):
        rel_path = _rel(path, root)
        size = path.stat().st_size
        if size > max_bytes:
            issues.append(Issue("error", rel_path, f"file is {size} bytes (limit {max_file_kb} KB)"))
        if path.suffix.lower() not in text_extensions:
            continue
        try:
            file_text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            issues.append(Issue("error", rel_path, "text file is not valid UTF-8"))
            continue
        for line, label in common.find_secret_lines(file_text):
            issues.append(Issue("error", rel_path, f"possible {label} at line {line}"))
        for label, pattern in common.ABSOLUTE_PATH_PATTERNS:
            if pattern.search(file_text):
                issues.append(Issue("error", rel_path, f"absolute {label} is not allowed"))
        if common.PRIVATE_HOST_RE.search(file_text):
            issues.append(Issue("error", rel_path, "URL points to a private host"))
        if path == skill_md:
            for pattern in common.CLAIM_PATTERNS:
                match = pattern.search(file_text)
                if match:
                    issues.append(
                        Issue(
                            "warning",
                            rel_path,
                            f"possible overclaim '{match.group(0)}' needs human review",
                        )
                    )
    return issues


def _markdown_h2(body: str) -> list[str]:
    headings = []
    in_fence = False
    for line in body.splitlines():
        stripped = line.strip()
        if stripped.startswith("```"):
            in_fence = not in_fence
            continue
        if not in_fence and stripped.startswith("## "):
            headings.append(stripped[3:])
    return headings


def validate_catalogue(root: Path = common.ROOT) -> list[Issue]:
    """Check that skills/catalogue.yaml matches the installed skill directories."""
    issues: list[Issue] = []
    catalogue_path = root / "skills" / "catalogue.yaml"
    rel = _rel(catalogue_path, root)
    if not catalogue_path.is_file():
        return [Issue("error", rel, "skills/catalogue.yaml is missing")]
    try:
        import yaml

        data = yaml.safe_load(catalogue_path.read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001 - report any YAML read error
        return [Issue("error", rel, f"catalogue YAML does not parse: {exc}")]
    if not isinstance(data, dict):
        return [Issue("error", rel, "catalogue must be a YAML mapping")]

    library = data.get("library")
    if not isinstance(library, dict):
        issues.append(Issue("error", rel, "catalogue is missing a 'library' mapping"))
    else:
        for field in ("name", "version", "license"):
            value = library.get(field)
            if not isinstance(value, str) or not value.strip():
                issues.append(Issue("error", rel, f"library.{field} must be a non-empty string"))

    domains = data.get("domains")
    if not isinstance(domains, list) or not domains:
        issues.append(Issue("error", rel, "catalogue 'domains' must be a non-empty list"))
        return issues

    listed: list[str] = []
    for index, domain in enumerate(domains, start=1):
        if not isinstance(domain, dict):
            issues.append(Issue("error", rel, f"domain {index} must be a mapping"))
            continue
        name = domain.get("name")
        if not isinstance(name, str) or not name.strip():
            issues.append(Issue("error", rel, f"domain {index} has no non-empty name"))
        skills = domain.get("skills")
        if not isinstance(skills, list) or not skills:
            issues.append(Issue("error", rel, f"domain {index} must list at least one skill"))
            continue
        for skill in skills:
            if not isinstance(skill, str) or not skill.strip():
                issues.append(Issue("error", rel, f"domain {index} contains an empty skill name"))
                continue
            if not common.NAME_RE.fullmatch(skill):
                issues.append(
                    Issue("error", rel, f"skill '{skill}' must be a lowercase hyphenated name")
                )
            if skill in listed:
                issues.append(Issue("error", rel, f"skill '{skill}' is listed more than once"))
            else:
                listed.append(skill)

    skills_dir = root / "skills"
    actual = {
        path.name
        for path in skills_dir.iterdir()
        if path.is_dir() and not path.name.startswith(".")
    } if skills_dir.is_dir() else set()
    for skill in sorted(actual - set(listed)):
        issues.append(Issue("error", rel, f"skill directory '{skill}' is missing from the catalogue"))
    for skill in sorted(set(listed) - actual):
        issues.append(Issue("error", rel, f"catalogue entry '{skill}' has no skill directory"))
    return issues


def validate_repository(root: Path = common.ROOT, today: date | None = None, max_file_kb: int = 512) -> list[Issue]:
    issues: list[Issue] = []
    skills_dir = root / "skills"
    if not skills_dir.is_dir():
        return [Issue("error", _rel(skills_dir, root), "skills/ directory is missing")]
    skill_dirs = sorted(p for p in skills_dir.iterdir() if p.is_dir() and not p.name.startswith("."))
    if not skill_dirs:
        return [Issue("error", _rel(skills_dir, root), "no skill directories found")]
    for skill_dir in skill_dirs:
        issues.extend(validate_skill(skill_dir, today=today, max_file_kb=max_file_kb))
    issues.extend(validate_catalogue(root))
    return issues


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="*", help="Skill directories to check (default: all skills/*)")
    parser.add_argument("--root", type=Path, default=common.ROOT, help="Repository root")
    parser.add_argument("--today", help="Override today's date as YYYY-MM-DD")
    parser.add_argument("--max-file-kb", type=int, default=512)
    parser.add_argument("--strict", action="store_true", help="Treat warnings as failures")
    args = parser.parse_args(argv)
    today = date.fromisoformat(args.today) if args.today else date.today()
    root = args.root.resolve()
    if args.paths:
        issues: list[Issue] = []
        for raw in args.paths:
            issues.extend(validate_skill(Path(raw).resolve(), today=today, max_file_kb=args.max_file_kb))
    else:
        issues = validate_repository(root, today=today, max_file_kb=args.max_file_kb)
    errors = [issue for issue in issues if issue.level == "error"]
    warnings = [issue for issue in issues if issue.level == "warning"]
    for issue in issues:
        print(issue)
    print(f"{len(errors)} error(s), {len(warnings)} warning(s)")
    if errors or (args.strict and warnings):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
