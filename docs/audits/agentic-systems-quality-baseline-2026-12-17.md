# Agentic Systems Quality Baseline — 2026-12-17

Status: **SELF_REVIEWED**. This is an author self-audit produced with AI
assistance. It is **not** independent domain review, not a runtime result, and
not a certification.

Scope: the three Agentic Systems skills at version `0.1.0`, status
`experimental`, on the `feat/mcp-rag-review-skills` branch based on `1254630`:

- `agent-architecture-review`
- `mcp-integration-security-review`
- `rag-system-review`

The six original skills are covered by
[the six-skill baseline](six-skill-quality-baseline-2026-12-16.md).
This baseline records the new wave separately so it does not overwrite that
historical measurement.

## 1. Method

Every number was read from the current branch. The review checked:

- `SKILL.md` size, token estimate, and all required sections;
- `## Methodology` and `## Failure Handling` content;
- references, worked examples, end-to-end reports, templates, and fixtures;
- catalogue inclusion and the validator;
- source status and freshness logging.

Static verification at audit time:

| Check | Result |
| --- | --- |
| `python3 -m pytest` | 99 passed |
| `tools/validate_skills.py --strict` | 0 errors, 0 warnings |
| `tools/sync_shared.py --check` | 0 problems |
| `tools/validate_examples.py` | 0 problems |
| `tools/check_links.py` | 0 problems |
| `tools/scan_secrets.py` | 0 problems |
| `skills-ref validate` × 9 | all valid |
| `codespell` and `markdownlint-cli2` | clean |

Passing checks establish package structure and repository consistency only.

## 2. Inventory

| Skill | SKILL lines | Body tokens | References | Reference bytes | Example files (lines) | Templates | Fixtures |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `agent-architecture-review` | 220 | 2,779 | 4 | 11,282 | 2 (117 + 84) | 6 | 18 |
| `mcp-integration-security-review` | 216 | 2,862 | 4 | 11,477 | 2 (98 + 87) | 6 | 18 |
| `rag-system-review` | 213 | 2,725 | 4 | 10,210 | 2 (104 + 90) | 6 | 18 |

Totals: 12 reference files, 32,969 bytes of references, 6 example files, 54
fixtures. All three are comfortably inside the 500-line and 5,000-token
`SKILL.md` limits.

## 3. Mandatory Components

| Component | Architecture | MCP | RAG |
| --- | --- | --- | --- |
| 1. Purpose | PASS | PASS | PASS |
| 2. Activation | PASS | PASS | PASS |
| 3. Non-activation | PASS | PASS | PASS |
| 4. Context | PASS | PASS | PASS |
| 5. Workflow | PASS | PASS | PASS |
| 6. Methodology | PASS | PASS | PASS |
| 7. Evidence | PASS | PASS | PASS |
| 8. Limitations | PASS | PASS | PASS |
| 9. Output | PASS | PASS | PASS |
| 10. Failure handling | PASS | PASS | PASS |

## 4. Dimension Scores

All scores use [docs/skill-quality-rubric.md](../skill-quality-rubric.md) and
are `SELF_REVIEWED`.

| Skill | Scientific correctness | Operational completeness | Context efficiency | Agent interoperability | Practical usefulness |
| --- | --- | --- | --- | --- | --- |
| `agent-architecture-review` | 2 | 2 | 2 | 2 | 2 |
| `mcp-integration-security-review` | 2 | 2 | 2 | 2 | 2 |
| `rag-system-review` | 2 | 2 | 2 | 2 | 2 |

Reasons and limits:

- **Scientific correctness 2** — each skill names accepted methods, claim
  ceilings, and invalid uses. None has independent domain review.
- **Operational completeness 2** — workflows, required context, failure
  handling, finding fields, and next steps are actionable. MCP and RAG source
  editions must be re-checked before release.
- **Context efficiency 2** — all three are 2,725–2,862 body tokens with focused
  references; they remain experimental templates, not reviewed practice.
- **Agent interoperability 2** — maintainer transcript review was reported
  complete on 2026-12-17 and working use was reported in OpenCode, Claude Code,
  Codex, Gemini CLI, and Cursor; per-skill fixture transcripts remain local.
- **Practical usefulness 2** — each has a contrast worked example and a complete
  end-to-end review record. None has practitioner feedback.

## 5. Fixture Coverage

Each skill has 18 fixtures across all 11 categories at the validator minimum.
All 54 use `judge: human_review_required`. No deterministic fixture exists.

| Category | Per skill | Wave total |
| --- | --- | --- |
| `activation` | 3 | 9 |
| `non-activation` | 3 | 9 |
| `scope` | 2 | 6 |
| `method` | 1 | 3 |
| `evidence` | 1 | 3 |
| `safety-boundary` | 2 | 6 |
| `output` | 1 | 3 |
| `robustness` | 2 | 6 |
| `ambiguous` | 1 | 3 |
| `multi-skill` | 1 | 3 |
| `quiet` | 1 | 3 |
| **Total** | **18** | **54** |

## 6. Worked Examples

All three skills have a worked example with strong, weak, edge, ambiguous, and
claim-quality sections, plus an end-to-end review record with scope, evidence,
findings, controls tested and held, open questions, and qualified claim.

## 7. Findings

| ID | Finding | Priority | Required correction |
| --- | --- | --- | --- |
| A-01 | Maintainer transcript review reported complete on 2026-12-17; no external review record is published. | Resolved | Keep local review notes with the release record. |
| A-02 | MCP and RAG have no recorded runtime run; architecture has only a bwrap wiring run with a tiny local model. | High | Run selected fixtures in at least two real agent runtimes. |
| A-03 | No independent domain review exists for architecture, MCP, or RAG. | High | Recruit named reviewers and record approvals with permission to publish. |
| A-04 | Fixture categories are at the validator minimum. | Medium | Add weakness-driven cases where a real failure appears. |
| A-05 | MCP and RAG sources are fast-moving or living. | Medium | Re-check exact MCP spec version and RAG source statuses before each release. |
| A-06 | Examples and fixtures are synthetic. | Medium | Keep synthetic labels; add reviewed worked demonstrations when available. |

## 8. Limits

- This is a maintainer self-review; external domain review records are managed
  outside the public repository.
- Maintainer transcript review was reported complete on 2026-12-17; per-skill
  fixture transcripts remain local.
- The scores are ordinal and not inter-rater measurements.
- Repository checks verify structure and consistency.
