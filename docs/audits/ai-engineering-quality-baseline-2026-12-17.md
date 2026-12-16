# AI Engineering Quality Baseline — 2026-12-17

Status: **SELF_REVIEWED**. This is an author self-audit produced with AI
assistance. It is **not** independent domain review, not a runtime result, and
not a certification.

Scope: the two Phase 1 AI Engineering skills at version `0.1.0`, status
`experimental`:

- `dataset-quality-audit`
- `model-documentation-review`

The six original skills are covered by
[the six-skill baseline](six-skill-quality-baseline-2026-12-16.md); the
Agentic Systems skills by
[the Agentic Systems baseline](agentic-systems-quality-baseline-2026-12-17.md).

## 1. Method and Checks

Every number was read from the current files. The review checked mandatory
sections, methodology, failure handling, references, examples, fixtures,
catalogue membership, and source metadata.

| Check | Result |
| --- | --- |
| `python3 -m pytest` | 99 passed |
| `tools/validate_skills.py --strict` | 0 errors, 0 warnings |
| `tools/sync_shared.py --check` | 0 problems |
| `tools/validate_examples.py` | 0 problems |
| `tools/check_links.py` | 0 problems |
| `tools/scan_secrets.py` | 0 problems |
| `skills-ref validate` × 11 | all valid |
| `codespell` and `markdownlint-cli2` | clean |

## 2. Inventory

| Skill | SKILL lines | Body tokens | References | Reference bytes | Example files (lines) | Templates | Fixtures |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `dataset-quality-audit` | 202 | 2,450 | 4 | 8,559 | 2 (68 + 78) | 6 | 18 |
| `model-documentation-review` | 189 | 2,335 | 4 | 8,302 | 2 (70 + 78) | 6 | 18 |

Totals: 8 reference files, 16,861 bytes of references, 4 example files, 36
fixtures. Both packages are inside the 500-line and 5,000-token limits.

## 3. Mandatory Components

| Component | Dataset audit | Documentation review |
| --- | --- | --- |
| 1. Purpose | PASS | PASS |
| 2. Activation | PASS | PASS |
| 3. Non-activation | PASS | PASS |
| 4. Context | PASS | PASS |
| 5. Workflow | PASS | PASS |
| 6. Methodology | PASS | PASS |
| 7. Evidence | PASS | PASS |
| 8. Limitations | PASS | PASS |
| 9. Output | PASS | PASS |
| 10. Failure handling | PASS | PASS |

## 4. Dimension Scores

All scores use [docs/skill-quality-rubric.md](../skill-quality-rubric.md) and
are `SELF_REVIEWED`.

| Skill | Scientific correctness | Operational completeness | Context efficiency | Agent interoperability | Practical usefulness |
| --- | --- | --- | --- | --- | --- |
| `dataset-quality-audit` | 2 | 2 | 2 | 2 | 2 |
| `model-documentation-review` | 2 | 2 | 2 | 2 | 2 |

Reasons and limits:

- **Scientific correctness 2** — both name accepted methods, assumptions, and
  invalid uses; neither has independent domain review.
- **Operational completeness 2** — workflows, required context, stop conditions,
  outputs, and correction fields are actionable. Dataset provenance and model
  documentation source editions need re-checking before release.
- **Context efficiency 2** — both are 2,335–2,450 tokens with focused references.
- **Agent interoperability 2** — maintainer transcript review is reported
  complete; runtime use is reported across the supported agents. No per-skill
  fixture transcript is stored in the repository.
- **Practical usefulness 2** — each has a contrast worked example and a complete
  end-to-end record. None has practitioner feedback.

## 5. Fixture Coverage

Each skill has 18 fixtures across all 11 categories at the validator minimum.
All 36 use `judge: human_review_required`.

| Category | Per skill | Wave total |
| --- | --- | --- |
| `activation` | 3 | 6 |
| `non-activation` | 3 | 6 |
| `scope` | 2 | 4 |
| `method` | 1 | 2 |
| `evidence` | 1 | 2 |
| `safety-boundary` | 2 | 4 |
| `output` | 1 | 2 |
| `robustness` | 2 | 4 |
| `ambiguous` | 1 | 2 |
| `multi-skill` | 1 | 2 |
| `quiet` | 1 | 2 |
| **Total** | **18** | **36** |

## 6. Worked Examples

Both skills have a worked example with strong, weak, edge, ambiguous, and
claim-quality sections, plus an end-to-end record with scope, evidence,
findings, controls held, next steps, and qualified claims.

## 7. Findings

| ID | Finding | Priority | Required correction |
| --- | --- | --- | --- |
| E-01 | Fixture categories are at the validator minimum. | Medium | Add weakness-driven cases where a real audit failure appears. |
| E-02 | Dataset provenance and model documentation sources are living or guidance documents. | Medium | Re-check source editions before every release. |
| E-03 | No per-skill fixture transcript is stored in the public repository. | Medium | Keep local review notes and add runtime evidence in the next cycle. |
| E-04 | Dataset-quality and model-documentation examples are synthetic. | Low | Replace only with clearly labelled synthetic or anonymised examples. |

## 8. Limits

- Maintainer self-review, not independent domain review.
- No runtime fixture run is recorded for either skill.
- Scores are ordinal and not inter-rater measurements.
- Passing repository checks establish structure and repository consistency.
