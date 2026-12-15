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


def semantic_report_problems(data: dict) -> list[str]:
    """Check cross-field report invariants that JSON Schema cannot express."""
    problems: list[str] = []
    results = data.get("results", [])
    if not isinstance(results, list):
        return ["results must be a list"]
    seen_categories: set[object] = set()
    for index, result in enumerate(results):
        if not isinstance(result, dict):
            continue
        category = result.get("category", f"results[{index}]")
        if category in seen_categories:
            problems.append(f"duplicate result category '{category}'")
        seen_categories.add(category)
        n_cases = result.get("n_cases")
        n_trials = result.get("n_trials")
        missing = result.get("missing_observations", 0)
        counts = result.get("counts", [])
        if not isinstance(counts, list):
            continue
        denominators: set[int] = set()
        outcomes: list[object] = []
        total_count = 0
        for count in counts:
            if not isinstance(count, dict):
                continue
            outcome = count.get("outcome")
            if outcome in outcomes:
                problems.append(
                    f"result '{category}': duplicate outcome '{outcome}'"
                )
            outcomes.append(outcome)
            value = count.get("count")
            denominator = count.get("denominator")
            if isinstance(value, int) and isinstance(denominator, int):
                if value > denominator:
                    problems.append(
                        f"count {value} exceeds denominator {denominator} "
                        f"in result '{category}'"
                    )
                if isinstance(n_cases, int) and isinstance(n_trials, int):
                    total = n_cases * n_trials
                    if denominator > total:
                        problems.append(
                            f"result '{category}': denominator {denominator} exceeds "
                            f"n_cases * n_trials ({total})"
                        )
                denominators.add(denominator)
                total_count += value
            interval = count.get("confidence_interval")
            if isinstance(interval, dict):
                lower = interval.get("lower")
                upper = interval.get("upper")
                if (
                    isinstance(lower, (int, float))
                    and isinstance(upper, (int, float))
                    and lower > upper
                ):
                    problems.append(
                        f"result '{category}': confidence interval lower {lower} exceeds "
                        f"upper {upper} for outcome '{outcome}'"
                    )
        if len(denominators) > 1:
            problems.append(
                f"result '{category}': counts use different denominators "
                f"{sorted(denominators)}"
            )
        elif len(denominators) == 1 and isinstance(missing, int):
            denominator = next(iter(denominators))
            if total_count + missing != denominator:
                problems.append(
                    f"result '{category}': counts plus missing_observations "
                    f"({total_count + missing}) do not equal denominator {denominator}"
                )

    findings = data.get("findings", [])
    finding_ids: list[object] = []
    if isinstance(findings, list):
        for finding in findings:
            if not isinstance(finding, dict):
                continue
            finding_id = finding.get("id")
            if finding_id in finding_ids:
                problems.append(f"duplicate finding id '{finding_id}'")
            finding_ids.append(finding_id)
            refs = finding.get("evidence_refs")
            if not isinstance(refs, list) or not refs:
                problems.append(f"finding '{finding_id}': requires at least one evidence reference")
            elif any(not isinstance(ref, str) or not ref.strip() for ref in refs):
                problems.append(f"finding '{finding_id}': evidence_refs must contain non-empty strings")

    reproducibility = data.get("reproducibility")
    if isinstance(reproducibility, dict):
        for field in ("environment", "evidence_location"):
            value = reproducibility.get(field)
            if not isinstance(value, str) or not value.strip():
                problems.append(f"reproducibility.{field} must be a non-empty string")
        if not isinstance(reproducibility.get("dependency_versions"), dict):
            problems.append("reproducibility.dependency_versions must be an object")
    return problems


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
        for problem in semantic_report_problems(data):
            problems.append(f"{rel}: {problem}")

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

    semantic_invalid_dir = examples / "semantic-invalid"
    if not semantic_invalid_dir.is_dir():
        problems.append("need semantic-invalid report examples in schemas/examples/semantic-invalid")
    else:
        semantic_invalid_reports = sorted(semantic_invalid_dir.glob("*.json"))
        if len(semantic_invalid_reports) < 3:
            problems.append("need at least three semantic-invalid report examples")
        for path in semantic_invalid_reports:
            rel = str(path.relative_to(root))
            try:
                data = json.loads(path.read_text(encoding="utf-8"))
            except json.JSONDecodeError as exc:
                problems.append(f"{rel}: invalid JSON: {exc}")
                continue
            errors = list(report_validator.iter_errors(data))
            if errors:
                problems.append(
                    f"{rel}: semantic-invalid example must pass JSON Schema: {_error_summary(errors)}"
                )
            elif not semantic_report_problems(data):
                problems.append(f"{rel}: semantic-invalid example unexpectedly passed semantic checks")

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
            else:
                for problem in semantic_report_problems(data):
                    problems.append(f"{rel}: {problem}")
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
