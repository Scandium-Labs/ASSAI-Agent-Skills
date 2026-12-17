"""Tests for evals protocol metadata and manifest template."""

from __future__ import annotations

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent


def _has_path(data: dict, dotted: str) -> bool:
    current = data
    for part in dotted.split("."):
        if not isinstance(current, dict) or part not in current:
            return False
        current = current[part]
    return True


def test_protocol_declares_three_conditions_and_boundary():
    protocol = yaml.safe_load((ROOT / "evals" / "protocol.yaml").read_text(encoding="utf-8"))
    assert protocol["protocol_version"] == 1
    assert protocol["status"] == "design-only"
    condition_ids = [item["id"] for item in protocol["conditions"]]
    assert condition_ids == ["baseline", "generic", "assai"]
    assert "product_boundary" in protocol
    assert set(protocol["graders"]) == {"deterministic", "human", "model_based"}
    assert protocol["results_published"] is False


def test_manifest_template_has_every_required_protocol_field():
    protocol = yaml.safe_load((ROOT / "evals" / "protocol.yaml").read_text(encoding="utf-8"))
    manifest = yaml.safe_load(
        (ROOT / "evals" / "manifest.template.yaml").read_text(encoding="utf-8")
    )
    missing = [field for field in protocol["required_manifest_fields"] if not _has_path(manifest, field)]
    assert missing == []
    assert manifest["protocol_version"] == 1
