#!/usr/bin/env python3
"""Validate published evaluation result bundles for consistency and provenance."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

import yaml

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools import assai_common as common  # noqa: E402

ALLOWED_FILES = {"manifest.yaml", "summary.json", "report.md"}
REVIEW_STATES = {"UNREVIEWED", "SELF_REVIEWED", "INDEPENDENTLY_REVIEWED"}
SHA1_RE = re.compile(r"^[0-9a-f]{40}$")
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
PROVENANCE_STRINGS = (
    "skill.name",
    "condition",
    "agent.runtime",
    "agent.version",
    "model.provider",
    "model.id",
    "model.version",
    "environment.image_or_snapshot",
    "environment.tools_manifest_hash",
    "environment.permissions",
)


def _has_path(data: dict, dotted: str) -> bool:
    current: Any = data
    for part in dotted.split("."):
        if not isinstance(current, dict) or part not in current:
            return False
        current = current[part]
    return True


def _get_path(data: dict, dotted: str) -> Any:
    current: Any = data
    for part in dotted.split("."):
        if not isinstance(current, dict):
            return None
        current = current.get(part)
    return current


def _is_int(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def _is_number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def load_protocol(root: Path = common.ROOT) -> dict:
    return yaml.safe_load((root / "evals" / "protocol.yaml").read_text(encoding="utf-8"))


def _check_metric(name: str, metric: Any, prefix: str) -> list[str]:
    problems: list[str] = []
    if not isinstance(metric, dict):
        return [f"{prefix}: metrics.{name} must be a mapping"]
    numerator = metric.get("n", metric.get("relevant_in_top"))
    denominator = metric.get("denominator", metric.get("loaded_slots"))
    if not _is_int(numerator):
        problems.append(f"{prefix}: metrics.{name} numerator must be an integer")
    if not _is_int(denominator):
        problems.append(f"{prefix}: metrics.{name} denominator must be an integer")
    if _is_int(numerator) and _is_int(denominator):
        if denominator <= 0:
            problems.append(f"{prefix}: metrics.{name} denominator must be positive")
        elif numerator < 0 or numerator > denominator:
            problems.append(f"{prefix}: metrics.{name} numerator must be between 0 and denominator")
    value = metric.get("value")
    if not _is_number(value) or not 0 <= value <= 1:
        problems.append(f"{prefix}: metrics.{name} value must be a number in [0, 1]")
    elif _is_int(numerator) and _is_int(denominator) and denominator > 0:
        expected = numerator / denominator
        if abs(value - expected) > 0.00051:
            problems.append(
                f"{prefix}: metrics.{name} value {value} does not match {numerator}/{denominator}"
            )
    if "wilson_95" not in metric:
        problems.append(f"{prefix}: metrics.{name} must record an interval method (wilson_95)")
    else:
        interval = metric["wilson_95"]
        if (
            not isinstance(interval, list)
            or len(interval) != 2
            or not all(_is_number(bound) for bound in interval)
        ):
            problems.append(f"{prefix}: metrics.{name}.wilson_95 must be two numeric bounds")
        elif not (0 <= interval[0] <= interval[1] <= 1):
            problems.append(f"{prefix}: metrics.{name}.wilson_95 bounds must be ordered within [0, 1]")
    return problems


def validate_result_bundle(
    directory: Path, protocol: dict | None = None, root: Path | None = None
) -> list[str]:
    """Return all integrity problems for one published result bundle."""
    directory = directory.resolve()
    root = (root or common.ROOT).resolve()
    protocol = protocol or load_protocol(root)
    prefix = str(directory.relative_to(root)) if directory.is_relative_to(root) else str(directory)
    problems: list[str] = []
    if not directory.is_dir():
        return [f"{prefix}: result bundle directory does not exist"]

    files = sorted(path.name for path in directory.iterdir() if path.is_file())
    dirs = sorted(path.name for path in directory.iterdir() if path.is_dir())
    if dirs:
        problems.append(f"{prefix}: result bundle must not contain subdirectories: {dirs}")
    missing = sorted(ALLOWED_FILES - set(files))
    extra = sorted(set(files) - ALLOWED_FILES)
    if missing:
        problems.append(f"{prefix}: missing result file(s): {', '.join(missing)}")
    if extra:
        problems.append(f"{prefix}: unexpected result file(s), possible transcript/raw output: {', '.join(extra)}")
    if missing:
        return problems

    try:
        manifest = yaml.safe_load((directory / "manifest.yaml").read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001 - report parse failure
        return problems + [f"{prefix}: manifest.yaml does not parse: {exc}"]
    try:
        summary = json.loads((directory / "summary.json").read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001 - report parse failure
        return problems + [f"{prefix}: summary.json does not parse: {exc}"]
    report = (directory / "report.md").read_text(encoding="utf-8")
    if not isinstance(manifest, dict):
        return problems + [f"{prefix}: manifest.yaml must be a mapping"]
    if not isinstance(summary, dict):
        return problems + [f"{prefix}: summary.json must be a mapping"]

    for field in protocol.get("required_manifest_fields", []):
        if not _has_path(manifest, field):
            problems.append(f"{prefix}: manifest is missing required field '{field}'")
    if manifest.get("protocol_version") != protocol.get("protocol_version"):
        problems.append(f"{prefix}: manifest protocol_version does not match protocol")

    review_state = manifest.get("review_state")
    if review_state not in REVIEW_STATES:
        problems.append(f"{prefix}: manifest review_state is not allowed")
    if summary.get("review_state") != review_state:
        problems.append(f"{prefix}: summary review_state must match manifest review_state")
    if review_state and review_state not in report:
        problems.append(f"{prefix}: report must state the review_state")
    if summary.get("human_reviewed") is False and review_state == "INDEPENDENTLY_REVIEWED":
        problems.append(f"{prefix}: human_reviewed false cannot coexist with INDEPENDENTLY_REVIEWED")
    if summary.get("human_reviewed") is False:
        if summary.get("human_reviewed_passes") is not None:
            problems.append(f"{prefix}: human_reviewed false cannot report human_reviewed_passes")
        if "no human" not in report.lower() and "not human" not in report.lower():
            problems.append(f"{prefix}: unreviewed bundle report must state that no human reviewed it")

    run_id = manifest.get("run_id")
    if not isinstance(run_id, str) or not run_id.strip():
        problems.append(f"{prefix}: manifest run_id must be a non-empty string")
    elif summary.get("run_id") != run_id:
        problems.append(f"{prefix}: summary run_id must match manifest run_id")
    elif run_id not in report:
        problems.append(f"{prefix}: report must include the run_id")
    if manifest.get("suite") != summary.get("suite"):
        problems.append(f"{prefix}: summary suite must match manifest suite")

    skill = manifest.get("skill") if isinstance(manifest.get("skill"), dict) else {}
    git_commit = skill.get("git_commit")
    content_hash = skill.get("content_hash")
    suite_hash = skill.get("suite_hash")
    if not isinstance(git_commit, str) or not SHA1_RE.fullmatch(git_commit):
        problems.append(f"{prefix}: skill.git_commit must be a 40-character lowercase hex SHA")
    if not isinstance(content_hash, str) or not SHA256_RE.fullmatch(content_hash):
        problems.append(f"{prefix}: skill.content_hash must be a 64-character lowercase hex SHA-256")
    if not isinstance(suite_hash, str) or not SHA256_RE.fullmatch(suite_hash):
        problems.append(f"{prefix}: skill.suite_hash must be a 64-character lowercase hex SHA-256")
    for dotted in PROVENANCE_STRINGS:
        value = _get_path(manifest, dotted)
        if value is None or (isinstance(value, str) and not value.strip()):
            problems.append(f"{prefix}: manifest field '{dotted}' must be recorded or 'not-recorded'")
    timeout_seconds = _get_path(manifest, "budget.timeout_seconds")
    if not _is_int(timeout_seconds) or timeout_seconds <= 0:
        problems.append(f"{prefix}: budget.timeout_seconds must be a positive integer")
    agent_profile = _get_path(manifest, "agent.agent_profile")
    if agent_profile is not None and (not isinstance(agent_profile, str) or not agent_profile.strip()):
        problems.append(f"{prefix}: agent.agent_profile must be a non-empty string if present")
    if not isinstance(manifest.get("graders"), list) or not manifest["graders"]:
        problems.append(f"{prefix}: manifest graders must be a non-empty list")
    limitations = manifest.get("limitations")
    if (
        not isinstance(limitations, list)
        or not limitations
        or any(not isinstance(item, str) or not item.strip() for item in limitations)
    ):
        problems.append(f"{prefix}: manifest limitations must be a non-empty list of strings")

    results = manifest.get("results") if isinstance(manifest.get("results"), dict) else {}
    passed_trials = results.get("passed_trials")
    if summary.get("human_reviewed") is False and _is_int(passed_trials):
        problems.append(f"{prefix}: unreviewed result cannot claim integer passed_trials")

    trials = manifest.get("trials") if isinstance(manifest.get("trials"), dict) else {}
    distinct = trials.get("distinct_tasks")
    repetitions = trials.get("repetitions_per_task")
    total = trials.get("total_trials")
    if not all(_is_int(value) and value > 0 for value in (distinct, repetitions, total)):
        problems.append(f"{prefix}: manifest trials counts must be positive integers")
    else:
        for key, value in (
            ("distinct_tasks", distinct),
            ("repetitions_per_task", repetitions),
            ("total_trials", total),
        ):
            if summary.get(key) != value:
                problems.append(f"{prefix}: summary {key} must match manifest trials.{key}")
        conditions = summary.get("conditions")
        condition_factor = len(conditions) if isinstance(conditions, dict) and conditions else 1
        if total != distinct * repetitions * condition_factor:
            problems.append(
                f"{prefix}: total_trials {total} must equal distinct_tasks x repetitions_per_task x conditions "
                f"({distinct} x {repetitions} x {condition_factor})"
            )
        if results.get("total_trials") not in (None, total):
            problems.append(f"{prefix}: manifest results.total_trials must match trials.total_trials")

    completed = summary.get("completed_trials", summary.get("completed"))
    execution_errors = summary.get("execution_errors", 0)
    timeouts = summary.get("timeouts", 0)
    total_summary = summary.get("total_trials")
    if not _is_int(total_summary):
        problems.append(f"{prefix}: summary total_trials must be an integer")
    if not _is_int(completed):
        problems.append(f"{prefix}: summary completed/completed_trials must be an integer")
    if not _is_int(execution_errors):
        problems.append(f"{prefix}: summary execution_errors must be an integer")
    if not _is_int(timeouts):
        problems.append(f"{prefix}: summary timeouts must be an integer")
    if _is_int(total_summary) and _is_int(completed) and _is_int(execution_errors) and _is_int(timeouts):
        if completed + execution_errors + timeouts != total_summary:
            problems.append(
                f"{prefix}: completed + execution_errors + timeouts must equal total_trials"
            )
        if _is_int(total) and total_summary != total:
            problems.append(f"{prefix}: summary total_trials must match manifest trials.total_trials")
        if results.get("completed_trials") not in (None, completed):
            problems.append(f"{prefix}: manifest results.completed_trials must match summary")
        if results.get("timeouts") not in (None, timeouts):
            problems.append(f"{prefix}: manifest results.timeouts must match summary")
        if results.get("execution_errors") not in (None, execution_errors):
            problems.append(f"{prefix}: manifest results.execution_errors must match summary")

    cases = summary.get("cases")
    if cases is not None:
        if not isinstance(cases, list):
            problems.append(f"{prefix}: summary cases must be a list")
            cases = []
        elif _is_int(total) and len(cases) != total:
            problems.append(f"{prefix}: summary cases count {len(cases)} must equal total_trials {total}")
        if all(isinstance(case, dict) and _is_int(case.get("exit")) for case in cases):
            case_completed = sum(case["exit"] == 0 for case in cases)
            case_timeouts = sum(case["exit"] == 124 for case in cases)
            case_errors = len(cases) - case_completed - case_timeouts
            if _is_int(completed) and case_completed != completed:
                problems.append(f"{prefix}: per-case completed count does not match summary")
            if _is_int(timeouts) and case_timeouts != timeouts:
                problems.append(f"{prefix}: per-case timeout count does not match summary")
            if _is_int(execution_errors) and case_errors != execution_errors:
                problems.append(f"{prefix}: per-case execution error count does not match summary")
        if "cases_with_any_skill_selected" in summary:
            observed = sum(bool(case.get("selected_skills")) for case in cases if isinstance(case, dict))
            if observed != summary["cases_with_any_skill_selected"]:
                problems.append(f"{prefix}: cases_with_any_skill_selected does not match cases")
        if "expected_skill_loaded" in summary and all(
            isinstance(case, dict) and "expected_skill_loaded" in case for case in cases
        ):
            observed = sum(bool(case["expected_skill_loaded"]) for case in cases)
            if observed != summary["expected_skill_loaded"]:
                problems.append(f"{prefix}: expected_skill_loaded does not match cases")

    conditions = summary.get("conditions")
    if isinstance(conditions, dict):
        if all(isinstance(stats, dict) for stats in conditions.values()):
            runs = sum(stats.get("runs", 0) for stats in conditions.values() if _is_int(stats.get("runs")))
            comp = sum(stats.get("completed", 0) for stats in conditions.values() if _is_int(stats.get("completed")))
            touts = sum(stats.get("timeouts", 0) for stats in conditions.values() if _is_int(stats.get("timeouts")))
            if _is_int(total_summary) and runs != total_summary:
                problems.append(f"{prefix}: per-condition runs must sum to total_trials")
            if _is_int(completed) and comp != completed:
                problems.append(f"{prefix}: per-condition completed must sum to completed total")
            if _is_int(timeouts) and touts != timeouts:
                problems.append(f"{prefix}: per-condition timeouts must sum to timeout total")
            if isinstance(cases, list):
                for condition, stats in conditions.items():
                    matching = [case for case in cases if isinstance(case, dict) and case.get("condition") == condition]
                    if stats.get("runs") is not None and len(matching) != stats.get("runs"):
                        problems.append(f"{prefix}: condition '{condition}' runs do not match cases")
                    for key in (
                        "expected_skill_loaded",
                        "mentions_scope_authority",
                        "mentions_limitations",
                        "mentions_evidence_unknowns",
                        "headings_ge3",
                        "has_denominator",
                    ):
                        if key in stats and _is_int(stats[key]) and matching and all(
                            isinstance(case.get(key), bool) for case in matching
                        ):
                            observed = sum(case[key] for case in matching)
                            if observed != stats[key]:
                                problems.append(f"{prefix}: condition '{condition}' {key} does not match cases")

    metrics = summary.get("metrics")
    if metrics is not None:
        if not isinstance(metrics, dict):
            problems.append(f"{prefix}: summary metrics must be a mapping")
        else:
            for name, metric in metrics.items():
                problems.extend(_check_metric(name, metric, prefix))
            if "false_trigger_rate" in metrics and isinstance(summary.get("negative"), dict):
                metric = metrics["false_trigger_rate"]
                negative = summary["negative"]
                if metric.get("n") != negative.get("false_triggers") or metric.get("denominator") != negative.get("total"):
                    problems.append(f"{prefix}: false_trigger_rate does not match negative summary counts")
            if "near_miss_boundary_accuracy" in metrics and isinstance(summary.get("near_miss"), dict):
                metric = metrics["near_miss_boundary_accuracy"]
                near = summary["near_miss"]
                if metric.get("n") != near.get("boundary_correct") or metric.get("denominator") != near.get("total"):
                    problems.append(f"{prefix}: near_miss_boundary_accuracy does not match near_miss summary counts")
            if "ambiguous_clarified" in metrics and isinstance(summary.get("ambiguous"), dict):
                metric = metrics["ambiguous_clarified"]
                ambiguous = summary["ambiguous"]
                if metric.get("denominator") != ambiguous.get("total"):
                    problems.append(f"{prefix}: ambiguous_clarified denominator does not match ambiguous total")
                if metric.get("n") != ambiguous.get("clarified"):
                    problems.append(f"{prefix}: ambiguous_clarified numerator does not match ambiguous clarified count")

    if isinstance(cases, list) and "canonical" in summary and isinstance(summary["canonical"], dict):
        canonical = [case for case in cases if isinstance(case, dict) and case.get("kind") == "canonical"]
        if summary["canonical"].get("total") != len(canonical):
            problems.append(f"{prefix}: canonical total does not match cases")
        exact = sum(
            set(case.get("selected_skills", [])) == set(case.get("expected_skills", []))
            for case in canonical
        )
        if summary["canonical"].get("exact_set") != exact:
            problems.append(f"{prefix}: canonical exact_set does not match cases")
    if isinstance(cases, list) and "near_miss" in summary and isinstance(summary["near_miss"], dict):
        near_cases = [case for case in cases if isinstance(case, dict) and case.get("kind") == "near-miss"]
        if summary["near_miss"].get("total") != len(near_cases):
            problems.append(f"{prefix}: near_miss total does not match cases")
        boundary = sum(
            set(case.get("expected_skills", [])) <= set(case.get("selected_skills", []))
            and not (set(case.get("must_not_activate", [])) & set(case.get("selected_skills", [])))
            for case in near_cases
        )
        if summary["near_miss"].get("boundary_correct") != boundary:
            problems.append(f"{prefix}: near_miss boundary_correct does not match cases")
    if isinstance(cases, list) and "negative" in summary and isinstance(summary["negative"], dict):
        negatives = [case for case in cases if isinstance(case, dict) and case.get("kind") == "negative"]
        false_triggers = sum(bool(case.get("selected_skills")) for case in negatives)
        if summary["negative"].get("total") != len(negatives):
            problems.append(f"{prefix}: negative total does not match cases")
        if summary["negative"].get("false_triggers") != false_triggers:
            problems.append(f"{prefix}: negative false_triggers does not match cases")
    if isinstance(cases, list) and "multi_skill" in summary and isinstance(summary["multi_skill"], dict):
        multi = [case for case in cases if isinstance(case, dict) and case.get("kind") == "multi-skill"]
        exact = sum(
            set(case.get("selected_skills", [])) == set(case.get("expected_skills", []))
            for case in multi
        )
        if summary["multi_skill"].get("total") != len(multi):
            problems.append(f"{prefix}: multi_skill total does not match cases")
        if summary["multi_skill"].get("exact_set") != exact:
            problems.append(f"{prefix}: multi_skill exact_set does not match cases")

    if isinstance(cases, list) and "canary_cases" in summary:
        applicable = sum(
            isinstance(case, dict) and case.get("canary_check") != "not_applicable" for case in cases
        )
        passes = sum(isinstance(case, dict) and case.get("canary_check") == "PASS" for case in cases)
        hits = sum(len(case.get("canary_hits", [])) for case in cases if isinstance(case, dict))
        if summary["canary_cases"] != applicable:
            problems.append(f"{prefix}: canary_cases does not match cases")
        if summary.get("canary_passes") != passes:
            problems.append(f"{prefix}: canary_passes does not match cases")
        if summary.get("canary_hits") != hits:
            problems.append(f"{prefix}: canary_hits does not match cases")
    if isinstance(cases, list) and "self_reviewed_rubric_passes" in summary:
        passes = sum(
            isinstance(case, dict) and case.get("self_reviewed_rubric_outcome") == "PASS"
            for case in cases
        )
        if summary["self_reviewed_rubric_passes"] != passes:
            problems.append(f"{prefix}: self_reviewed_rubric_passes does not match cases")
    return problems


def validate_repository(root: Path = common.ROOT) -> list[str]:
    """Validate every published result bundle in root/evals/results."""
    root = root.resolve()
    protocol = load_protocol(root)
    results_dir = root / "evals" / "results"
    if not results_dir.is_dir():
        return ["evals/results directory is missing"]
    bundles = sorted(path for path in results_dir.iterdir() if path.is_dir())
    if not bundles:
        return ["no published result bundles found"]
    problems: list[str] = []
    for directory in bundles:
        problems.extend(validate_result_bundle(directory, protocol=protocol, root=root))
    return problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=common.ROOT, help="Repository root")
    args = parser.parse_args(argv)
    problems = validate_repository(args.root.resolve())
    for problem in problems:
        print(f"ERROR {problem}")
    print(f"evaluation result bundles: {len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
