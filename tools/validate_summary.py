#!/usr/bin/env python3
"""Validate the machine-readable ASSAI validation summary against the repository."""

from __future__ import annotations

import argparse
import re
import sys
from datetime import date
from pathlib import Path
from typing import Any

import yaml

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools import assai_common as common  # noqa: E402

EVIDENCE_AREAS = (
    "package_conformance",
    "repository_checks",
    "content_quality",
    "discovery_routing",
    "task_effectiveness",
    "safety_security",
    "runtime_compatibility",
)
EVIDENCE_STATUSES = {
    "verified-in-ci",
    "format-validated",
    "fixture-tested",
    "runtime-smoke-tested",
    "behaviourally-evaluated",
    "comparatively-evaluated",
    "self-reviewed-exploratory",
    "expert-reviewed",
    "maintainer-reviewed",
    "not-yet-evaluated",
}
COUNT_KEYS = ("skills", "domains", "fixtures", "references", "examples")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def _repository_counts(root: Path) -> dict[str, int] | None:
    skills_dir = root / "skills"
    catalogue_path = skills_dir / "catalogue.yaml"
    if not skills_dir.is_dir() or not catalogue_path.is_file():
        return None
    try:
        catalogue = yaml.safe_load(catalogue_path.read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001 - caller reports the read error separately
        return None
    if not isinstance(catalogue, dict) or not isinstance(catalogue.get("domains"), list):
        return None
    return {
        "skills": len([p for p in skills_dir.iterdir() if p.is_dir() and not p.name.startswith(".")]),
        "domains": len(catalogue["domains"]),
        "fixtures": len(list(skills_dir.glob("*/tests/*.yaml"))),
        "references": len(list(skills_dir.glob("*/references/*.md"))),
        "examples": len(list(skills_dir.glob("*/examples/*.md"))),
    }


def _skill_metadata(root: Path) -> list[tuple[str, str | None, str | None]]:
    result = []
    for skill_md in sorted((root / "skills").glob("*/SKILL.md")):
        data, _, _ = common.parse_frontmatter(skill_md.read_text(encoding="utf-8"))
        metadata = data.get("metadata") if isinstance(data, dict) else None
        version = metadata.get("version") if isinstance(metadata, dict) else None
        status = metadata.get("status") if isinstance(metadata, dict) else None
        result.append((skill_md.parent.name, version, status))
    return result


def validate_summary(root: Path = common.ROOT) -> list[str]:
    """Return all validation-summary problems for the repository at root."""
    problems: list[str] = []
    summary_path = root / "docs" / "validation-summary.yaml"
    rel = str(summary_path.relative_to(root)) if summary_path.is_relative_to(root) else str(summary_path)
    if not summary_path.is_file():
        return [f"{rel} is missing"]
    try:
        data = yaml.safe_load(summary_path.read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001 - report any YAML parse error
        return [f"{rel}: YAML does not parse: {exc}"]
    if not isinstance(data, dict):
        return [f"{rel}: must be a YAML mapping"]

    if data.get("schema_version") != 1:
        problems.append(f"{rel}: schema_version must be 1")
    as_of = data.get("as_of")
    if not isinstance(as_of, str) or not DATE_RE.fullmatch(as_of):
        problems.append(f"{rel}: as_of must be YYYY-MM-DD")
    else:
        try:
            date.fromisoformat(as_of)
        except ValueError:
            problems.append(f"{rel}: as_of is not a valid date")

    release = data.get("release")
    if not isinstance(release, dict):
        problems.append(f"{rel}: release must be a mapping")
    else:
        for field in ("repository", "skill_version", "skill_status"):
            value = release.get(field)
            if not isinstance(value, str) or not value.strip():
                problems.append(f"{rel}: release.{field} must be a non-empty string")
        repository = release.get("repository")
        if isinstance(repository, str) and repository.startswith("v"):
            changelog = root / "CHANGELOG.md"
            if changelog.is_file():
                heading = f"## [{repository[1:]}]"
                if heading not in changelog.read_text(encoding="utf-8"):
                    problems.append(f"{rel}: release {repository} has no {heading} entry in CHANGELOG.md")
            else:
                problems.append(f"{rel}: CHANGELOG.md is missing")
        skill_version = release.get("skill_version")
        skill_status = release.get("skill_status")
        skills = _skill_metadata(root)
        if not skills:
            problems.append(f"{rel}: no skills/*/SKILL.md files found")
        for name, version, status in skills:
            if version != skill_version:
                problems.append(
                    f"{rel}: skill {name} version {version!r} does not match release.skill_version {skill_version!r}"
                )
            if status != skill_status:
                problems.append(
                    f"{rel}: skill {name} status {status!r} does not match release.skill_status {skill_status!r}"
                )

    counts = data.get("counts")
    actual = _repository_counts(root)
    if not isinstance(counts, dict):
        problems.append(f"{rel}: counts must be a mapping")
    elif actual is None:
        problems.append(f"{rel}: could not compute repository counts from skills/ and catalogue")
    else:
        for key in COUNT_KEYS:
            value = counts.get(key)
            if isinstance(value, bool) or not isinstance(value, int) or value < 0:
                problems.append(f"{rel}: counts.{key} must be a non-negative integer")
            elif value != actual[key]:
                problems.append(
                    f"{rel}: counts.{key} is {value}, repository has {actual[key]}"
                )
        extra = sorted(set(counts) - set(COUNT_KEYS))
        if extra:
            problems.append(f"{rel}: unknown counts key(s): {', '.join(extra)}")

    evidence = data.get("evidence")
    if not isinstance(evidence, dict):
        problems.append(f"{rel}: evidence must be a mapping")
    else:
        missing = [area for area in EVIDENCE_AREAS if area not in evidence]
        extra = sorted(set(evidence) - set(EVIDENCE_AREAS))
        if missing:
            problems.append(f"{rel}: evidence is missing area(s): {', '.join(missing)}")
        if extra:
            problems.append(f"{rel}: unknown evidence area(s): {', '.join(extra)}")
        for area in EVIDENCE_AREAS:
            entry = evidence.get(area)
            if not isinstance(entry, dict):
                problems.append(f"{rel}: evidence.{area} must be a mapping")
                continue
            status = entry.get("status")
            if status not in EVIDENCE_STATUSES:
                problems.append(
                    f"{rel}: evidence.{area}.status must be one of {sorted(EVIDENCE_STATUSES)}"
                )
            detail = entry.get("detail")
            if not isinstance(detail, str) or not detail.strip():
                problems.append(f"{rel}: evidence.{area}.detail must be a non-empty string")
    return problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=common.ROOT, help="Repository root")
    args = parser.parse_args(argv)
    problems = validate_summary(args.root.resolve())
    for problem in problems:
        print(f"ERROR {problem}")
    print(f"validation summary: {len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
