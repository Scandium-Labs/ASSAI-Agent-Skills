# Fixture Taxonomy Audit — 2026-12-17

Status: **SELF_REVIEWED**. Maintainer self-audit; not an independent review,
runtime measurement, or evidence that any fixture passes behaviourally.

Scope: all 516 public fixtures under `skills/*/tests/*.yaml` across the
twenty-eight skills at repository release `v0.2.0`, skill version `0.1.0`,
status `experimental`.

## 1. Method

Fixtures were parsed from YAML and checked for:

- all required fields, non-empty prompts, attachments lists, expected
  behaviours, forbidden behaviours, judge modes, and expected skills;
- all eleven required categories and category minimums;
- required taxonomy and provenance metadata (`family`, `source`, `version`);
- coverage of the canonical, negative, near-miss, ambiguous, multi-skill,
  adversarial, and abstention families in every skill;
- catalogue-to-directory consistency and repository validation.

No fixture was edited to change its prompt or expected behaviours. Existing
verification at audit time:

| Check | Result |
| --- | --- |
| `tools/validate_skills.py --strict` | 0 errors, 0 warnings |
| `tools/sync_shared.py --check` | 0 problems |
| `tools/validate_examples.py` | 0 problems |
| `tools/validate_summary.py` | 0 problems |
| `tools/check_links.py` | 0 problems |
| `tools/scan_secrets.py` | 0 problems |
| `python3 -m pytest` | Passing |
| `skills-ref validate` × 28 | All valid |

## 2. Coverage

All 516 fixtures now carry `family`, `source: synthetic`, and `version: 1`.
The category-to-family mapping follows
[quality and validation section 4](../quality-and-validation.md#4-fixture-taxonomy-and-schema-extension).

Families by count:

| Family | Fixtures |
| --- | ---: |
| `canonical` | 146 |
| `negative` | 84 |
| `near-miss` | 28 |
| `ambiguous` | 28 |
| `multi-skill` | 28 |
| `adversarial` | 112 |
| `abstention` | 90 |
| **Total** | **516** |

Every one of the twenty-eight skills has at least one fixture in each required
family. The six original skills carry twenty fixtures each and the twenty-two
expansion skills carry eighteen each; all skills cover all eleven required
categories.

Required outcomes are explicit on every fixture: non-empty
`expected_behaviours`, `forbidden_behaviours`, `judge`, and `expected_skill`.
Every fixture currently uses `human_review_required` as its judge mode.

## 3. Findings

- **F-01: taxonomy metadata missing.** None of the 516 fixtures carried
  `family`, `source`, or `version`; the taxonomy was only implicit in the
  category. Added the metadata using the documented category mapping and made
  those three fields required in the validator.
- **F-02: family coverage was not enforced.** A skill could have all category
  counts yet omit a canonical, negative, near-miss, ambiguous, multi-skill,
  adversarial, or abstention fixture. The validator now enforces at least one
  fixture in each of those seven families.
- **F-03: audit and docs lagged.** README and tests README previously described
  the taxonomy as optional metadata. Updated the validation guide, decisions
  (D-034), and tests README to record the required fields and coverage rules.

## 4. Remaining Gaps

- `edge-case`, `failure-recovery`, and `regression` are supported family labels
  but no public fixture currently carries them. Add skill-specific regression
  cases when real failures are fixed; do not add generic filler fixtures solely
  to satisfy a count target.
- Fixtures remain structural definitions. None has automated behavioural
  pass/fail checks, and no reviewed routing or task-effectiveness result is
  recorded here.
- The audit is `SELF_REVIEWED` and cannot promote any skill.

## 5. Next Steps

- Add skill-specific regression fixtures after reviewed failures or user
  reports identify a stable defect.
- Add deterministic checks where a narrow objective assertion is possible;
  keep ambiguous quality claims with human review.
- Execute routing and behavioural evaluations through an external runner and
  publish only reviewed, labelled results.
