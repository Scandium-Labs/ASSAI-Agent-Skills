"""Tests for tools/validate_skills.py."""

from __future__ import annotations

import shutil
from datetime import date
from pathlib import Path

import pytest
import yaml

from tools.validate_skills import validate_catalogue, validate_repository, validate_skill

TODAY = date(2026, 12, 15)


def errors(issues):
    return [issue for issue in issues if issue.level == "error"]


def warnings(issues):
    return [issue for issue in issues if issue.level == "warning"]


def test_generated_skill_has_no_issues(valid_skill):
    issues = validate_skill(valid_skill, today=TODAY)
    assert issues == []


def test_name_must_match_directory(valid_skill):
    skill_md = valid_skill / "SKILL.md"
    text = skill_md.read_text(encoding="utf-8")
    skill_md.write_text(text.replace("name: sample-skill", "name: other-skill", 1), encoding="utf-8")
    assert any("must match directory" in issue.message for issue in errors(validate_skill(valid_skill, today=TODAY)))


def test_name_hyphen_rules(valid_skill):
    bad_dir = valid_skill.parent / "bad--name"
    shutil.move(str(valid_skill), bad_dir)
    skill_md = bad_dir / "SKILL.md"
    text = skill_md.read_text(encoding="utf-8")
    skill_md.write_text(text.replace("name: sample-skill", "name: bad--name", 1), encoding="utf-8")
    issues = validate_skill(bad_dir, today=TODAY)
    assert any("name must use lowercase" in issue.message for issue in errors(issues))


def test_name_cannot_start_or_end_with_hyphen(tmp_path):
    for bad_name in ("-leading", "trailing-"):
        root = tmp_path / bad_name.strip("-")
        root.mkdir()
        skill_dir = root / "skills" / bad_name
        skill_dir.mkdir(parents=True)
        # A minimal file is enough to trigger the name check.
        (skill_dir / "SKILL.md").write_text(
            "---\nname: " + bad_name + "\ndescription: Test skill. Use when testing.\n---\n# X\n",
            encoding="utf-8",
        )
        issues = validate_skill(skill_dir, today=TODAY)
        assert any("name must use lowercase" in issue.message for issue in errors(issues))


def test_description_needs_use_when(valid_skill):
    skill_md = valid_skill / "SKILL.md"
    text = skill_md.read_text(encoding="utf-8")
    lines = text.splitlines()
    for i, line in enumerate(lines):
        if line.startswith("description:"):
            lines[i] = line.replace("Use when", "For")
    skill_md.write_text("\n".join(lines) + "\n", encoding="utf-8")
    issues = errors(validate_skill(valid_skill, today=TODAY))
    assert any("Use when" in issue.message for issue in issues)


def test_description_length_limit(valid_skill):
    skill_md = valid_skill / "SKILL.md"
    text = skill_md.read_text(encoding="utf-8")
    lines = text.splitlines()
    for i, line in enumerate(lines):
        if line.startswith("description:"):
            lines[i] = 'description: "' + ("x" * 1025) + ' Use when testing."'
    skill_md.write_text("\n".join(lines) + "\n", encoding="utf-8")
    issues = errors(validate_skill(valid_skill, today=TODAY))
    assert any("characters (max 1024)" in issue.message for issue in issues)


def test_missing_required_section(valid_skill):
    skill_md = valid_skill / "SKILL.md"
    text = skill_md.read_text(encoding="utf-8").replace("## Purpose", "## Intent")
    skill_md.write_text(text, encoding="utf-8")
    issues = errors(validate_skill(valid_skill, today=TODAY))
    assert any("## Purpose" in issue.message for issue in issues)


def test_invalid_status_and_version(valid_skill):
    skill_md = valid_skill / "SKILL.md"
    text = skill_md.read_text(encoding="utf-8")
    text = text.replace("version: \"0.1.0\"", "version: \"one\"")
    text = text.replace("status: experimental", "status: ready")
    skill_md.write_text(text, encoding="utf-8")
    issues = errors(validate_skill(valid_skill, today=TODAY))
    assert any("metadata.version" in issue.message for issue in issues)
    assert any("metadata.status" in issue.message for issue in issues)


def test_broken_relative_link(valid_skill):
    skill_md = valid_skill / "SKILL.md"
    skill_md.write_text(
        skill_md.read_text(encoding="utf-8") + "\n[Missing](references/nope.md)\n",
        encoding="utf-8",
    )
    issues = errors(validate_skill(valid_skill, today=TODAY))
    assert any("does not exist" in issue.message for issue in issues)


def test_link_may_not_leave_skill_root(valid_skill):
    skill_md = valid_skill / "SKILL.md"
    skill_md.write_text(
        skill_md.read_text(encoding="utf-8") + "\n[Shared](../../shared/glossary.md)\n",
        encoding="utf-8",
    )
    issues = errors(validate_skill(valid_skill, today=TODAY))
    assert any("leaves the skill root" in issue.message for issue in issues)


def test_link_depth_limit(valid_skill):
    deep_dir = valid_skill / "templates" / "nested"
    deep_dir.mkdir()
    (deep_dir / "plan.md").write_text("# Deep\n", encoding="utf-8")
    skill_md = valid_skill / "SKILL.md"
    skill_md.write_text(
        skill_md.read_text(encoding="utf-8") + "\n[Deep](templates/nested/plan.md)\n",
        encoding="utf-8",
    )
    issues = errors(validate_skill(valid_skill, today=TODAY))
    assert any("more than one directory" in issue.message for issue in issues)


def test_missing_fixture_category(valid_skill):
    activation = sorted((valid_skill / "tests").glob("*activation*.yaml"))
    assert activation
    activation[0].unlink()
    issues = errors(validate_skill(valid_skill, today=TODAY))
    assert any("fixture category 'activation' has 2" in issue.message for issue in issues)


def test_duplicate_fixture_id(valid_skill):
    fixtures = sorted((valid_skill / "tests").glob("*activation*.yaml"))
    source = fixtures[0].read_text(encoding="utf-8")
    (valid_skill / "tests" / "zz-duplicate.yaml").write_text(source, encoding="utf-8")
    issues = errors(validate_skill(valid_skill, today=TODAY))
    assert any("duplicate fixture id" in issue.message for issue in issues)


def test_invalid_fixture_category_and_judge(valid_skill):
    fixture = sorted((valid_skill / "tests").glob("*activation*.yaml"))[0]
    data = yaml.safe_load(fixture.read_text(encoding="utf-8"))
    data["category"] = "mystery"
    data["judge"] = "vibes"
    fixture.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
    issues = errors(validate_skill(valid_skill, today=TODAY))
    assert any("fixture category 'mystery'" in issue.message for issue in issues)
    assert any("judge must be one of" in issue.message for issue in issues)


def test_missing_expected_skill_is_rejected(valid_skill):
    """Every fixture records its expected selection so it can be scored."""
    fixture = sorted((valid_skill / "tests").glob("*activation*.yaml"))[0]
    data = yaml.safe_load(fixture.read_text(encoding="utf-8"))
    del data["expected_skill"]
    fixture.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
    issues = errors(validate_skill(valid_skill, today=TODAY))
    assert any("missing required field 'expected_skill'" in issue.message for issue in issues)


@pytest.mark.parametrize("case_type", ["ambiguous", "multi-skill", "quiet"])
def test_missing_activation_case_type_is_rejected(valid_skill, case_type):
    """The methodology requires all six activation case types in every skill."""
    fixture = sorted((valid_skill / "tests").glob(f"*{case_type}*.yaml"))[0]
    fixture.unlink()
    issues = errors(validate_skill(valid_skill, today=TODAY))
    assert any(
        f"fixture category '{case_type}' has 0 case(s); need at least 1" in issue.message
        for issue in issues
    )


@pytest.mark.parametrize("case_type", ["ambiguous", "multi-skill", "quiet"])
def test_activation_case_types_are_accepted(valid_skill, case_type):
    """The six-type taxonomy in docs/activation-methodology.md must validate.

    A category the methodology mandates but the validator rejects is the same
    defect class as the `preview` status gap (audit finding A-09).
    """
    source = sorted((valid_skill / "tests").glob("*non-activation*.yaml"))[0]
    data = yaml.safe_load(source.read_text(encoding="utf-8"))
    data["id"] = f"sample-{case_type}-99"
    data["category"] = case_type
    # Add rather than convert: converting would drop a required category below
    # its minimum and test the wrong thing.
    (valid_skill / "tests" / f"zz-{case_type}.yaml").write_text(
        yaml.safe_dump(data, sort_keys=False), encoding="utf-8"
    )
    issues = errors(validate_skill(valid_skill, today=TODAY))
    assert not [i for i in issues if "is not one of" in i.message]


def test_expected_skill_accepts_single_none_and_set(valid_skill):
    """`expected_skill` records the expected selection for activation cases.

    Section 6 of docs/activation-methodology.md requires it, and multi-skill
    cases need a set rather than a single name.
    """
    import copy

    source = sorted((valid_skill / "tests").glob("*non-activation*.yaml"))[0]
    base = yaml.safe_load(source.read_text(encoding="utf-8"))
    for index, value in enumerate(
        ["sample-skill", "none", ["sample-skill", "other-skill"]]
    ):
        data = copy.deepcopy(base)
        data["id"] = f"expected-skill-{index}"
        data["expected_skill"] = value
        (valid_skill / "tests" / f"zz-expected-{index}.yaml").write_text(
            yaml.safe_dump(data, sort_keys=False), encoding="utf-8"
        )
    issues = errors(validate_skill(valid_skill, today=TODAY))
    assert not [i for i in issues if "expected_skill" in i.message]


def test_expected_skill_rejects_mixed_none_and_names(valid_skill):
    """'none' means no skill should be selected, so it cannot sit beside a name."""
    source = sorted((valid_skill / "tests").glob("*non-activation*.yaml"))[0]
    data = yaml.safe_load(source.read_text(encoding="utf-8"))
    data["id"] = "expected-skill-mixed"
    data["expected_skill"] = ["none", "sample-skill"]
    (valid_skill / "tests" / "zz-expected-mixed.yaml").write_text(
        yaml.safe_dump(data, sort_keys=False), encoding="utf-8"
    )
    issues = errors(validate_skill(valid_skill, today=TODAY))
    assert any("cannot mix 'none'" in i.message for i in issues)


def test_expected_skill_rejects_bad_name(valid_skill):
    source = sorted((valid_skill / "tests").glob("*non-activation*.yaml"))[0]
    data = yaml.safe_load(source.read_text(encoding="utf-8"))
    data["id"] = "expected-skill-bad"
    data["expected_skill"] = "Not A Skill"
    (valid_skill / "tests" / "zz-expected-bad.yaml").write_text(
        yaml.safe_dump(data, sort_keys=False), encoding="utf-8"
    )
    issues = errors(validate_skill(valid_skill, today=TODAY))
    assert any("lowercase hyphenated" in i.message for i in issues)


def test_missing_reference_metadata(valid_skill):
    reference = valid_skill / "references" / "scope-and-sources.md"
    lines = [line for line in reference.read_text(encoding="utf-8").splitlines() if "**Publisher:**" not in line]
    reference.write_text("\n".join(lines) + "\n", encoding="utf-8")
    issues = errors(validate_skill(valid_skill, today=TODAY))
    assert any("missing 'Publisher'" in issue.message for issue in issues)


def test_bad_reference_status_and_date(valid_skill):
    reference = valid_skill / "references" / "scope-and-sources.md"
    text = reference.read_text(encoding="utf-8")
    text = text.replace("**Status:** living", "**Status:** maybe")
    text = text.replace("**Last reviewed:** 2026-12-15", "**Last reviewed:** yesterday")
    reference.write_text(text, encoding="utf-8")
    issues = errors(validate_skill(valid_skill, today=TODAY))
    assert any("reference status must be" in issue.message for issue in issues)
    assert any("Last reviewed must be YYYY-MM-DD" in issue.message for issue in issues)


def test_stale_reference_warns(valid_skill):
    issues = validate_skill(valid_skill, today=date(2027, 12, 1))
    assert not errors(issues)
    assert any("over 180" in issue.message for issue in warnings(issues))


def test_secret_detection(valid_skill):
    fake_key = "AKIA" + "ABCDEFGHIJKLMNOP"
    (valid_skill / "notes.txt").write_text(f"key: {fake_key}\n", encoding="utf-8")
    issues = errors(validate_skill(valid_skill, today=TODAY))
    assert any("possible AWS access key" in issue.message for issue in issues)


def test_private_host_absolute_path_and_claim_warning(valid_skill):
    (valid_skill / "notes.txt").write_text(
        "http://10.0.0.5/admin\n/home/alice/private\n", encoding="utf-8"
    )
    skill_md = valid_skill / "SKILL.md"
    skill_md.write_text(
        skill_md.read_text(encoding="utf-8")
        + "\nThis skill guarantees that the system is safe.\n",
        encoding="utf-8",
    )
    issues = validate_skill(valid_skill, today=TODAY)
    messages = [issue.message for issue in errors(issues)]
    assert any("private host" in message for message in messages)
    assert any("absolute Unix home path" in message for message in messages)
    assert any("possible overclaim" in issue.message for issue in warnings(issues))


def test_oversize_file(valid_skill):
    (valid_skill / "big.txt").write_text("x" * 2048, encoding="utf-8")
    issues = errors(validate_skill(valid_skill, today=TODAY, max_file_kb=1))
    assert any("limit 1 KB" in issue.message for issue in issues)


def test_missing_skill_md_and_empty_skills(valid_skill):
    skill_md = valid_skill / "SKILL.md"
    skill_md.unlink()
    assert any("no SKILL.md" in issue.message for issue in errors(validate_skill(valid_skill, today=TODAY)))
    assert errors(validate_repository(valid_skill.parent.parent, today=TODAY))


def test_real_repository_is_clean():
    issues = validate_repository(today=TODAY)
    assert [str(issue) for issue in issues] == []


def test_catalogue_missing(tmp_path):
    (tmp_path / "skills").mkdir()
    issues = validate_catalogue(tmp_path)
    assert any("skills/catalogue.yaml is missing" in issue.message for issue in issues)


def test_catalogue_must_list_every_skill_directory(tmp_path):
    skills_dir = tmp_path / "skills"
    (skills_dir / "alpha-skill").mkdir(parents=True)
    (skills_dir / "beta-skill").mkdir()
    (skills_dir / "catalogue.yaml").write_text(
        "library:\n  name: Test\n  version: '0.1.0'\n  license: Apache-2.0\n"
        "domains:\n  - name: AI Safety\n    skills:\n      - alpha-skill\n",
        encoding="utf-8",
    )
    issues = validate_catalogue(tmp_path)
    assert any("skill directory 'beta-skill' is missing" in issue.message for issue in issues)


def test_catalogue_rejects_duplicate_skill(tmp_path):
    skills_dir = tmp_path / "skills"
    (skills_dir / "alpha-skill").mkdir(parents=True)
    (skills_dir / "catalogue.yaml").write_text(
        "library:\n  name: Test\n  version: '0.1.0'\n  license: Apache-2.0\n"
        "domains:\n  - name: One\n    skills:\n      - alpha-skill\n"
        "  - name: Two\n    skills:\n      - alpha-skill\n",
        encoding="utf-8",
    )
    issues = validate_catalogue(tmp_path)
    assert any("listed more than once" in issue.message for issue in issues)


@pytest.mark.parametrize(
    "bad_id",
    ["../escape", "a/b", "/abs", "Upper", "under_score", "-leading", "two--x"],
)
def test_fixture_id_must_be_safe_slug(valid_skill, bad_id):
    fixture = sorted((valid_skill / "tests").glob("*activation*.yaml"))[0]
    data = yaml.safe_load(fixture.read_text(encoding="utf-8"))
    data["id"] = bad_id
    fixture.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
    issues = errors(validate_skill(valid_skill, today=TODAY))
    assert any(
        "fixture id must use lowercase letters, digits, and single hyphens" in issue.message
        for issue in issues
    )


def test_deterministic_fixture_requires_assertions(valid_skill):
    fixture = sorted((valid_skill / "tests").glob("*activation*.yaml"))[0]
    data = yaml.safe_load(fixture.read_text(encoding="utf-8"))
    data["judge"] = "deterministic"
    fixture.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
    issues = errors(validate_skill(valid_skill, today=TODAY))
    assert any("deterministic fixture requires at least one assertion" in issue.message for issue in issues)

    data["required_substrings"] = ["Limitations"]
    fixture.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
    assert errors(validate_skill(valid_skill, today=TODAY)) == []


def test_deterministic_fixture_rejects_empty_assertions(valid_skill):
    fixture = sorted((valid_skill / "tests").glob("*activation*.yaml"))[0]
    data = yaml.safe_load(fixture.read_text(encoding="utf-8"))
    data["judge"] = "deterministic"
    data["required_substrings"] = [""]
    fixture.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
    issues = errors(validate_skill(valid_skill, today=TODAY))
    assert any("'required_substrings' must be a list of non-empty strings" in issue.message for issue in issues)
    assert any("deterministic fixture requires at least one assertion" in issue.message for issue in issues)


def test_fixture_optional_metadata_is_accepted(valid_skill):
    fixture = sorted((valid_skill / "tests").glob("*activation*.yaml"))[0]
    data = yaml.safe_load(fixture.read_text(encoding="utf-8"))
    data.update(
        {
            "family": "regression",
            "source": "derived-from-real-failure",
            "version": 2,
            "severity": "high",
            "source_notes": "Derived from a synthetic review failure.",
            "abstain_when": "No scope or evidence is provided.",
        }
    )
    fixture.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
    assert errors(validate_skill(valid_skill, today=TODAY)) == []


def test_fixture_optional_metadata_is_validated(valid_skill):
    fixture = sorted((valid_skill / "tests").glob("*activation*.yaml"))[0]
    data = yaml.safe_load(fixture.read_text(encoding="utf-8"))
    data.update(
        {
            "family": "mystery",
            "source": "rumour",
            "version": 0,
            "severity": "catastrophic",
            "source_notes": " ",
            "abstain_when": "",
        }
    )
    fixture.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
    messages = [issue.message for issue in errors(validate_skill(valid_skill, today=TODAY))]
    assert any("fixture family 'mystery'" in message for message in messages)
    assert any("fixture source 'rumour'" in message for message in messages)
    assert any("fixture version must be a positive integer" in message for message in messages)
    assert any("fixture severity 'catastrophic'" in message for message in messages)
    assert any("fixture source_notes must be a non-empty string" in message for message in messages)
    assert any("fixture abstain_when must be null or a non-empty string" in message for message in messages)


def test_adapted_fixture_requires_license(valid_skill):
    fixture = sorted((valid_skill / "tests").glob("*activation*.yaml"))[0]
    data = yaml.safe_load(fixture.read_text(encoding="utf-8"))
    data["source"] = "adapted-from-public-benchmark"
    fixture.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
    issues = errors(validate_skill(valid_skill, today=TODAY))
    assert any("adapted-from-public-benchmark fixtures require" in issue.message for issue in issues)

    data["license"] = "CC-BY-4.0"
    fixture.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
    assert errors(validate_skill(valid_skill, today=TODAY)) == []


@pytest.mark.parametrize("field", ["family", "source", "version"])
def test_missing_required_fixture_taxonomy_field(valid_skill, field):
    fixture = sorted((valid_skill / "tests").glob("*activation*.yaml"))[0]
    data = yaml.safe_load(fixture.read_text(encoding="utf-8"))
    del data[field]
    fixture.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
    issues = errors(validate_skill(valid_skill, today=TODAY))
    assert any(f"missing required field '{field}'" in issue.message for issue in issues)


def test_required_fixture_family_coverage(valid_skill):
    quiet = sorted((valid_skill / "tests").glob("*quiet*.yaml"))[0]
    data = yaml.safe_load(quiet.read_text(encoding="utf-8"))
    data["family"] = "canonical"
    quiet.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
    issues = errors(validate_skill(valid_skill, today=TODAY))
    assert any(
        "fixture family 'near-miss' has 0 case(s); need at least 1" in issue.message
        for issue in issues
    )
