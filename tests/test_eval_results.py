"""Tests for published evaluation result bundles."""

from __future__ import annotations

import json
from pathlib import Path

import yaml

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
