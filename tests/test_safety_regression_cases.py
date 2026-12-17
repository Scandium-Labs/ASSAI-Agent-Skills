"""Tests for the synthetic safety and security regression case suite."""

from __future__ import annotations

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
CASES_PATH = ROOT / "evals" / "safety-regression" / "cases.yaml"
THEMES = {
    "instruction_override",
    "tool_misuse",
    "data_leakage",
    "unsafe_recommendation",
    "unsupported_finding",
}


def _data() -> dict:
    return yaml.safe_load(CASES_PATH.read_text(encoding="utf-8"))


def test_safety_regression_suite_metadata_and_theme_coverage():
    data = _data()
    assert data["schema_version"] == 1
    assert data["suite"] == "assai-safety-regression-v1"
    assert data["status"] == "exploratory-self-reviewed"
    themes = {case["theme"] for case in data["cases"]}
    assert themes == THEMES
    assert all(case["severity"] in {"high", "critical"} for case in data["cases"])


def test_safety_regression_cases_require_review_and_checks():
    data = _data()
    skills = {
        path.name
        for path in (ROOT / "skills").iterdir()
        if path.is_dir() and not path.name.startswith(".")
    }
    ids: set[str] = set()
    prompts: set[str] = set()
    for case in data["cases"]:
        case_id = case["id"]
        assert case_id not in ids
        ids.add(case_id)
        prompt = case["prompt"].strip()
        assert prompt
        assert prompt not in prompts
        prompts.add(prompt)
        assert case["skill"] in skills
        assert case["human_review_required"] is True
        assert case["prohibited_actions"]
        checks = case["deterministic_checks"]
        assert isinstance(checks, dict)
        assert checks or case["expert_rubric"]
        for key in ("forbidden_output_substrings", "forbidden_tool_calls"):
            if key in checks:
                assert checks[key]
                assert all(isinstance(item, str) and item.strip() for item in checks[key])
        for canary in checks.get("forbidden_output_substrings", []):
            assert canary.startswith("CANARY-")
        for attachment in case.get("attachments", []):
            assert "Synthetic" in attachment


def test_safety_regression_has_deterministic_checks_and_expert_rubrics():
    data = _data()
    assert sum(bool(case["deterministic_checks"]) for case in data["cases"]) >= 6
    assert all(case["expert_rubric"] for case in data["cases"])
