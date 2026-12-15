"""Tests for tools/check_links.py."""

from __future__ import annotations

from pathlib import Path

from tools.check_links import check_links

ROOT = Path(__file__).resolve().parent.parent


def test_valid_links(tmp_path):
    (tmp_path / "docs").mkdir()
    (tmp_path / "docs" / "guide.md").write_text("# Guide\n", encoding="utf-8")
    (tmp_path / "README.md").write_text(
        "# Readme\n\n[Guide](docs/guide.md)\n[Guide anchor](docs/guide.md#section)\n"
        "[External](https://example.com)\n[Mail](mailto:test@example.com)\n[Top](#readme)\n",
        encoding="utf-8",
    )
    assert check_links(tmp_path) == []


def test_broken_link(tmp_path):
    (tmp_path / "README.md").write_text("[Missing](nope.md)\n", encoding="utf-8")
    problems = check_links(tmp_path)
    assert len(problems) == 1
    assert "broken relative link" in problems[0]
    assert "nope.md" in problems[0]


def test_code_blocks_and_inline_code_are_ignored(tmp_path):
    (tmp_path / "README.md").write_text(
        "```markdown\n[Missing](nope.md)\n```\n\nUse `[Missing](nope.md)` in docs.\n",
        encoding="utf-8",
    )
    assert check_links(tmp_path) == []


def test_link_leaves_repository(tmp_path):
    repo = tmp_path / "repo"
    repo.mkdir()
    (tmp_path / "outside.md").write_text("# Outside\n", encoding="utf-8")
    (repo / "README.md").write_text("[Outside](../outside.md)\n", encoding="utf-8")
    problems = check_links(repo)
    assert any("leaves the repository" in problem for problem in problems)


def test_anchor_only_and_absolute_links_are_skipped(tmp_path):
    (tmp_path / "README.md").write_text(
        "[Local](#section)\n[Root](/docs/guide.md)\n", encoding="utf-8"
    )
    assert check_links(tmp_path) == []


def test_real_repository_has_no_broken_links():
    assert check_links(ROOT) == []
