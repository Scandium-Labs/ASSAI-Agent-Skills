"""Tests for tools/validate_summary.py."""

from __future__ import annotations

from pathlib import Path

import yaml

from tools.validate_summary import EVIDENCE_STATUSES, validate_summary


def _write_minimal_summary_repo(root: Path) -> Path:
    skill = root / "skills" / "alpha-skill"
    for directory in ("tests", "references", "examples"):
        (skill / directory).mkdir(parents=True)
    (skill / "SKILL.md").write_text(
        "---\n"
        "name: alpha-skill\n"
        "description: Test skill. Use when testing.\n"
        "metadata:\n"
        '  version: "0.1.0"\n'
        "  status: experimental\n"
        "---\n# Alpha\n",
        encoding="utf-8",
    )
    (skill / "tests" / "one.yaml").write_text("id: one\n", encoding="utf-8")
    (skill / "references" / "one.md").write_text("# One\n", encoding="utf-8")
    (skill / "examples" / "one.md").write_text("# One\n", encoding="utf-8")
    (root / "skills" / "catalogue.yaml").write_text(
        "library:\n  name: Test\n  version: '0.1.0'\n  license: Apache-2.0\n"
        "domains:\n  - name: One\n    skills:\n      - alpha-skill\n",
        encoding="utf-8",
    )
    (root / "CHANGELOG.md").write_text("## [0.2.0]\n", encoding="utf-8")
    summary = {
        "schema_version": 1,
        "as_of": "2026-12-17",
        "release": {
            "repository": "v0.2.0",
            "skill_version": "0.1.0",
            "skill_status": "experimental",
        },
        "counts": {
            "skills": 1,
            "domains": 1,
            "fixtures": 1,
            "references": 1,
            "examples": 1,
        },
        "evidence": {
            area: {"status": sorted(EVIDENCE_STATUSES)[0], "detail": "recorded"}
            for area in (
                "package_conformance",
                "repository_checks",
                "content_quality",
                "discovery_routing",
                "task_effectiveness",
                "safety_security",
                "runtime_compatibility",
            )
        },
    }
    docs = root / "docs"
    docs.mkdir()
    (docs / "validation-summary.yaml").write_text(
        yaml.safe_dump(summary, sort_keys=False), encoding="utf-8"
    )
    return docs / "validation-summary.yaml"


def test_real_repository_summary_is_clean():
    assert validate_summary() == []


def test_missing_summary_is_reported(tmp_path):
    problems = validate_summary(tmp_path)
    assert any("is missing" in problem for problem in problems)


def test_minimal_summary_passes(tmp_path):
    _write_minimal_summary_repo(tmp_path)
    assert validate_summary(tmp_path) == []


def test_count_mismatch_is_reported(tmp_path):
    summary_path = _write_minimal_summary_repo(tmp_path)
    data = yaml.safe_load(summary_path.read_text(encoding="utf-8"))
    data["counts"]["fixtures"] = 99
    summary_path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
    problems = validate_summary(tmp_path)
    assert any("counts.fixtures is 99, repository has 1" in problem for problem in problems)


def test_invalid_evidence_status_is_reported(tmp_path):
    summary_path = _write_minimal_summary_repo(tmp_path)
    data = yaml.safe_load(summary_path.read_text(encoding="utf-8"))
    data["evidence"]["discovery_routing"]["status"] = "proven"
    summary_path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
    problems = validate_summary(tmp_path)
    assert any("discovery_routing.status" in problem for problem in problems)


def test_skill_version_mismatch_and_missing_release_heading(tmp_path):
    summary_path = _write_minimal_summary_repo(tmp_path)
    data = yaml.safe_load(summary_path.read_text(encoding="utf-8"))
    data["release"]["skill_version"] = "9.9.9"
    data["release"]["repository"] = "v9.9.9"
    summary_path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
    problems = validate_summary(tmp_path)
    assert any("does not match release.skill_version" in problem for problem in problems)
    assert any("no ## [9.9.9] entry" in problem for problem in problems)
