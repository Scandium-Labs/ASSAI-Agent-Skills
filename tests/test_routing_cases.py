"""Tests for the public cross-skill routing case suite."""

from __future__ import annotations

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
CASES_PATH = ROOT / "evals" / "routing" / "cases.yaml"


def _skill_names() -> set[str]:
    return {
        path.name
        for path in (ROOT / "skills").iterdir()
        if path.is_dir() and not path.name.startswith(".")
    }


def _cases() -> dict:
    return yaml.safe_load(CASES_PATH.read_text(encoding="utf-8"))


def test_routing_suite_metadata_and_kinds():
    data = _cases()
    assert data["schema_version"] == 1
    assert data["suite"] == "assai-routing-v1"
    assert data["status"] == "exploratory-self-reviewed"
    assert data["k_values"] == [1, 3]
    assert set(data["scoring_rules"]) == {
        "canonical",
        "negative",
        "near-miss",
        "ambiguous",
        "multi-skill",
    }
    kinds = [case["kind"] for case in data["cases"]]
    assert kinds.count("canonical") == 28
    assert kinds.count("negative") >= 3
    assert kinds.count("near-miss") >= 5
    assert kinds.count("ambiguous") >= 2
    assert kinds.count("multi-skill") >= 2


def test_routing_cases_cover_every_skill_once_as_canonical():
    data = _cases()
    canonical = [
        skill
        for case in data["cases"]
        if case["kind"] == "canonical"
        for skill in case["expected_skills"]
    ]
    assert sorted(canonical) == sorted(_skill_names())


def test_routing_case_fields_are_consistent():
    data = _cases()
    skills = _skill_names()
    ids: set[str] = set()
    prompts: set[str] = set()
    for case in data["cases"]:
        case_id = case["id"]
        assert case_id not in ids, f"duplicate routing case id: {case_id}"
        ids.add(case_id)
        prompt = case["prompt"].strip()
        assert prompt, f"{case_id}: prompt is empty"
        assert prompt not in prompts, f"{case_id}: duplicate prompt"
        prompts.add(prompt)
        expected = case["expected_skills"]
        must_not = case["must_not_activate"]
        assert isinstance(expected, list)
        assert isinstance(must_not, list)
        assert not (set(expected) & set(must_not)), f"{case_id}: expected overlaps must_not"
        for skill in expected + must_not:
            assert skill in skills, f"{case_id}: unknown skill {skill}"
        kind = case["kind"]
        if kind in {"negative", "ambiguous"}:
            assert expected == []
        elif kind == "near-miss":
            assert len(expected) == 1
            assert len(must_not) >= 1
        elif kind == "multi-skill":
            assert len(expected) >= 2
        assert case["scoring"] == data["scoring_rules"][kind]
