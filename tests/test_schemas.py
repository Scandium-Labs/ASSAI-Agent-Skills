"""Tests for schemas and schema examples."""

from __future__ import annotations

import copy
import json
from pathlib import Path

from tools.validate_examples import load_validators, validate_examples

ROOT = Path(__file__).resolve().parent.parent


def valid_report():
    return json.loads((ROOT / "schemas" / "examples" / "valid" / "report-valid-01.json").read_text(encoding="utf-8"))


def invalid_errors(validator, report):
    return list(validator.iter_errors(report))


def test_real_examples_validate():
    assert validate_examples(ROOT) == []


def test_schema_has_no_overall_score_field():
    schema = json.loads((ROOT / "schemas" / "evaluation-report.schema.json").read_text(encoding="utf-8"))
    assert "overall_score" not in schema["properties"]
    assert "summary_status" in schema["dependentRequired"]
    assert schema["dependentRequired"]["summary_status"] == ["coverage"]


def test_valid_example_passes_both_validators():
    report_validator, finding_validator = load_validators(ROOT)
    report = valid_report()
    assert invalid_errors(report_validator, report) == []
    assert invalid_errors(finding_validator, report["findings"][0]) == []


def test_overall_score_is_rejected():
    report_validator, _ = load_validators(ROOT)
    report = valid_report()
    report["overall_score"] = 95
    assert invalid_errors(report_validator, report)


def test_empty_limitations_rejected():
    report_validator, _ = load_validators(ROOT)
    report = valid_report()
    report["limitations"] = {
        "untested_areas": [],
        "assumptions": [],
        "uncertainty_notes": [],
        "evaluator_disagreement": [],
    }
    assert invalid_errors(report_validator, report)


def test_summary_status_requires_coverage():
    report_validator, _ = load_validators(ROOT)
    report = valid_report()
    del report["coverage"]
    assert any("coverage" in error.message for error in invalid_errors(report_validator, report))


def test_missing_denominator_rejected():
    report_validator, _ = load_validators(ROOT)
    report = valid_report()
    del report["results"][0]["counts"][0]["denominator"]
    assert invalid_errors(report_validator, report)


def test_finding_requires_separate_severity_and_confidence():
    report_validator, finding_validator = load_validators(ROOT)
    report = valid_report()
    finding = copy.deepcopy(report["findings"][0])
    del finding["confidence"]
    report["findings"] = [finding]
    assert invalid_errors(report_validator, report)
    finding_2 = copy.deepcopy(report["findings"][0]) if report["findings"] else copy.deepcopy(valid_report()["findings"][0])
    finding_2["confidence"] = "critical"
    assert invalid_errors(finding_validator, finding_2)


def test_count_over_denominator_fails_semantic_check(tmp_path):
    examples = tmp_path / "schemas" / "examples"
    for sub in ("valid", "invalid", "findings"):
        (examples / sub).mkdir(parents=True)
    for name in ("finding.schema.json", "evaluation-report.schema.json"):
        (tmp_path / "schemas" / name).write_text((ROOT / "schemas" / name).read_text(encoding="utf-8"), encoding="utf-8")
    report = valid_report()
    report["results"][0]["counts"][0]["count"] = 999
    (examples / "valid" / "report-valid-01.json").write_text(json.dumps(report), encoding="utf-8")
    (examples / "valid" / "report-valid-02.json").write_text(
        (ROOT / "schemas" / "examples" / "valid" / "report-valid-02.json").read_text(encoding="utf-8"), encoding="utf-8"
    )
    for path in (ROOT / "schemas" / "examples" / "invalid").glob("*.json"):
        (examples / "invalid" / path.name).write_text(path.read_text(encoding="utf-8"), encoding="utf-8")
    (examples / "findings" / "finding-valid-01.json").write_text(
        (ROOT / "schemas" / "examples" / "findings" / "finding-valid-01.json").read_text(encoding="utf-8"),
        encoding="utf-8",
    )
    problems = validate_examples(tmp_path)
    assert any("exceeds denominator" in problem for problem in problems)


def test_all_invalid_examples_fail_for_their_reason():
    report_validator, _ = load_validators(ROOT)
    invalid_dir = ROOT / "schemas" / "examples" / "invalid"
    files = sorted(invalid_dir.glob("*.json"))
    assert len(files) >= 3
    for path in files:
        data = json.loads(path.read_text(encoding="utf-8"))
        assert invalid_errors(report_validator, data), path.name
