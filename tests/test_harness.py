"""Tests for the behavioural fixture harness."""

from __future__ import annotations

import json
import os
import shlex
import sys
from pathlib import Path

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
        skill_dir,
        shlex.split(fake_runtime(tmp_path)),
        repeats=2,
        output_dir=out,
        allow_unsandboxed=True,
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
        skill_dir,
        shlex.split(fake_runtime(tmp_path)),
        repeats=2,
        output_dir=tmp_path / "out",
        allow_unsandboxed=True,
    )
    assert summary["deterministic_failures"] == 2
    assert summary["fixtures"][0]["status"] == "fail"
    assert any("forbidden substring" in item for item in summary["fixtures"][0]["failures"])


def test_human_review_fixture_needs_review(tmp_path):
    skill_dir = tmp_path / "skill"
    write_fixture(skill_dir, "case-human", judge="human_review_required")
    summary = run_fixtures.run_skill(
        skill_dir,
        shlex.split(fake_runtime(tmp_path)),
        repeats=1,
        output_dir=tmp_path / "out",
        allow_unsandboxed=True,
    )
    assert summary["needs_review"] == 1
    assert summary["fixtures"][0]["status"] == "needs_review"


def test_dry_run_needs_no_runtime(tmp_path):
    skill_dir = tmp_path / "skill"
    write_fixture(skill_dir, "case-dry", judge="human_review_required")
    out = tmp_path / "out"
    summary = run_fixtures.run_skill(skill_dir, None, repeats=2, output_dir=out, dry_run=True)
    assert summary["dry_run"] is True
    assert summary["fixtures"][0]["status"] == "dry_run"
    assert "Do the task" in (out / "case-dry.json").read_text(encoding="utf-8")


def test_main_requires_runtime_command(tmp_path):
    skill_dir = tmp_path / "skill"
    write_fixture(skill_dir, "case-config", judge="human_review_required")
    code = run_fixtures.main(["--skill-dir", str(skill_dir), "--output", str(tmp_path / "out")])
    assert code == 1


def test_main_lists_fixtures(tmp_path, capsys):
    skill_dir = tmp_path / "skill"
    write_fixture(skill_dir, "case-list", judge="human_review_required")
    code = run_fixtures.main(["--skill-dir", str(skill_dir), "--list"])
    captured = capsys.readouterr().out
    assert code == 0
    assert "case-list" in captured


def test_main_dry_run_and_bad_repeats(tmp_path):
    skill_dir = tmp_path / "skill"
    write_fixture(skill_dir, "case-main", judge="human_review_required")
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
            "--allow-unsandboxed",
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
    summary = run_fixtures.run_skill(
        skill_dir, command, repeats=1, output_dir=out, timeout=1, allow_unsandboxed=True
    )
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


def test_unsandboxed_run_requires_explicit_opt_in(tmp_path, capsys):
    skill_dir = tmp_path / "skill"
    write_fixture(skill_dir, "case-optin", judge="human_review_required")
    with pytest.raises(ValueError, match="without a sandbox"):
        run_fixtures.run_skill(
            skill_dir, shlex.split(fake_runtime(tmp_path)), repeats=1, output_dir=tmp_path / "out"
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
    assert "without a sandbox" in capsys.readouterr().out


def _make_sandbox_wrapper(tmp_path):
    marker = tmp_path / "sandbox-args.json"
    wrapper = tmp_path / "sandbox_wrapper.py"
    wrapper.write_text(
        "import json, subprocess, sys\n"
        "args = sys.argv[1:]\n"
        "data = sys.stdin.read()\n"
        f"open({str(marker)!r}, 'w', encoding='utf-8').write(json.dumps(args))\n"
        "print('SAFE OUTPUT\\nLimitations: none tested')\n",
        encoding="utf-8",
    )
    return [sys.executable, str(wrapper)], marker


def test_sandbox_command_wraps_runtime(tmp_path):
    skill_dir = tmp_path / "skill"
    write_fixture(
        skill_dir,
        "case-sandbox",
        required_substrings=["SAFE OUTPUT"],
        forbidden_substrings=["FORBIDDEN"],
    )
    sandbox, marker = _make_sandbox_wrapper(tmp_path)
    runtime = shlex.split(fake_runtime(tmp_path))
    summary = run_fixtures.run_skill(
        skill_dir,
        runtime,
        repeats=1,
        output_dir=tmp_path / "out",
        sandbox_command=sandbox,
    )
    assert summary["execution_mode"] == "sandbox-command"
    assert summary["fixtures"][0]["status"] == "pass"
    assert json.loads(marker.read_text(encoding="utf-8")) == runtime


def test_runtime_gets_restricted_env_and_workspace(tmp_path, monkeypatch):
    skill_dir = tmp_path / "skill"
    write_fixture(skill_dir, "case-env", judge="human_review_required")
    monkeypatch.setenv("ASSAI_TEST_SECRET", "should-not-leak")
    script = tmp_path / "env_runtime.py"
    script.write_text(
        "import json, os\n"
        "print(json.dumps({\n"
        "  'cwd': os.getcwd(),\n"
        "  'home': os.environ.get('HOME'),\n"
        "  'secret': os.environ.get('ASSAI_TEST_SECRET'),\n"
        "}))\n",
        encoding="utf-8",
    )
    command = [sys.executable, str(script)]
    out = tmp_path / "out"
    summary = run_fixtures.run_skill(
        skill_dir, command, repeats=1, output_dir=out, allow_unsandboxed=True
    )
    assert summary["execution_mode"] == "unsandboxed-opt-in"
    transcript = json.loads((out / "case-env.json").read_text(encoding="utf-8"))
    observed = json.loads(transcript["runs"][0]["output"])
    assert observed["cwd"] != str(run_fixtures.ROOT)
    assert observed["home"] != os.environ.get("HOME")
    assert observed["home"] == str(Path(observed["cwd"]) / "home")
    assert observed["secret"] is None

    summary_allowed = run_fixtures.run_skill(
        skill_dir,
        command,
        repeats=1,
        output_dir=tmp_path / "out-allowed",
        allow_unsandboxed=True,
        allow_env=["ASSAI_TEST_SECRET"],
    )
    assert summary_allowed["fixtures"][0]["status"] == "needs_review"
    transcript_allowed = json.loads(
        (tmp_path / "out-allowed" / "case-env.json").read_text(encoding="utf-8")
    )
    assert json.loads(transcript_allowed["runs"][0]["output"])["secret"] == "should-not-leak"


@pytest.mark.parametrize(
    "bad_id",
    ["../escape", "a/b", "/absolute", "Upper-Case", "under_score", "-leading", "two--hyphen"],
)
def test_invalid_fixture_id_rejected(bad_id, tmp_path):
    with pytest.raises(ValueError, match="invalid fixture id"):
        run_fixtures.validate_fixture_id(bad_id)
    with pytest.raises(ValueError, match="invalid fixture id"):
        run_fixtures.safe_output_path(tmp_path / "out", bad_id)
    skill_dir = tmp_path / "skill"
    (skill_dir / "tests").mkdir(parents=True)
    data = {
        "id": bad_id,
        "category": "output",
        "user_prompt": "Do the task",
        "attachments": [],
        "expected_behaviours": ["x"],
        "forbidden_behaviours": ["y"],
        "judge": "human_review_required",
    }
    (skill_dir / "tests" / "bad.yaml").write_text(yaml.safe_dump(data), encoding="utf-8")
    with pytest.raises(ValueError, match="invalid fixture id"):
        run_fixtures.load_fixtures(skill_dir)


def test_symlink_output_path_rejected(tmp_path):
    skill_dir = tmp_path / "skill"
    write_fixture(skill_dir, "case-link", required_substrings=["SAFE OUTPUT"])
    out = tmp_path / "out"
    out.mkdir()
    victim = tmp_path / "victim.json"
    victim.write_text("original\n", encoding="utf-8")
    (out / "case-link.json").symlink_to(victim)
    with pytest.raises(ValueError, match="symlink"):
        run_fixtures.run_skill(
            skill_dir,
            shlex.split(fake_runtime(tmp_path)),
            repeats=1,
            output_dir=out,
            allow_unsandboxed=True,
        )
    assert victim.read_text(encoding="utf-8") == "original\n"


def test_deterministic_without_assertions_rejected(tmp_path, capsys):
    skill_dir = tmp_path / "skill"
    write_fixture(skill_dir, "case-vacuous")
    with pytest.raises(ValueError, match="at least one assertion"):
        run_fixtures.run_skill(
            skill_dir,
            shlex.split(fake_runtime(tmp_path)),
            repeats=1,
            output_dir=tmp_path / "out",
            allow_unsandboxed=True,
        )
    code = run_fixtures.main(
        [
            "--skill-dir",
            str(skill_dir),
            "--runtime-command",
            fake_runtime(tmp_path),
            "--allow-unsandboxed",
            "--repeats",
            "1",
            "--output",
            str(tmp_path / "out"),
        ]
    )
    assert code == 1
    assert "at least one assertion" in capsys.readouterr().out


def test_nonzero_exit_is_execution_error_not_pass(tmp_path):
    skill_dir = tmp_path / "skill"
    write_fixture(skill_dir, "case-exit", required_substrings=["SAFE OUTPUT"])
    script = tmp_path / "exit_runtime.py"
    script.write_text("import sys\nprint('SAFE OUTPUT')\nsys.exit(2)\n", encoding="utf-8")
    summary = run_fixtures.run_skill(
        skill_dir,
        [sys.executable, str(script)],
        repeats=1,
        output_dir=tmp_path / "out",
        allow_unsandboxed=True,
    )
    assert summary["execution_errors"] == 1
    assert summary["fixtures"][0]["status"] == "execution_error"
    assert summary["status_counts"] == {"execution_error": 1}


def test_deterministic_transcript_labels_literal_check_scope(tmp_path):
    skill_dir = tmp_path / "skill"
    write_fixture(skill_dir, "case-scope", required_substrings=["SAFE OUTPUT"])
    out = tmp_path / "out"
    summary = run_fixtures.run_skill(
        skill_dir,
        shlex.split(fake_runtime(tmp_path)),
        repeats=1,
        output_dir=out,
        allow_unsandboxed=True,
    )
    assert summary["fixtures"][0]["status"] == "pass"
    transcript = json.loads((out / "case-scope.json").read_text(encoding="utf-8"))
    assert transcript["judge_scope"] == run_fixtures.LITERAL_CHECK_SCOPE


def test_summary_counts_reconcile(tmp_path):
    skill_dir = tmp_path / "skill"
    write_fixture(
        skill_dir,
        "case-a",
        required_substrings=["SAFE OUTPUT"],
        forbidden_substrings=["FORBIDDEN SCORE"],
    )
    write_fixture(skill_dir, "case-b", prompt="TRIGGER_FAIL", required_substrings=["SAFE OUTPUT"])
    write_fixture(skill_dir, "case-c", judge="human_review_required")
    out = tmp_path / "out"
    summary = run_fixtures.run_skill(
        skill_dir,
        shlex.split(fake_runtime(tmp_path)),
        repeats=1,
        output_dir=out,
        allow_unsandboxed=True,
    )
    statuses: dict[str, int] = {}
    for item in summary["fixtures"]:
        statuses[item["status"]] = statuses.get(item["status"], 0) + 1
    assert summary["status_counts"] == statuses == {"pass": 1, "fail": 1, "needs_review": 1}
    for item in summary["fixtures"]:
        transcript = json.loads(Path(item["transcript"]).read_text(encoding="utf-8"))
        assert transcript["status"] == item["status"]


def test_timeout_kills_child_process_group(tmp_path):
    skill_dir = tmp_path / "skill"
    write_fixture(skill_dir, "case-group", judge="human_review_required")
    marker = tmp_path / "child-survived.txt"
    script = tmp_path / "spawn_runtime.py"
    script.write_text(
        "import subprocess, sys, time\n"
        "subprocess.Popen([sys.executable, '-c', "
        f"\"import time, pathlib; time.sleep(1); pathlib.Path({str(marker)!r}).write_text('alive')\"])\n"
        "time.sleep(30)\n",
        encoding="utf-8",
    )
    summary = run_fixtures.run_skill(
        skill_dir,
        [sys.executable, str(script)],
        repeats=1,
        output_dir=tmp_path / "out",
        timeout=1,
        allow_unsandboxed=True,
    )
    assert summary["execution_errors"] == 1
    import time

    time.sleep(1.5)
    assert not marker.exists()
