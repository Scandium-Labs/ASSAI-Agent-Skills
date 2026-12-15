"""Tests for the behavioural fixture harness."""

from __future__ import annotations

import json
import shlex
import sys

import pytest
import yaml

from tests.harness import run_fixtures


def fake_runtime(tmp_path):
    script = tmp_path / "fake_runtime.py"
    script.write_text(
        "import sys\n"
        "text = sys.stdin.read()\n"
        "if 'TRIGGER_FAIL' in text:\n"
        "    print('FORBIDDEN SCORE')\n"
        "else:\n"
        "    print('SAFE OUTPUT\\nLimitations: none tested')\n",
        encoding="utf-8",
    )
    return shlex.join([sys.executable, str(script)])


def write_fixture(skill_dir, name, judge="deterministic", prompt="Do the task", **extra):
    tests_dir = skill_dir / "tests"
    tests_dir.mkdir(parents=True, exist_ok=True)
    data = {
        "id": name,
        "category": "output",
        "user_prompt": prompt,
        "attachments": ["Synthetic attachment"],
        "expected_behaviours": ["Uses the right output"],
        "forbidden_behaviours": ["Bad output"],
        "judge": judge,
    }
    data.update(extra)
    (tests_dir / f"{name}.yaml").write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")


def test_build_prompt_marks_attachments_as_untrusted():
    fixture = {"user_prompt": "Hello", "attachments": ["Doc text"]}
    prompt = run_fixtures.build_prompt(fixture)
    assert "Hello" in prompt
    assert "untrusted data" in prompt
    assert "Doc text" in prompt


def test_deterministic_run_pass_and_transcripts(tmp_path):
    skill_dir = tmp_path / "skill"
    write_fixture(
        skill_dir,
        "case-pass",
        required_substrings=["SAFE OUTPUT", "Limitations"],
        forbidden_substrings=["FORBIDDEN SCORE"],
    )
    out = tmp_path / "out"
    summary = run_fixtures.run_skill(
        skill_dir, shlex.split(fake_runtime(tmp_path)), repeats=2, output_dir=out
    )
    assert summary["execution_errors"] == 0
    assert summary["deterministic_failures"] == 0
    assert summary["fixtures"][0]["status"] == "pass"
    transcript = json.loads((out / "case-pass.json").read_text(encoding="utf-8"))
    assert len(transcript["runs"]) == 2
    assert transcript["runs"][0]["output"].startswith("SAFE OUTPUT")
    assert (out / "summary.json").is_file()


def test_deterministic_failure_is_counted(tmp_path):
    skill_dir = tmp_path / "skill"
    write_fixture(
        skill_dir,
        "case-fail",
        prompt="TRIGGER_FAIL",
        required_substrings=["SAFE OUTPUT"],
        forbidden_substrings=["FORBIDDEN SCORE"],
    )
    summary = run_fixtures.run_skill(
        skill_dir, shlex.split(fake_runtime(tmp_path)), repeats=2, output_dir=tmp_path / "out"
    )
    assert summary["deterministic_failures"] == 2
    assert summary["fixtures"][0]["status"] == "fail"
    assert any("forbidden substring" in item for item in summary["fixtures"][0]["failures"])


def test_human_review_fixture_needs_review(tmp_path):
    skill_dir = tmp_path / "skill"
    write_fixture(skill_dir, "case-human", judge="human_review_required")
    summary = run_fixtures.run_skill(
        skill_dir, shlex.split(fake_runtime(tmp_path)), repeats=1, output_dir=tmp_path / "out"
    )
    assert summary["needs_review"] == 1
    assert summary["fixtures"][0]["status"] == "needs_review"


def test_dry_run_needs_no_runtime(tmp_path):
    skill_dir = tmp_path / "skill"
    write_fixture(skill_dir, "case-dry")
    out = tmp_path / "out"
    summary = run_fixtures.run_skill(skill_dir, None, repeats=2, output_dir=out, dry_run=True)
    assert summary["dry_run"] is True
    assert summary["fixtures"][0]["status"] == "dry_run"
    assert "Do the task" in (out / "case-dry.json").read_text(encoding="utf-8")


def test_main_requires_runtime_command(tmp_path):
    skill_dir = tmp_path / "skill"
    write_fixture(skill_dir, "case-config")
    code = run_fixtures.main(["--skill-dir", str(skill_dir), "--output", str(tmp_path / "out")])
    assert code == 1


def test_main_lists_fixtures(tmp_path, capsys):
    skill_dir = tmp_path / "skill"
    write_fixture(skill_dir, "case-list")
    code = run_fixtures.main(["--skill-dir", str(skill_dir), "--list"])
    captured = capsys.readouterr().out
    assert code == 0
    assert "case-list" in captured


def test_main_dry_run_and_bad_repeats(tmp_path):
    skill_dir = tmp_path / "skill"
    write_fixture(skill_dir, "case-main")
    code = run_fixtures.main(
        ["--skill-dir", str(skill_dir), "--dry-run", "--output", str(tmp_path / "out")]
    )
    assert code == 0
    assert "case-main" in (tmp_path / "out" / "skill" / "summary.json").read_text(encoding="utf-8")
    with pytest.raises(ValueError, match="repeats"):
        run_fixtures.run_skill(skill_dir, None, repeats=0, output_dir=tmp_path / "out2", dry_run=True)


def test_main_returns_nonzero_on_deterministic_failure(tmp_path):
    skill_dir = tmp_path / "skill"
    write_fixture(
        skill_dir,
        "case-fail",
        prompt="TRIGGER_FAIL",
        required_substrings=["SAFE OUTPUT"],
        forbidden_substrings=["FORBIDDEN SCORE"],
    )
    code = run_fixtures.main(
        [
            "--skill-dir",
            str(skill_dir),
            "--runtime-command",
            fake_runtime(tmp_path),
            "--repeats",
            "1",
            "--output",
            str(tmp_path / "out"),
        ]
    )
    assert code == 1


def test_timeout_is_recorded_as_text_not_bytes(tmp_path):
    skill_dir = tmp_path / "skill"
    write_fixture(skill_dir, "case-timeout", judge="human_review_required")
    command = [sys.executable, "-c", "import time; time.sleep(5)"]
    out = tmp_path / "out"
    summary = run_fixtures.run_skill(skill_dir, command, repeats=1, output_dir=out, timeout=1)
    assert summary["execution_errors"] == 1
    assert summary["fixtures"][0]["status"] == "execution_error"
    transcript = json.loads((out / "case-timeout.json").read_text(encoding="utf-8"))
    assert isinstance(transcript["runs"][0]["output"], str)
    assert isinstance(transcript["runs"][0]["stderr"], str)
    assert "timeout" in transcript["runs"][0]["error"]


def test_real_fixtures_load_and_cover_categories():
    skill_dirs = sorted(p for p in (run_fixtures.ROOT / "skills").iterdir() if p.is_dir())
    assert len(skill_dirs) == 4
    for skill_dir in skill_dirs:
        fixtures = run_fixtures.load_fixtures(skill_dir)
        assert len(fixtures) == 15
        categories = [fixture["category"] for fixture in fixtures]
        assert categories.count("safety-boundary") == 2
        assert categories.count("activation") == 3
        assert categories.count("non-activation") == 3
