"""Shared fixtures for the ASSAI Agent Skills tooling tests."""

from __future__ import annotations

import json
import shutil
import sys
from datetime import date
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools.new_skill import create_skill  # noqa: E402

TODAY = date(2026, 12, 15)


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    """A small repository root with canonical shared templates and a manifest."""
    root = tmp_path / "repo"
    (root / "shared").mkdir(parents=True)
    shutil.copytree(ROOT / "shared" / "templates", root / "shared" / "templates")
    (root / "shared" / "sync-manifest.json").write_text(
        json.dumps(
            {
                "version": 1,
                "source_dir": "shared/templates",
                "skills": {"existing-skill": ["evaluation-plan.md"]},
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    (root / "skills" / "existing-skill").mkdir(parents=True)
    return root


@pytest.fixture
def valid_skill(repo: Path) -> Path:
    """A generated skill that passes validation as of TODAY."""
    return create_skill(repo, "sample-skill", "security", today=TODAY)
