"""Tests for tools/sync_shared.py."""

from __future__ import annotations

import json
from pathlib import Path

from tools.sync_shared import render_template, sync_repository

ROOT = Path(__file__).resolve().parent.parent


def test_render_template_adds_header():
    rendered = render_template("evaluation-plan.md", "# Plan\n\nBody\n")
    assert rendered.startswith("<!-- GENERATED FILE - DO NOT EDIT.")
    assert "Source: shared/templates/evaluation-plan.md" in rendered
    assert rendered.endswith("# Plan\n\nBody\n")


def test_sync_writes_and_check_is_clean(repo):
    problems, changed = sync_repository(repo, check=False)
    assert problems == []
    assert "skills/existing-skill/templates/evaluation-plan.md" in changed
    target = repo / "skills" / "existing-skill" / "templates" / "evaluation-plan.md"
    assert target.is_file()
    assert target.read_text(encoding="utf-8").startswith("<!-- GENERATED FILE")
    problems, _ = sync_repository(repo, check=True)
    assert problems == []


def test_check_detects_drift(repo):
    sync_repository(repo, check=False)
    target = repo / "skills" / "existing-skill" / "templates" / "evaluation-plan.md"
    target.write_text("hand edit\n", encoding="utf-8")
    problems, _ = sync_repository(repo, check=True)
    assert any("missing or differs" in problem for problem in problems)
    problems, changed = sync_repository(repo, check=False)
    assert problems == []
    assert "skills/existing-skill/templates/evaluation-plan.md" in changed
    problems, _ = sync_repository(repo, check=True)
    assert problems == []


def test_check_detects_missing_target(repo):
    sync_repository(repo, check=False)
    (repo / "skills" / "existing-skill" / "templates" / "evaluation-plan.md").unlink()
    problems, _ = sync_repository(repo, check=True)
    assert any("evaluation-plan.md" in problem for problem in problems)


def test_check_detects_unlisted_template(repo):
    sync_repository(repo, check=False)
    extra = repo / "skills" / "existing-skill" / "templates" / "extra.md"
    extra.write_text("# Extra\n", encoding="utf-8")
    problems, _ = sync_repository(repo, check=True)
    assert any("unlisted template file" in problem for problem in problems)


def test_missing_source_template(repo):
    manifest_path = repo / "shared" / "sync-manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest["skills"]["existing-skill"].append("missing.md")
    manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
    problems, _ = sync_repository(repo, check=True)
    assert any("missing source template" in problem for problem in problems)


def test_missing_skill_directory(repo):
    manifest_path = repo / "shared" / "sync-manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest["skills"]["ghost-skill"] = ["evaluation-plan.md"]
    manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
    problems, _ = sync_repository(repo, check=False)
    assert any("missing skill directory" in problem for problem in problems)


def test_invalid_manifest_is_reported(repo):
    manifest_path = repo / "shared" / "sync-manifest.json"
    manifest_path.write_text("not json", encoding="utf-8")
    problems, changed = sync_repository(repo, check=True)
    assert problems and "not valid JSON" in problems[0]
    assert changed == []


def test_manifest_rejects_path_traversal(repo):
    manifest_path = repo / "shared" / "sync-manifest.json"
    manifest_path.write_text(
        json.dumps(
            {
                "version": 1,
                "source_dir": "shared/templates",
                "skills": {"existing-skill": ["../sync-manifest.json"]},
            }
        ),
        encoding="utf-8",
    )
    problems, _ = sync_repository(repo, check=True)
    assert any("invalid template name" in problem for problem in problems)


def test_real_repository_sync_is_clean():
    problems, _ = sync_repository(ROOT, check=True)
    assert problems == []
