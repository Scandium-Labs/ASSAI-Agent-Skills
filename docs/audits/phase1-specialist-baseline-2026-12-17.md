# Phase 1 Specialist Baseline — 2026-12-17

Status: **SELF_REVIEWED**. This is an author self-audit produced with AI
assistance. It is **not** independent domain review, not a runtime result, and
not a certification.

Scope: `injection-hardening` and `sycophancy-calibration` at version `0.1.0`,
status `experimental`.

## 1. Checks

| Check | Result |
| --- | --- |
| `python3 -m pytest` | 99 passed |
| `tools/validate_skills.py --strict` | 0 errors, 0 warnings |
| `tools/sync_shared.py --check` | 0 problems |
| `tools/validate_examples.py` | 0 problems |
| `tools/check_links.py` | 0 problems |
| `tools/scan_secrets.py` | 0 problems |
| `skills-ref validate` × 13 | all valid |
| `codespell` and `markdownlint-cli2` | clean |

## 2. Inventory

| Skill | SKILL lines | Body tokens | References | Reference bytes | Example files (lines) | Templates | Fixtures |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `injection-hardening` | 187 | 2,289 | 3 | 6,063 | 1 (80) | 6 | 18 |
| `sycophancy-calibration` | 172 | 2,046 | 3 | 5,360 | 1 (81) | 6 | 18 |

Totals: 6 reference files, 11,423 bytes of references, 2 example files, 36
fixtures.

## 3. Components and Scores

All ten mandatory components are present and executable in both skills. All
five rubric dimensions score `2` under `SELF_REVIEWED`; there is no independent
domain review and no per-skill fixture runtime run.

## 4. Fixture Coverage

Both skills use 18 fixtures across all 11 categories at the validator minimum.
All 36 use `judge: human_review_required`.

## 5. Findings

| ID | Finding | Priority | Required correction |
| --- | --- | --- | --- |
| P-01 | Fixture categories are at the validator minimum. | Medium | Add weakness-driven cases when failures appear. |
| P-02 | Freshness depends on living OWASP/NIST and calibration guidance. | Medium | Re-check source editions before release. |
| P-03 | Examples are synthetic. | Low | Keep synthetic labels; add anonymised examples only with permission. |
| P-04 | No per-skill runtime fixture transcript is stored in the repository. | Medium | Add runtime evidence in the next cycle. |
