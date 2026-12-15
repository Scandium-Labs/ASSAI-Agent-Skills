"""Tests for schemas and schema examples."""

from __future__ import annotations

import copy
import json
from pathlib import Path

from tools.validate_examples import load_validators, semantic_report_problems, validate_examples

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


def test_semantic_checks_catch_inconsistent_reports():
    report = valid_report()
    sum_mismatch = copy.deepcopy(report)
    sum_mismatch["results"][0]["counts"][1]["count"] = 0
    assert any(
        "do not equal denominator" in problem
        for problem in semantic_report_problems(sum_mismatch)
    )

    denominator_too_large = copy.deepcopy(report)
    denominator_too_large["results"][0]["counts"][0]["denominator"] = 99
    assert any(
        "exceeds n_cases * n_trials" in problem
        for problem in semantic_report_problems(denominator_too_large)
    )

    missing_reconciles = copy.deepcopy(sum_mismatch)
    missing_reconciles["results"][0]["missing_observations"] = 1
    assert semantic_report_problems(missing_reconciles) == []

    bad_interval = copy.deepcopy(report)
    bad_interval["results"][0]["counts"][0]["confidence_interval"] = {
        "lower": 0.8,
        "upper": 0.2,
        "level": 0.95,
    }
    assert any(
        "confidence interval lower" in problem
        for problem in semantic_report_problems(bad_interval)
    )

    duplicate_outcome = copy.deepcopy(report)
    duplicate_outcome["results"][0]["counts"][1]["outcome"] = duplicate_outcome["results"][0]["counts"][0]["outcome"]
    assert any(
        "duplicate outcome" in problem for problem in semantic_report_problems(duplicate_outcome)
    )

    different_denominators = copy.deepcopy(report)
    different_denominators["results"][0]["counts"][1]["denominator"] = 5
    assert any(
        "different denominators" in problem
        for problem in semantic_report_problems(different_denominators)
    )

    duplicate_finding = copy.deepcopy(report)
    duplicate_finding["findings"].append(copy.deepcopy(duplicate_finding["findings"][0]))
    assert any(
        "duplicate finding id" in problem for problem in semantic_report_problems(duplicate_finding)
    )

    no_evidence = copy.deepcopy(report)
    del no_evidence["findings"][0]["evidence_refs"]
    assert any(
        "requires at least one evidence reference" in problem
        for problem in semantic_report_problems(no_evidence)
    )

    bad_repro = copy.deepcopy(report)
    bad_repro["reproducibility"]["environment"] = " "
    assert any(
        "reproducibility.environment" in problem for problem in semantic_report_problems(bad_repro)
    )


def test_semantic_invalid_examples_pass_schema_but_fail_semantics():
    report_validator, _ = load_validators(ROOT)
    files = sorted((ROOT / "schemas" / "examples" / "semantic-invalid").glob("*.json"))
    assert len(files) >= 3
    for path in files:
        data = json.loads(path.read_text(encoding="utf-8"))
        assert invalid_errors(report_validator, data) == [], path.name
        assert semantic_report_problems(data), path.name


def test_confidence_interval_schema_accepts_valid_interval():
    report_validator, _ = load_validators(ROOT)
    report = valid_report()
    report["results"][0]["counts"][0]["confidence_interval"] = {
        "lower": 0.55,
        "upper": 0.99,
        "level": 0.95,
        "method": "Wilson score",
    }
    assert invalid_errors(report_validator, report) == []
    assert semantic_report_problems(report) == []
    report["results"][0]["counts"][0]["confidence_interval"]["level"] = 1.5
    assert invalid_errors(report_validator, report)
