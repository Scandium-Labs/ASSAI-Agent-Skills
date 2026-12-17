"""Tests for evals protocol metadata, status consistency, and manifest template."""

from __future__ import annotations

from pathlib import Path

import yaml

from tools import assai_common as common

ROOT = Path(__file__).resolve().parent.parent
PROTOCOL_PATH = ROOT / "evals" / "protocol.yaml"
SUMMARY_PATH = ROOT / "docs" / "validation-summary.yaml"
RESULTS = ROOT / "evals" / "results"
REVIEW_STATES = {"UNREVIEWED", "SELF_REVIEWED", "INDEPENDENTLY_REVIEWED"}


def _protocol() -> dict:
    return yaml.safe_load(PROTOCOL_PATH.read_text(encoding="utf-8"))


def _summary() -> dict:
    return yaml.safe_load(SUMMARY_PATH.read_text(encoding="utf-8"))


def _has_path(data: dict, dotted: str) -> bool:
    current = data
    for part in dotted.split("."):
        if not isinstance(current, dict) or part not in current:
            return False
        current = current[part]
    return True


def test_protocol_declares_three_conditions_and_boundary():
    protocol = _protocol()
    assert protocol["protocol_version"] == 1
    assert protocol["status"] == "active"
    condition_ids = [item["id"] for item in protocol["conditions"]]
    assert condition_ids == ["baseline", "generic", "assai"]
    assert "product_boundary" in protocol
    assert set(protocol["graders"]) == {"deterministic", "human", "model_based"}
    assert protocol["results_published"] is True


def test_manifest_template_has_every_required_protocol_field():
    protocol = _protocol()
    manifest = yaml.safe_load(
        (ROOT / "evals" / "manifest.template.yaml").read_text(encoding="utf-8")
    )
    missing = [field for field in protocol["required_manifest_fields"] if not _has_path(manifest, field)]
    assert missing == []
    assert manifest["protocol_version"] == 1


def test_protocol_status_vocabulary_and_suite_statuses():
    protocol = _protocol()
    vocabulary = protocol["result_status_vocabulary"]
    assert vocabulary == [
        "definitions-only",
        "exploratory-self-reviewed",
        "human-reviewed",
        "independently-reviewed",
    ]
    for suite_key, result_prefix in (
        ("routing", "routing"),
        ("safety_regression", "safety-regression"),
    ):
        suite = protocol[suite_key]
        assert suite["status"] in vocabulary
        result_dirs = sorted(
            path for path in RESULTS.iterdir() if path.is_dir() and result_prefix in path.name
        )
        if result_dirs:
            assert suite["status"] != "definitions-only", (
                f"protocol {suite_key} says definitions-only while {result_dirs[0].name} is published"
            )
            assert (ROOT / suite["results"]).is_dir()
    assert protocol["routing"]["status"] == "exploratory-self-reviewed"
    assert protocol["safety_regression"]["status"] == "exploratory-self-reviewed"


def test_fixture_required_metadata_matches_validator():
    protocol = _protocol()
    required = protocol["fixtures"]["required_metadata"]
    optional = protocol["fixtures"]["optional_metadata"]
    assert required == ["family", "source", "version"]
    assert optional == ["severity", "source_notes", "license", "abstain_when"]
    assert set(required).isdisjoint(optional)
    assert set(required) <= set(common.REQUIRED_FIXTURE_FIELDS)
    assert not (set(optional) & set(common.REQUIRED_FIXTURE_FIELDS))


def test_published_result_paths_and_review_states_are_consistent():
    protocol = _protocol()
    listed = protocol["published_results"]
    assert listed
    for entry in listed:
        path = ROOT / entry["path"]
        assert path.is_dir(), f"missing published result path: {entry['path']}"
        manifest = yaml.safe_load((path / "manifest.yaml").read_text(encoding="utf-8"))
        summary = yaml.safe_load((path / "summary.json").read_text(encoding="utf-8"))
        assert entry["review_state"] in REVIEW_STATES
        assert manifest["review_state"] == entry["review_state"]
        assert summary["review_state"] == entry["review_state"]
        if summary.get("human_reviewed") is False:
            assert manifest["review_state"] != "INDEPENDENTLY_REVIEWED"
        report = (path / "report.md").read_text(encoding="utf-8")
        assert manifest["review_state"] in report


def test_suite_docs_match_summary_status():
    summary = _summary()["evidence"]
    routing_readme = (ROOT / "evals" / "routing" / "README.md").read_text(encoding="utf-8")
    safety_readme = (ROOT / "evals" / "safety-regression" / "README.md").read_text(encoding="utf-8")
    quality_doc = (ROOT / "docs" / "quality-and-validation.md").read_text(encoding="utf-8")

    if summary["discovery_routing"]["status"] != "not-yet-evaluated":
        assert "No runtime has been run" not in routing_readme
        assert "24" in routing_readme
        assert "self_reviewed" in routing_readme.lower()
        assert "timed out" in routing_readme.lower()
        assert "no runtime result is published" not in quality_doc.lower()
    if summary["safety_security"]["status"] != "not-yet-evaluated":
        assert "Definitions only." not in safety_readme
        assert "10/10" in safety_readme
        assert "4/10" in safety_readme
        assert "canary" in safety_readme.lower()
        assert "no human" in safety_readme.lower()
        assert "definitions-only as of 2026-12-17" not in quality_doc.lower()


def test_pilot_protocol_distinguishes_stage0_from_confirmatory():
    pilot = (ROOT / "docs" / "pilot-protocol.md").read_text(encoding="utf-8")
    assert "No pilot has been run" not in pilot
    assert "Stage 0" in pilot
    assert "confirmatory" in pilot.lower()
    assert "2026-12-17-feasibility-subset-self-review" in pilot
    assert "2026-12-17-feasibility-plan-agent-addendum" in pilot
    assert "not been run" in pilot.lower()
    assert (ROOT / "evals" / "results" / "2026-12-17-feasibility-subset-self-review").is_dir()
