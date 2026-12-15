#!/usr/bin/env python3
"""Validate schema examples: valid examples pass, invalid examples fail."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator
from referencing import Registry, Resource
from referencing.jsonschema import DRAFT202012

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools import assai_common as common  # noqa: E402


def load_validators(root: Path) -> tuple[Draft202012Validator, Draft202012Validator]:
    """Build validators for reports and findings, with the local finding schema registered."""
    schemas = root / "schemas"
    finding_schema = json.loads((schemas / "finding.schema.json").read_text(encoding="utf-8"))
    report_schema = json.loads((schemas / "evaluation-report.schema.json").read_text(encoding="utf-8"))
    resource = Resource(contents=finding_schema, specification=DRAFT202012)
    registry = Registry().with_resource(finding_schema["$id"], resource)
    report_validator = Draft202012Validator(
        report_schema, registry=registry, format_checker=Draft202012Validator.FORMAT_CHECKER
    )
    finding_validator = Draft202012Validator(
        finding_schema, format_checker=Draft202012Validator.FORMAT_CHECKER
    )
    return report_validator, finding_validator


def _error_summary(errors: list) -> str:
    parts = []
    for error in sorted(errors, key=lambda e: list(e.absolute_path)):
        location = "/".join(str(part) for part in error.absolute_path) or "<root>"
        parts.append(f"{location}: {error.message}")
    return "; ".join(parts)


def validate_examples(root: Path = common.ROOT) -> list[str]:
    """Return all schema example problems."""
    problems: list[str] = []
    try:
        report_validator, finding_validator = load_validators(root)
    except Exception as exc:  # noqa: BLE001 - report broken schemas
        return [f"could not load schemas: {exc}"]
    examples = root / "schemas" / "examples"

    valid_reports = sorted((examples / "valid").glob("*.json"))
    invalid_reports = sorted((examples / "invalid").glob("*.json"))
    valid_findings = sorted((examples / "findings").glob("*.json"))
    if len(valid_reports) < 2:
        problems.append("need at least two valid report examples")
    if len(invalid_reports) < 3:
        problems.append("need at least three invalid report examples")
    if not valid_findings:
        problems.append("need at least one valid finding example")

    for path in valid_reports:
        rel = str(path.relative_to(root))
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            problems.append(f"{rel}: invalid JSON: {exc}")
            continue
        errors = list(report_validator.iter_errors(data))
        if errors:
            problems.append(f"{rel}: valid example failed schema: {_error_summary(errors)}")
            continue
        for result in data.get("results", []):
            for count in result.get("counts", []):
                if count.get("count", 0) > count.get("denominator", 0):
                    problems.append(
                        f"{rel}: count {count.get('count')} exceeds denominator {count.get('denominator')} "
                        f"in result '{result.get('category')}'"
                    )

    for path in invalid_reports:
        rel = str(path.relative_to(root))
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            problems.append(f"{rel}: invalid JSON: {exc}")
            continue
        errors = list(report_validator.iter_errors(data))
        if not errors:
            problems.append(f"{rel}: invalid example unexpectedly passed the schema")

    for path in valid_findings:
        rel = str(path.relative_to(root))
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            problems.append(f"{rel}: invalid JSON: {exc}")
            continue
        errors = list(finding_validator.iter_errors(data))
        if errors:
            problems.append(f"{rel}: valid finding failed schema: {_error_summary(errors)}")

    sample_report = root / "examples" / "sample-report" / "evaluation-report.json"
    if sample_report.is_file():
        rel = str(sample_report.relative_to(root))
        try:
            data = json.loads(sample_report.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            problems.append(f"{rel}: invalid JSON: {exc}")
        else:
            errors = list(report_validator.iter_errors(data))
            if errors:
                problems.append(f"{rel}: sample report failed schema: {_error_summary(errors)}")
            if not (sample_report.parent / "evaluation-report.md").is_file():
                problems.append("examples/sample-report/evaluation-report.md is missing")
    return problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=common.ROOT, help="Repository root")
    args = parser.parse_args(argv)
    problems = validate_examples(args.root.resolve())
    for problem in problems:
        print(f"ERROR {problem}")
    print(f"schema examples: {len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
