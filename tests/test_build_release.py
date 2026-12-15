"""Tests for tools/build_release.py."""

from __future__ import annotations

import shutil
import tarfile
import zipfile
from datetime import date

import pytest

from tools.build_release import build_release
from tools.new_skill import create_skill

TODAY = date(2026, 12, 15)


def _remove_placeholder(repo):
    shutil.rmtree(repo / "skills" / "existing-skill")


def test_experimental_skill_blocks_release(repo):
    create_skill(repo, "sample-skill", "security", today=TODAY)
    _remove_placeholder(repo)
    with pytest.raises(ValueError, match="experimental"):
        build_release(repo, version="0.1.0", output_dir=repo / "dist")


def test_build_release_allow_experimental(repo):
    (repo / "LICENSE").write_text("Test licence text\n", encoding="utf-8")
    (repo / "README.md").write_text("# Test\n", encoding="utf-8")
    create_skill(repo, "sample-skill", "security", today=TODAY)
    _remove_placeholder(repo)
    out = repo / "dist"
    artefacts = build_release(repo, version="0.1.0", output_dir=out, allow_experimental=True)
    names = {path.name for path in artefacts}
    assert names == {"sample-skill-0.1.0.zip", "scandium-assai-agent-skills-0.1.0.tar.gz"}
    with zipfile.ZipFile(out / "sample-skill-0.1.0.zip") as zf:
        entries = set(zf.namelist())
        assert "sample-skill/SKILL.md" in entries
        assert "sample-skill/LICENSE" in entries
        assert "sample-skill/references/scope-and-sources.md" in entries
        assert "sample-skill/templates/evaluation-plan.md" in entries
        assert not any("__pycache__" in entry for entry in entries)
    with tarfile.open(out / "scandium-assai-agent-skills-0.1.0.tar.gz") as tf:
        tar_entries = set(tf.getnames())
        assert "scandium-assai-agent-skills-0.1.0/README.md" in tar_entries
        assert "scandium-assai-agent-skills-0.1.0/skills/sample-skill/SKILL.md" in tar_entries


def test_non_experimental_status_can_build_without_flag(repo):
    (repo / "LICENSE").write_text("Test licence text\n", encoding="utf-8")
    skill_dir = create_skill(repo, "sample-skill", "security", today=TODAY)
    _remove_placeholder(repo)
    skill_md = skill_dir / "SKILL.md"
    skill_md.write_text(
        skill_md.read_text(encoding="utf-8").replace("status: experimental", "status: beta"),
        encoding="utf-8",
    )
    artefacts = build_release(repo, version="1.2.3", output_dir=repo / "out")
    assert any(path.name == "sample-skill-0.1.0.zip" for path in artefacts)
    assert any(path.name == "scandium-assai-agent-skills-1.2.3.tar.gz" for path in artefacts)


def test_bad_version_rejected(repo):
    with pytest.raises(ValueError, match="semver"):
        build_release(repo, version="latest", allow_experimental=True)


def test_missing_skills_rejected(tmp_path):
    with pytest.raises(ValueError, match="skills directory is missing"):
        build_release(tmp_path, version="0.1.0", allow_experimental=True)
