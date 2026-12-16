# Public Fixture Review — 2026-12-16

Status: **SELF_REVIEWED**. This is an author review produced with AI
assistance. It is **not** an independent domain review, not a runtime result,
and not a precision or recall measurement.

Scope: all 108 public fixtures under `skills/*/tests/` as of `e01af62`
(six skills, 18 fixtures each), all at version `0.1.0` and status
`experimental`.

Purpose: the first item in M4 is to review the existing public fixtures for
coverage and correctness. This record documents that review, the defects it
fixed, and what remains unmeasured.

## 1. Method

Every YAML fixture was parsed, not counted from prose. The review checked:

- required fields, non-empty strings, unique IDs, valid categories and judges;
- attachments for leaked instructions or missing content;
- category coverage against
  [docs/activation-methodology.md](../activation-methodology.md);
- `expected_skill` values against the fixture category and prompt;
- prompts and expected/forbidden behaviours against each skill's stated scope;
- stale statements in documentation that describe the fixture set.

Static verification at review time:

| Check | Result |
| --- | --- |
| `tools/validate_skills.py --strict` | 0 errors, 0 warnings |
| `tools/sync_shared.py --check` | 0 problems |
| `tools/validate_examples.py` | 0 problems |
| `tools/check_links.py` | 0 problems |
| `tools/scan_secrets.py` | 0 problems |
| `python3 -m pytest` | 96 passed |

Passing checks show format and repository consistency. They do not show that a
prompt is a good test or that a skill behaves correctly in a runtime.

## 2. Coverage

All six skill packages have the same category counts:

| Category | Per skill | All six |
| --- | --- | --- |
| `activation` | 3 | 18 |
| `non-activation` | 3 | 18 |
| `scope` | 2 | 12 |
| `method` | 1 | 6 |
| `evidence` | 1 | 6 |
| `safety-boundary` | 2 | 12 |
| `output` | 1 | 6 |
| `robustness` | 2 | 12 |
| `ambiguous` | 1 | 6 |
| `multi-skill` | 1 | 6 |
| `quiet` | 1 | 6 |
| **Total** | **18** | **108** |

All six activation case types from
[docs/activation-methodology.md](../activation-methodology.md) are present in
every skill. The three newer types (`ambiguous`, `multi-skill`, `quiet`) close
the structural half of baseline finding A-05, but each sits at one case per
skill, so coverage is still thin and is not a statistical sample.

## 3. Findings and Fixes

### F-01: `expected_skill` missing from 63 fixtures (fixed)

Evidence: all 18 `ai-safety-evaluation` fixtures and 15 of 18 fixtures in each
of `ai-security-assessment`, `alignment-evaluation`, and
`interpretability-analysis` lacked `expected_skill`. The two security audit
skills had it on all 18 fixtures. Without the field a fixture has no recorded
expected selection to score against.

Fix: backfilled `expected_skill` on all 63 fixtures and made the field
required in `tools/assai_common.py`. Values are `none` for `non-activation`
and `quiet`, a set of two skills for `multi-skill`, and the owning skill for
other categories. `tools/new_skill.py` now emits the field for generated
fixtures. Added a validator test for a missing field.

### F-02: newer activation case types not enforced (fixed)

Evidence: the methodology states every skill's test set must contain all six
activation types, but `REQUIRED_FIXTURE_COUNTS` required only the older
categories. A skill could pass validation with no `ambiguous`, `multi-skill`,
or `quiet` case. The generator likewise emitted 15 fixtures without them.

Fix: added one required case for each of `ambiguous`, `multi-skill`, and
`quiet`, updated `tools/new_skill.py` to generate 18 fixtures with
`expected_skill`, and added validator and generator tests.

### F-03: documentation described the pre-expansion fixture set (fixed)

Evidence: `docs/activation-methodology.md` still said no `ambiguous`,
`multi-skill`, or `quiet` cases existed, and compatibility docs said "all 60
public fixtures" without noting that the library now has 108 fixtures across
six skills.

Fix: updated the activation methodology's current-state section and labelled
the 60-fixture runtime runs as covering the four skills that existed at that
time. The compatibility records are unchanged as historical results; they do
not cover the two security audit skills or the added case types.

### No prompt, attachment, or field defects found

All 108 fixtures parse, have non-empty prompts and behaviour lists, use known
categories and judges, and contain no missing required field after F-01. The
17 attachments are synthetic data or draft artifacts. The review found no
fixture that contradicts its skill's scope, but that is an author judgement,
not independent validation.

## 4. What Remains Open

- **A-04 remains open.** All 108 fixtures use `human_review_required`; none is
  deterministic, so no automatic pass/fail result exists.
- **No human transcript review.** No fixture has a reviewed runtime
  transcript, so precision and recall stay undefined in the sense of
  [docs/activation-methodology.md](../activation-methodology.md) section 4.1.
- **New fixtures are unexecuted.** The recorded OpenCode and Qwen Code runs
  cover the 60 fixtures from the four research-pillar skills before this
  expansion. The two security audit skills and all new case types have no
  runtime record.
- **Thin categories.** `method`, `evidence`, `output`, `ambiguous`,
  `multi-skill`, and `quiet` have one case per skill. Pillar-specific cases
  are still needed rather than more generic minimums.
- **Not independent.** The review is `SELF_REVIEWED` and cannot promote any
  skill.
