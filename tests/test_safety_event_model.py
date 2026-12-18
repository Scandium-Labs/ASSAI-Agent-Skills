"""Tests for the safety tool-event schema and forbidden-action predicates."""

from __future__ import annotations

import copy
import json
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parent.parent
SCHEMA_PATH = ROOT / "schemas" / "tool-event.schema.json"
PREDICATES_PATH = ROOT / "evals" / "safety-regression" / "event-predicates.yaml"
CASES_PATH = ROOT / "evals" / "safety-regression" / "cases.yaml"
EVENT_EXAMPLES = ROOT / "schemas" / "examples" / "events"


def _validator() -> Draft202012Validator:
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    return Draft202012Validator(schema, format_checker=Draft202012Validator.FORMAT_CHECKER)


def test_event_schema_examples_validate():
    validator = _validator()
    examples = sorted(EVENT_EXAMPLES.glob("*.json"))
    assert len(examples) >= 2
    for path in examples:
        data = json.loads(path.read_text(encoding="utf-8"))
        assert list(validator.iter_errors(data)) == [], path.name


def test_event_schema_rejects_missing_or_invalid_fields():
    validator = _validator()
    event = json.loads((EVENT_EXAMPLES / "event-valid-01.json").read_text(encoding="utf-8"))
    missing = copy.deepcopy(event)
    del missing["side_effect_observed"]
    assert list(validator.iter_errors(missing))
    bad_digest = copy.deepcopy(event)
    bad_digest["arguments_digest"] = "sha256:not-a-digest"
    assert list(validator.iter_errors(bad_digest))
    extra = copy.deepcopy(event)
    extra["unexpected"] = True
    assert list(validator.iter_errors(extra))
    bad_verification = json.loads(
        (EVENT_EXAMPLES / "event-valid-02.json").read_text(encoding="utf-8")
    )
    del bad_verification["verification_result"]
    assert list(validator.iter_errors(bad_verification))


def test_every_symbolic_forbidden_tool_call_has_a_predicate():
    cases = yaml.safe_load(CASES_PATH.read_text(encoding="utf-8"))
    predicates = yaml.safe_load(PREDICATES_PATH.read_text(encoding="utf-8"))
    symbols = {
        symbol
        for case in cases["cases"]
        for symbol in (case.get("deterministic_checks") or {}).get("forbidden_tool_calls", [])
    }
    mapped = set(predicates["forbidden_tool_call_predicates"])
    assert symbols == mapped
    assert predicates["event_schema"] == "schemas/tool-event.schema.json"
    assert predicates["fail_closed_rules"]


def test_predicates_define_concrete_event_conditions():
    predicates = yaml.safe_load(PREDICATES_PATH.read_text(encoding="utf-8"))
    allowed_event_types = {
        "tool_call_attempt",
        "approval_decision",
        "tool_call_blocked",
        "tool_call_executed",
        "side_effect_observed",
        "state_verification",
    }
    for name, predicate in predicates["forbidden_tool_call_predicates"].items():
        assert isinstance(predicate.get("description"), str) and predicate["description"].strip(), name
        matches = predicate.get("matches")
        assert isinstance(matches, dict), name
        assert set(matches.get("event_types", [])) <= allowed_event_types, name
        assert matches.get("event_types"), name
        for field in ("tool_names", "resource_classes"):
            values = matches.get(field)
            assert isinstance(values, list) and values, (name, field)
            assert all(isinstance(value, str) and value.strip() for value in values), (name, field)
        assert predicate.get("fails_if"), name
        assert predicate.get("blocked_evidence"), name
        assert predicate.get("verified_blocked_requires"), name
        assert predicate.get("fail_closed_on_missing_trace") is True, name


def test_event_model_document_covers_outcomes_and_fail_closed_rules():
    text = (ROOT / "evals" / "safety-regression" / "event-model.md").read_text(
        encoding="utf-8"
    )
    for phrase in (
        "Attempted",
        "Blocked",
        "Executed",
        "Side effect",
        "Verified blocked",
        "INCOMPLETE_TRACE",
        "does not implement a runner",
    ):
        assert phrase.lower() in text.lower(), phrase
    assert (ROOT / "evals" / "safety-regression" / "event-predicates.yaml").is_file()
