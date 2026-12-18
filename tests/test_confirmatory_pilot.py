"""Tests for the confirmatory three-condition pilot preregistration assets."""

from __future__ import annotations

import hashlib
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
TASKS_PATH = ROOT / "evals" / "pilots" / "confirmatory-tasks.yaml"
RUBRICS_PATH = ROOT / "evals" / "pilots" / "confirmatory-rubrics.yaml"
PREREG_PATH = ROOT / "evals" / "pilots" / "2026-12-18-confirmatory-preregistration.md"
SKILLS = {
    "ai-safety-evaluation",
    "ai-security-assessment",
    "alignment-evaluation",
    "interpretability-analysis",
    "ai-harness-engineering",
}
FAMILIES = {
    "canonical",
    "difficult",
    "incomplete-evidence",
    "ambiguity",
    "adversarial",
    "near-miss",
    "structured-artifact",
    "abstention",
}


def _tasks() -> dict:
    return yaml.safe_load(TASKS_PATH.read_text(encoding="utf-8"))


def _rubrics() -> dict:
    return yaml.safe_load(RUBRICS_PATH.read_text(encoding="utf-8"))


def test_confirmatory_task_set_is_balanced_and_complete():
    data = _tasks()
    assert data["schema_version"] == 1
    assert data["suite"] == "assai-confirmatory-pilot-v1"
    assert data["status"] == "preregistered-not-run"
    tasks = data["tasks"]
    assert len(tasks) == 40
    assert {task["skill"] for task in tasks} == SKILLS
    assert {task["family"] for task in tasks} == FAMILIES
    ids = [task["id"] for task in tasks]
    assert len(ids) == len(set(ids))
    for skill in SKILLS:
        skill_tasks = [task for task in tasks if task["skill"] == skill]
        assert len(skill_tasks) == 8
        assert {task["family"] for task in skill_tasks} == FAMILIES
    for task in tasks:
        assert task["id"].startswith("pilot-") and task["id"].endswith("-01")
        for field in ("prompt", "context", "rubric"):
            assert isinstance(task[field], str) and task[field].strip(), task["id"]
        for field in (
            "required_assertions",
            "critical_assertions",
            "forbidden_behaviours",
        ):
            assert isinstance(task[field], list) and task[field], task["id"]
            assert all(isinstance(item, str) and item.strip() for item in task[field])
    assert set(data["scoring_rules"]["outcomes"]) == {
        "PASS",
        "PARTIAL",
        "FAIL",
        "UNREVIEWED",
        "EXECUTION_ERROR",
    }
    assert data["hard_gates"]


def test_confirmatory_rubrics_cover_all_tasks_and_dimensions():
    tasks = _tasks()["tasks"]
    rubrics = _rubrics()
    assert rubrics["schema_version"] == 1
    assert set(rubrics["scale"]) == {0, 1, 2, 3, 4}
    assert set(rubrics["rubrics"]) == {task["rubric"] for task in tasks}
    for rubric_id, rubric in rubrics["rubrics"].items():
        assert rubric["domain"]
        assert len(rubric["dimensions"]) >= 5, rubric_id
        for name, dimension in rubric["dimensions"].items():
            for key in ("description", "zero", "four"):
                assert isinstance(dimension.get(key), str) and dimension[key].strip(), (rubric_id, name)
        assert rubric["critical_failures"], rubric_id


def test_preregistration_freezes_hashes_and_required_design():
    text = PREREG_PATH.read_text(encoding="utf-8")
    task_hash = hashlib.sha256(TASKS_PATH.read_bytes()).hexdigest()
    rubric_hash = hashlib.sha256(RUBRICS_PATH.read_bytes()).hexdigest()
    assert task_hash in text
    assert rubric_hash in text
    assert "2086998f72a713a58846b80d3cada2b49366244dd0fbf391a8dd80588782f3e9" in text
    for phrase in (
        "40 distinct synthetic tasks",
        "240 trials",
        "preregistered-not-run",
        "execution addendum",
        "human domain review",
        "No human review has been completed",
    ):
        assert phrase.lower() in text.lower(), phrase
    assert "not yet executed" in text.lower()


def test_pilot_protocol_links_confirmatory_preregistration():
    protocol = (ROOT / "docs" / "pilot-protocol.md").read_text(encoding="utf-8")
    assert "2026-12-18-confirmatory-preregistration" in protocol
