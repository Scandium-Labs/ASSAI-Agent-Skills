"""Tests for the routing failure register and parser verification notes."""

from __future__ import annotations

import json
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
REGISTER_PATH = ROOT / "evals" / "routing" / "failure-register.yaml"
SUMMARY_PATH = (
    ROOT / "evals" / "results" / "2026-12-17-routing-subset-self-review" / "summary.json"
)
CASES_PATH = ROOT / "evals" / "routing" / "cases.yaml"
REQUIRED_FIELDS = (
    "case_id",
    "kind",
    "expected_skill_set",
    "actual_skill_set",
    "error_type",
    "timeout",
    "confusable_neighbour",
    "description_issue",
    "scope_issue",
    "runtime_issue",
    "parser_status",
    "remediation",
    "regression_case",
)
ERROR_TYPES = {
    "wrong_skill",
    "extra_skill",
    "miss",
    "multi_skill_failure",
    "parser_error",
    "timeout",
}
PARSER_STATUSES = {
    "verified_skill_events",
    "missed_direct_read",
    "no_skill_access_observed",
}


def _register() -> dict:
    return yaml.safe_load(REGISTER_PATH.read_text(encoding="utf-8"))


def _cases() -> dict:
    return yaml.safe_load(CASES_PATH.read_text(encoding="utf-8"))


def test_failure_register_covers_every_mismatch_and_timeout():
    register = _register()
    summary = json.loads(SUMMARY_PATH.read_text(encoding="utf-8"))
    expected_ids = {
        case["id"]
        for case in summary["cases"]
        if set(case["selected_skills"]) != set(case["expected_skills"])
        or case["exit"] == 124
    }
    register_ids = {entry["case_id"] for entry in register["cases"]}
    assert register_ids == expected_ids
    assert len(register["cases"]) == 12
    assert register["parser_validation"]["cases_inspected"] == 12


def test_failure_register_entries_are_consistent_with_summary_and_cases():
    register = _register()
    summary = {
        case["id"]: case for case in json.loads(SUMMARY_PATH.read_text())["cases"]
    }
    suite_cases = {case["id"] for case in _cases()["cases"]}
    skills = {
        path.name
        for path in (ROOT / "skills").iterdir()
        if path.is_dir() and not path.name.startswith(".")
    }
    ids: set[str] = set()
    for entry in register["cases"]:
        case_id = entry["case_id"]
        assert case_id not in ids
        ids.add(case_id)
        assert all(field in entry for field in REQUIRED_FIELDS), case_id
        assert entry["error_type"] in ERROR_TYPES, case_id
        assert entry["parser_status"] in PARSER_STATUSES, case_id
        assert entry["regression_case"] in suite_cases, case_id
        source = summary[case_id]
        assert entry["kind"] == source["kind"]
        assert entry["expected_skill_set"] == source["expected_skills"]
        assert entry["actual_skill_set"] == source["selected_skills"]
        assert entry["timeout"] is (source["exit"] == 124)
        for field in (
            "description_issue",
            "scope_issue",
            "runtime_issue",
            "remediation",
        ):
            assert isinstance(entry[field], str) and entry[field].strip(), (case_id, field)
        for field in (
            "expected_skill_set",
            "actual_skill_set",
            "observed_direct_skill_reads",
        ):
            for skill in entry.get(field, []):
                assert skill in skills, (case_id, skill)
        if entry["parser_status"] == "missed_direct_read":
            assert entry.get("observed_direct_skill_reads"), case_id
        if entry["error_type"] == "timeout":
            assert entry["timeout"] is True, case_id


def test_failure_analysis_document_links_register_and_source_result():
    text = (ROOT / "evals" / "routing" / "failure-analysis-2026-12-17.md").read_text(
        encoding="utf-8"
    )
    assert "failure-register.yaml" in text
    assert "2026-12-17-routing-subset-self-review" in text
    assert "12" in text
    assert "SELF_REVIEWED" in text
    assert "parser" in text.lower()
