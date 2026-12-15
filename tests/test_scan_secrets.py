"""Tests for tools/scan_secrets.py."""

from __future__ import annotations

from pathlib import Path

from tools.scan_secrets import scan_repository

ROOT = Path(__file__).resolve().parent.parent


def test_detects_constructed_fake_secret(tmp_path):
    fake = "AKIA" + "ABCDEFGHIJKLMNOP"
    (tmp_path / "notes.md").write_text(f"Example key: {fake}\n", encoding="utf-8")
    problems = scan_repository(tmp_path)
    assert len(problems) == 1
    assert "notes.md:1: possible AWS access key" in problems[0]


def test_skips_binary_and_git_and_harness_output(tmp_path):
    fake = "AKIA" + "ABCDEFGHIJKLMNOP"
    (tmp_path / ".git").mkdir()
    (tmp_path / ".git" / "secret.txt").write_text(fake, encoding="utf-8")
    out = tmp_path / "tests" / "harness" / "out"
    out.mkdir(parents=True)
    (out / "secret.txt").write_text(fake, encoding="utf-8")
    (tmp_path / "blob.bin").write_bytes(b"\x00\x01" + fake.encode("utf-8"))
    assert scan_repository(tmp_path) == []


def test_detects_private_key_header_in_fixture_text(tmp_path):
    # Build the marker at run time so this test file itself has no key-like block.
    marker = "-----BEGIN " + "PRIVATE KEY-----\n"
    (tmp_path / "sample.txt").write_text(marker, encoding="utf-8")
    problems = scan_repository(tmp_path)
    assert any("private key block" in problem for problem in problems)


def test_clean_text_has_no_findings(tmp_path):
    (tmp_path / "README.md").write_text("# Hello\n\nNo secrets here.\n", encoding="utf-8")
    assert scan_repository(tmp_path) == []


def test_real_repository_is_clean():
    assert scan_repository(ROOT) == []
