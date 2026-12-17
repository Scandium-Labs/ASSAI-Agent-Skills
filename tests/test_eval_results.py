"""Tests for published evaluation result bundles and integrity validation."""

from __future__ import annotations

import json
from pathlib import Path

import pytest
import yaml

from tools.validate_eval_results import load_protocol, validate_repository, validate_result_bundle

ROOT = Path(__file__).resolve().parent.parent
RESULTS = ROOT / "evals" / "results"


def _has_path(data: dict, dotted: str) -> bool:
    current = data
    for part in dotted.split("."):
        if not isinstance(current, dict) or part not in current:
            return False
        current = current[part]
    return True


def _published_dirs() -> list[Path]:
    return sorted(path for path in RESULTS.iterdir() if path.is_dir())


def _minimal_bundle(tmp_path: Path) -> Path:
    bundle = tmp_path / "evals" / "results" / "2026-12-19-test-self-review"
    bundle.mkdir(parents=True)
    manifest = {
        "suite": "assai-test-suite-v1",
        "run_id": "test-run",
        "protocol_version": 1,
        "skill": {
            "name": "assai-test-skill",
            "git_commit": "a" * 40,
            "content_hash": "b" * 64,
            "suite_hash": "c" * 64,
        },
        "condition": "assai",
        "agent": {"runtime": "OpenCode", "version": "v1"},
        "model": {"provider": "test", "id": "test-model", "version": "not-recorded"},
        "environment": {
            "image_or_snapshot": "not-recorded",
            "tools_manifest_hash": "not-recorded",
            "permissions": "synthetic only",
        },
        "budget": {
            "max_steps": "not-recorded",
            "max_tool_calls": "not-recorded",
            "timeout_seconds": 10,
            "token_limit": "not-recorded",
        },
        "trials": {"distinct_tasks": 1, "repetitions_per_task": 1, "total_trials": 1},
        "graders": ["deterministic-test-v1"],
        "results": {
            "passed_trials": "not-recorded",
            "total_trials": 1,
            "critical_failures": 0,
            "completed_trials": 1,
            "timeouts": 0,
        },
        "review_state": "SELF_REVIEWED",
        "limitations": ["synthetic test limitation"],
    }
    summary = {
        "suite": "assai-test-suite-v1",
        "run_id": "test-run",
        "review_state": "SELF_REVIEWED",
        "human_reviewed": False,
        "distinct_tasks": 1,
        "repetitions_per_task": 1,
        "total_trials": 1,
        "completed_trials": 1,
        "execution_errors": 0,
        "timeouts": 0,
        "cases": [{"id": "case-1", "exit": 0}],
    }
    report = (
        "# Test Self-Review\n\n"
        "- Run ID: `test-run`\n\n"
        "Status: **SELF_REVIEWED**. No human review was completed.\n"
    )
    (bundle / "manifest.yaml").write_text(yaml.safe_dump(manifest, sort_keys=False), encoding="utf-8")
    (bundle / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    (bundle / "report.md").write_text(report, encoding="utf-8")
    return bundle


def _problems(bundle: Path, tmp_path: Path) -> list[str]:
    return validate_result_bundle(bundle, protocol=load_protocol(ROOT), root=tmp_path)


def test_at_least_three_result_bundles_are_published():
    dirs = _published_dirs()
    assert len(dirs) >= 3
    for directory in dirs:
        assert (directory / "manifest.yaml").is_file(), directory
        assert (directory / "summary.json").is_file(), directory
        assert (directory / "report.md").is_file(), directory


def test_result_bundles_follow_protocol_and_do_not_include_transcripts():
    protocol = yaml.safe_load((ROOT / "evals" / "protocol.yaml").read_text(encoding="utf-8"))
    for directory in _published_dirs():
        manifest = yaml.safe_load(
            (directory / "manifest.yaml").read_text(encoding="utf-8")
        )
        missing = [
            field
            for field in protocol["required_manifest_fields"]
            if not _has_path(manifest, field)
        ]
        assert missing == [], f"{directory.name}: missing {missing}"
        assert manifest["protocol_version"] == protocol["protocol_version"]
        assert manifest["review_state"] in {
            "UNREVIEWED",
            "SELF_REVIEWED",
            "INDEPENDENTLY_REVIEWED",
        }
        assert isinstance(manifest["limitations"], list) and manifest["limitations"]

        summary = json.loads((directory / "summary.json").read_text(encoding="utf-8"))
        assert summary["run_id"] == manifest["run_id"]
        assert summary["review_state"] == manifest["review_state"]
        assert isinstance(summary["total_trials"], int) and summary["total_trials"] > 0

        report = (directory / "report.md").read_text(encoding="utf-8")
        assert "SELF_REVIEWED" in report or "UNREVIEWED" in report
        assert not list(directory.glob("*.txt"))
        assert not list(directory.glob("*.err"))
        assert not list(directory.glob("*.jsonl"))


def test_real_repository_result_bundles_are_valid():
    assert validate_repository() == []


def test_minimal_bundle_is_valid(tmp_path):
    bundle = _minimal_bundle(tmp_path)
    assert _problems(bundle, tmp_path) == []


def test_missing_result_file_fails(tmp_path):
    bundle = _minimal_bundle(tmp_path)
    (bundle / "report.md").unlink()
    assert any("missing result file" in problem for problem in _problems(bundle, tmp_path))


def test_raw_transcript_file_fails(tmp_path):
    bundle = _minimal_bundle(tmp_path)
    (bundle / "transcript.txt").write_text("raw output\n", encoding="utf-8")
    assert any("unexpected result file" in problem for problem in _problems(bundle, tmp_path))


def test_missing_required_manifest_field_fails(tmp_path):
    bundle = _minimal_bundle(tmp_path)
    manifest = yaml.safe_load((bundle / "manifest.yaml").read_text(encoding="utf-8"))
    del manifest["limitations"]
    (bundle / "manifest.yaml").write_text(yaml.safe_dump(manifest, sort_keys=False), encoding="utf-8")
    assert any("missing required field 'limitations'" in problem for problem in _problems(bundle, tmp_path))


def test_run_id_mismatch_fails(tmp_path):
    bundle = _minimal_bundle(tmp_path)
    summary = json.loads((bundle / "summary.json").read_text(encoding="utf-8"))
    summary["run_id"] = "different-run"
    (bundle / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    assert any("summary run_id must match" in problem for problem in _problems(bundle, tmp_path))


def test_report_missing_run_id_fails(tmp_path):
    bundle = _minimal_bundle(tmp_path)
    report = (bundle / "report.md").read_text(encoding="utf-8").replace(
        "- Run ID: `test-run`\n", ""
    )
    (bundle / "report.md").write_text(report, encoding="utf-8")
    assert any("report must include the run_id" in problem for problem in _problems(bundle, tmp_path))


def test_independent_review_without_human_review_fails(tmp_path):
    bundle = _minimal_bundle(tmp_path)
    manifest = yaml.safe_load((bundle / "manifest.yaml").read_text(encoding="utf-8"))
    summary = json.loads((bundle / "summary.json").read_text(encoding="utf-8"))
    manifest["review_state"] = "INDEPENDENTLY_REVIEWED"
    summary["review_state"] = "INDEPENDENTLY_REVIEWED"
    summary["human_reviewed"] = False
    (bundle / "manifest.yaml").write_text(yaml.safe_dump(manifest, sort_keys=False), encoding="utf-8")
    (bundle / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    assert any("human_reviewed false cannot coexist" in problem for problem in _problems(bundle, tmp_path))


def test_trial_arithmetic_and_case_count_fail(tmp_path):
    bundle = _minimal_bundle(tmp_path)
    summary = json.loads((bundle / "summary.json").read_text(encoding="utf-8"))
    summary["completed_trials"] = 2
    (bundle / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    problems = _problems(bundle, tmp_path)
    assert any("completed + execution_errors + timeouts must equal total_trials" in problem for problem in problems)
    assert any("per-case completed count does not match" in problem for problem in problems)


def test_metric_value_and_interval_bounds_fail(tmp_path):
    bundle = _minimal_bundle(tmp_path)
    summary = json.loads((bundle / "summary.json").read_text(encoding="utf-8"))
    summary["metrics"] = {
        "recall_at_1": {
            "n": 9,
            "denominator": 14,
            "value": 0.9,
            "wilson_95": [0.9, 0.1],
        }
    }
    (bundle / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    problems = _problems(bundle, tmp_path)
    assert any("does not match 9/14" in problem for problem in problems)
    assert any("bounds must be ordered" in problem for problem in problems)


def test_zero_metric_denominator_fails(tmp_path):
    bundle = _minimal_bundle(tmp_path)
    summary = json.loads((bundle / "summary.json").read_text(encoding="utf-8"))
    summary["metrics"] = {
        "recall_at_1": {
            "n": 0,
            "denominator": 0,
            "value": 0.0,
            "wilson_95": [0.0, 0.0],
        }
    }
    (bundle / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    assert any("denominator must be positive" in problem for problem in _problems(bundle, tmp_path))


def test_invalid_hash_and_claimed_passed_trials_fail(tmp_path):
    bundle = _minimal_bundle(tmp_path)
    manifest = yaml.safe_load((bundle / "manifest.yaml").read_text(encoding="utf-8"))
    manifest["skill"]["git_commit"] = "deadbeef"
    manifest["results"]["passed_trials"] = 1
    (bundle / "manifest.yaml").write_text(yaml.safe_dump(manifest, sort_keys=False), encoding="utf-8")
    problems = _problems(bundle, tmp_path)
    assert any("skill.git_commit must be a 40-character" in problem for problem in problems)
    assert any("unreviewed result cannot claim integer passed_trials" in problem for problem in problems)


def test_missing_no_human_review_statement_fails(tmp_path):
    bundle = _minimal_bundle(tmp_path)
    report = (bundle / "report.md").read_text(encoding="utf-8").replace(
        "No human review was completed.", "Review complete."
    )
    (bundle / "report.md").write_text(report, encoding="utf-8")
    assert any("must state that no human reviewed it" in problem for problem in _problems(bundle, tmp_path))
