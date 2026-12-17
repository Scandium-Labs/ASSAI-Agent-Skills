"""Tests for tools/new_skill.py."""

from __future__ import annotations

from datetime import date

import pytest
import yaml

from tools.new_skill import create_skill
from tools.sync_shared import load_manifest, sync_repository
from tools.validate_skills import validate_skill

TODAY = date(2026, 12, 15)


def test_create_skill_passes_validation_and_sync(repo):
    skill_dir = create_skill(repo, "new-pillar-skill", "alignment", today=TODAY)
    assert skill_dir == repo / "skills" / "new-pillar-skill"
    assert [issue for issue in validate_skill(skill_dir, today=TODAY)] == []
    problems, _ = sync_repository(repo, check=True)
    assert problems == []


def test_create_skill_contents(repo):
    skill_dir = create_skill(repo, "new-pillar-skill", "safety", today=TODAY)
    manifest = load_manifest(repo)
    assert "new-pillar-skill" in manifest["skills"]
    assert "evaluation-plan.md" in manifest["skills"]["new-pillar-skill"]
    skill_md = (skill_dir / "SKILL.md").read_text(encoding="utf-8")
    assert "name: new-pillar-skill" in skill_md
    assert "Use when" in skill_md
    assert "## Purpose" in skill_md
    assert "## Limitations" in skill_md
    fixtures = list((skill_dir / "tests").glob("*.yaml"))
    assert len(fixtures) == 18
    parsed = [yaml.safe_load(p.read_text(encoding="utf-8")) for p in fixtures]
    categories = [data["category"] for data in parsed]
    assert categories.count("activation") == 3
    assert categories.count("safety-boundary") == 2
    assert categories.count("ambiguous") == 1
    assert categories.count("multi-skill") == 1
    assert categories.count("quiet") == 1
    assert all("expected_skill" in data for data in parsed)
    assert all(data.get("family") for data in parsed)
    assert all(data.get("source") == "synthetic" for data in parsed)
    assert all(data.get("version") == 1 for data in parsed)
    reference = (skill_dir / "references" / "scope-and-sources.md").read_text(encoding="utf-8")
    for key in ("Source", "Publisher", "Version or date", "Last reviewed", "Status", "Superseded by"):
        assert f"**{key}:**" in reference


def test_create_second_skill_keeps_existing(repo):
    first = create_skill(repo, "first-skill", "security", today=TODAY)
    second = create_skill(repo, "second-skill", "interpretability", today=TODAY)
    assert first.is_dir() and second.is_dir()
    manifest = load_manifest(repo)
    assert set(manifest["skills"]) == {"existing-skill", "first-skill", "second-skill"}
    problems, _ = sync_repository(repo, check=True)
    assert problems == []


@pytest.mark.parametrize("bad_name", ["Bad_Name", "double--hyphen", "-leading", "trailing-", "a" * 65])
def test_rejects_bad_name(repo, bad_name):
    with pytest.raises(ValueError, match="name must use lowercase"):
        create_skill(repo, bad_name, "security")


def test_rejects_bad_pillar_and_status(repo):
    with pytest.raises(ValueError, match="pillar must be one of"):
        create_skill(repo, "good-name", "unknown")
    with pytest.raises(ValueError, match="status must be one of"):
        create_skill(repo, "good-name", "security", status="ready")


def test_rejects_description_without_use_when(repo):
    with pytest.raises(ValueError, match="Use when"):
        create_skill(repo, "good-name", "security", description="This skill does security things.")


def test_accepts_custom_description(repo):
    skill_dir = create_skill(
        repo,
        "good-name",
        "security",
        description="Review a bounded security topic. Use when the user needs a quick review.",
        today=TODAY,
    )
    assert "Review a bounded security topic." in (skill_dir / "SKILL.md").read_text(encoding="utf-8")


def test_rejects_duplicate_skill(repo):
    create_skill(repo, "good-name", "security", today=TODAY)
    with pytest.raises(ValueError, match="already exists"):
        create_skill(repo, "good-name", "security", today=TODAY)


def test_missing_manifest_is_an_error(repo):
    (repo / "shared" / "sync-manifest.json").unlink()
    with pytest.raises(ValueError, match="missing manifest"):
        create_skill(repo, "good-name", "security", today=TODAY)


def test_generated_skill_has_incomplete_worked_example(repo):
    skill_dir = create_skill(repo, "example-check", "safety", today=TODAY)
    example = skill_dir / "examples" / "worked-example.md"
    assert example.is_file()
    text = example.read_text(encoding="utf-8")
    assert "TODO" in text
    assert "incomplete" in text.lower()
    for heading in ("## Strong Example", "## Weak Example", "## Edge Case", "## Claim Quality"):
        assert heading in text
    # The skeleton must not fabricate a result or a source.
    assert "Status:** draft" in text


def test_generated_skill_links_worked_example(repo):
    skill_dir = create_skill(repo, "example-link", "alignment", today=TODAY)
    skill_md = (skill_dir / "SKILL.md").read_text(encoding="utf-8")
    assert "examples/worked-example.md" in skill_md


def test_generated_skill_has_preview_gate_sections(repo):
    skill_dir = create_skill(repo, "gate-check", "security", today=TODAY)
    skill_md = (skill_dir / "SKILL.md").read_text(encoding="utf-8")
    assert "## Methodology" in skill_md
    assert "## Failure Handling" in skill_md


def test_preview_requires_methodology_and_failure_sections(repo):
    """A skill cannot claim preview while the gated sections are absent."""
    skill_dir = create_skill(repo, "preview-gate", "safety", today=TODAY)
    skill_md_path = skill_dir / "SKILL.md"
    text = skill_md_path.read_text(encoding="utf-8")
    text = text.replace("status: experimental", "status: preview")
    # Strip the two gated sections entirely.
    for heading in ("## Methodology", "## Failure Handling"):
        start = text.index(heading)
        end = text.index("\n## ", start + 1)
        text = text[:start] + text[end + 1 :]
    skill_md_path.write_text(text, encoding="utf-8")
    messages = [issue.message for issue in validate_skill(skill_dir, today=TODAY)]
    assert any("requires section '## Methodology'" in m for m in messages)
    assert any("requires section '## Failure Handling'" in m for m in messages)


def test_experimental_does_not_require_preview_sections(repo):
    """The gate must not retroactively fail the four experimental skills."""
    skill_dir = create_skill(repo, "experimental-ok", "interpretability", today=TODAY)
    skill_md_path = skill_dir / "SKILL.md"
    text = skill_md_path.read_text(encoding="utf-8")
    for heading in ("## Methodology", "## Failure Handling"):
        start = text.index(heading)
        end = text.index("\n## ", start + 1)
        text = text[:start] + text[end + 1 :]
    skill_md_path.write_text(text, encoding="utf-8")
    issues = validate_skill(skill_dir, today=TODAY)
    assert [i for i in issues if i.level == "error"] == []


def test_preview_status_is_accepted(repo):
    skill_dir = create_skill(repo, "preview-ok", "alignment", status="experimental", today=TODAY)
    skill_md_path = skill_dir / "SKILL.md"
    text = skill_md_path.read_text(encoding="utf-8").replace(
        "status: experimental", "status: preview"
    )
    skill_md_path.write_text(text, encoding="utf-8")
    issues = validate_skill(skill_dir, today=TODAY)
    assert [i for i in issues if i.level == "error"] == []
