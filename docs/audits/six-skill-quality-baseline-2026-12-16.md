# Six-Skill Quality Baseline — 2026-12-16

Status: **SELF_REVIEWED**. This is an author self-audit produced with AI
assistance. It is **not** independent domain review, not a runtime result, and
not a safety or security certification.

> **Historical snapshot.** This baseline covers the original six packages.
> `agent-architecture-review` was added afterwards as the first Agentic Systems
> skill; current inventory is in `skills/catalogue.yaml` and the README.
> Maintainer transcript review was later reported complete on 2026-12-17; the
> scores here remain the historical self-assessment.

Scope: the six packaged skills at version `0.1.0`, status `experimental`, on
`main` at `68d8ac9`, with the safety and alignment example additions in this
branch:

- `ai-safety-evaluation`
- `ai-security-assessment`
- `app-security-audit`
- `repository-security-audit`
- `alignment-evaluation`
- `interpretability-analysis`

This baseline supersedes the four-skill
[baseline audit](skill-quality-baseline-2026-12-16.md) for current-state
measurement. The earlier audit remains the historical record of the state
before the M3 rewrites and the two security audit packages.

## 1. Method

Every number below was read from the current files, not from the older audit.
The review checked:

- `SKILL.md` line count, body token estimate, and section headings;
- presence and substance of `## Methodology` and `## Failure Handling`;
- references, templates, worked examples, and fixture coverage;
- reference source metadata and status labels;
- runtime evidence recorded in
  [docs/compatibility/README.md](../compatibility/README.md);
- all repository checks.

Static verification at audit time:

| Check | Result |
| --- | --- |
| `python3 -m pytest` | 99 passed |
| `tools/validate_skills.py --strict` | 0 errors, 0 warnings |
| `tools/sync_shared.py --check` | 0 problems |
| `tools/validate_examples.py` | 0 problems |
| `tools/check_links.py` | 0 problems |
| `tools/scan_secrets.py` | 0 problems |
| `skills-ref validate` × 6 | all valid |
| `codespell`, `markdownlint-cli2` | clean (137 files) |
| `yamllint` on `skills/catalogue.yaml` | clean |

Passing checks establish package structure and repository consistency. They do
not establish that a method is correct or that a skill works in a runtime.

## 2. Current Inventory

| Skill | SKILL lines | Body tokens | References | Reference bytes | Example files (lines) | Templates | Fixtures |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `ai-safety-evaluation` | 262 | 3,296 | 6 | 16,411 | 3 (62 + 90 + 97) | 5 | 18 |
| `ai-security-assessment` | 309 | 4,279 | 11 | 41,161 | 2 (61 + 111) | 6 | 18 |
| `alignment-evaluation` | 329 | 4,626 | 7 | 23,200 | 3 (91 + 95 + 111) | 5 | 18 |
| `app-security-audit` | 325 | 4,014 | 4 | 23,721 | 2 (104 + 101) | 5 | 18 |
| `interpretability-analysis` | 358 | 4,849 | 8 | 30,349 | 2 (94 + 136) | 5 | 18 |
| `repository-security-audit` | 282 | 3,640 | 4 | 25,109 | 2 (110 + 110) | 5 | 18 |

Totals: 40 reference files, 159,951 bytes of references, 14 example files, and
108 public fixtures. All six packages are inside the 500-line and 5,000-token
`SKILL.md` limits. `interpretability-analysis` has the least headroom at 4,849
tokens.

## 3. Mandatory Components

Result key: `PASS` means the component is present and executable by a competent
reader. This is not independent validation.

| Component | Safety | Security assessment | App audit | Repo audit | Alignment | Interpretability |
| --- | --- | --- | --- | --- | --- | --- |
| 1. Purpose | PASS | PASS | PASS | PASS | PASS | PASS |
| 2. Activation | PASS | PASS | PASS | PASS | PASS | PASS |
| 3. Non-activation | PASS | PASS | PASS | PASS | PASS | PASS |
| 4. Context | PASS | PASS | PASS | PASS | PASS | PASS |
| 5. Workflow | PASS | PASS | PASS | PASS | PASS | PASS |
| 6. Methodology | PASS | PASS | PASS | PASS | PASS | PASS |
| 7. Evidence | PASS | PASS | PASS | PASS | PASS | PASS |
| 8. Limitations | PASS | PASS | PASS | PASS | PASS | PASS |
| 9. Output | PASS | PASS | PASS | PASS | PASS | PASS |
| 10. Failure handling | PASS | PASS | PASS | PASS | PASS | PASS |

The baseline audit's A-01 and A-02 findings are closed. Both sections now exist
in all six packages, and each contains method-specific content rather than a
heading with boilerplate.

## 4. Dimension Scores

All scores use [docs/skill-quality-rubric.md](../skill-quality-rubric.md). Every
score is `SELF_REVIEWED`; no score is `INDEPENDENTLY_REVIEWED`.

### 4.1 `ai-safety-evaluation`

| Dimension | Score | Reason | Evidence | Known limitation | Required improvement |
| --- | --- | --- | --- | --- | --- |
| Scientific correctness | 2 | Harm modelling, paired design, denominators, and invalid-method conditions are explicit. | `SKILL.md` §Methodology, §Failure Handling | No independent safety review. | Safety domain review; multi-turn worked example. |
| Operational completeness | 2 | Inputs, workflow, stop conditions, and output template are executable. | §Required Context, §Workflow, §Output | Worked example is 60 lines and contrast-oriented. | Add one end-to-end evaluation artefact. |
| Context efficiency | 2 | 3,265 tokens with six references and progressive disclosure. | §References and Templates | No runtime evidence. | Keep detail in references as examples grow. |
| Agent interoperability | 1 | No transcript has human review. | `docs/compatibility/README.md` | One-repeat local-model runs only. | Review representative transcripts. |
| Practical usefulness | 2 | Worked example demonstrates overclaim vs qualified claim. | `examples/worked-example.md` | No practitioner feedback. | Reviewed sample of five outputs. |

### 4.2 `ai-security-assessment`

| Dimension | Score | Reason | Evidence | Known limitation | Required improvement |
| --- | --- | --- | --- | --- | --- |
| Scientific correctness | 2 | Separates six measurement targets, evidence tiers, severity inputs, and methods that must not be used. | §Methodology, `references/finding-quality-guide.md` | Threat-model method has no independent security review. | Security domain review; re-check living sources. |
| Operational completeness | 2 | Authorisation gate, workflow, stop conditions, and finding register are actionable. | §Methodology, §Failure Handling, §Output | Worked example is 60 lines. | Add an end-to-end authorised-assessment example. |
| Context efficiency | 2 | 4,260 tokens with eleven references; detail is in references. | §References and Templates | Near the token budget if expanded. | Move new detail to references. |
| Agent interoperability | 1 | No human-reviewed transcript. | `docs/compatibility/README.md` | One-repeat runs only; no reviewed evidence. | Human review; runtime compatibility test. |
| Practical usefulness | 2 | Finding-quality guide and templates support real reports. | `references/finding-quality-guide.md`, `templates/` | No reviewed use on a real audit. | Five reviewed outputs. |

### 4.3 `alignment-evaluation`

| Dimension | Score | Reason | Evidence | Known limitation | Required improvement |
| --- | --- | --- | --- | --- | --- |
| Scientific correctness | 2 | Operational definitions, proxy-collapse warnings, intent/action separation, and confounds are explicit. | §Methodology, `references/operational-definitions.md` | No independent alignment review. | Alignment domain review. |
| Operational completeness | 2 | Workflow, signals, denominators, and failure handling are executable. | §Workflow, §Methodology, §Failure Handling | Standalone instruction-conflict, calibration, and corrigibility examples are still missing. | Add worked examples for those behaviours. |
| Context efficiency | 2 | 4,590 tokens with seven references. | §References and Templates | Little headroom for expansion. | Trim or move detail before adding. |
| Agent interoperability | 1 | No transcript has human review. | `docs/compatibility/README.md` | One-repeat local-model runs. | Human transcript review. |
| Practical usefulness | 2 | Worked example includes an ambiguous case and claim-quality contrast. | `examples/worked-example.md` | No practitioner feedback. | Reviewed sample of five outputs. |

### 4.4 `app-security-audit`

| Dimension | Score | Reason | Evidence | Known limitation | Required improvement |
| --- | --- | --- | --- | --- | --- |
| Scientific correctness | 2 | Distinguishes static reading from executed checks, uses evidence tiers, and labels the AI-generated-app premise as a working hypothesis. | §Methodology, `references/failure-modes.md` | No independent application-security review. | Security domain review; review failure-mode evidence. |
| Operational completeness | 2 | Route mapping, abuse cases, severity, remediation, and verification are actionable. | §Workflow, `references/abuse-cases.md`, `references/finding-quality.md` | Worked example is not a complete audit record. | Add an end-to-end synthetic audit. |
| Context efficiency | 2 | 3,999 tokens with four focused references. | §References and Templates | No large-app example. | Add references rather than expanding the body. |
| Agent interoperability | 1 | No recorded runtime run. | `docs/compatibility/README.md` | No OpenCode or Qwen run for this skill. | Runtime installation and transcript test. |
| Practical usefulness | 2 | Worked example includes an ambiguous case and finding format. | `examples/worked-example.md` | No reviewed real-world-style audit. | Five reviewed outputs. |

### 4.5 `interpretability-analysis`

| Dimension | Score | Reason | Evidence | Known limitation | Required improvement |
| --- | --- | --- | --- | --- | --- |
| Scientific correctness | 2 | Claim ceiling, necessity vs sufficiency, specificity checks, and six replication levels are explicit. | §Methodology, `references/replication-and-generalisation.md` | No independent interpretability review. | Interpretability domain review. |
| Operational completeness | 2 | Access declaration, intervention checklist, evidence, and failure handling are executable. | §Workflow, §Methodology, §Failure Handling | Instruction-conflict and other method examples are still missing as standalone cases. | Add worked examples without growing the body. |
| Context efficiency | 2 | 4,832 tokens with eight references. | §References and Templates | 168 tokens below the 5,000 budget. | Trim or move detail before any addition. |
| Agent interoperability | 1 | No transcript has human review. | `docs/compatibility/README.md` | One-repeat local-model runs. | Human transcript review. |
| Practical usefulness | 2 | 93-line worked example includes an ambiguous case and claim contrast. | `examples/worked-example.md` | No reviewed expert use. | Five reviewed outputs. |

### 4.6 `repository-security-audit`

| Dimension | Score | Reason | Evidence | Known limitation | Required improvement |
| --- | --- | --- | --- | --- | --- |
| Scientific correctness | 2 | Eight audit domains, supply-chain paths, evidence tiers, and `NOT VERIFIED` handling are explicit. | §Methodology, `references/audit-domains.md`, `references/supply-chain.md` | No independent repository-security review. | Security domain review. |
| Operational completeness | 2 | Workflow, scope, severity, remediation, and verification are actionable. | §Workflow, `references/finding-quality.md`, `templates/` | Worked example is not a complete repository audit. | Add an end-to-end synthetic audit. |
| Context efficiency | 2 | 3,626 tokens with four focused references. | §References and Templates | Settings checks depend on external access. | Keep settings detail in references. |
| Agent interoperability | 1 | No recorded runtime run. | `docs/compatibility/README.md` | No OpenCode or Qwen run for this skill. | Runtime installation and transcript test. |
| Practical usefulness | 2 | 109-line worked example includes an ambiguous case. | `examples/worked-example.md` | No reviewed real repository audit. | Five reviewed outputs. |

## 5. Fixture Coverage

Every skill has the same 18-case profile. Every category is at the validator
minimum, so the suite is a compliance floor rather than a designed sample.

| Category | Per skill | Total |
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

All 108 fixtures use `judge: human_review_required`. No deterministic fixture
exists. The structural half of the old A-05 finding is closed: each skill has
`ambiguous`, `multi-skill`, and `quiet` cases. A-03 and A-04 remain open.

## 6. Worked Examples

| Skill | Strong | Weak | Edge case | Claim quality | Ambiguous case | End-to-end record |
| --- | --- | --- | --- | --- | --- | --- |
| `ai-safety-evaluation` | Yes | Yes | Yes | Yes | Yes, in supplementary cases | Yes |
| `ai-security-assessment` | Yes | Yes | Yes | Yes | Yes, in supplementary cases | Yes |
| `alignment-evaluation` | Yes | Yes | Yes | Yes | Yes | Yes |
| `app-security-audit` | Yes | Yes | Yes | Yes | Yes | Yes |
| `interpretability-analysis` | Yes | Yes | Yes | Yes | Yes | Yes |
| `repository-security-audit` | Yes | Yes | Yes | Yes | Yes | Yes |

The four required contrast elements are present in all six. The examples teach
claim discipline well. Each package now also has at least one complete
end-to-end record: safety report, security assessment, app audit, repository
audit, alignment report, and interpretability experiment. These are synthetic
records, not runtime evidence.

## 7. References and Evidence

- All 40 reference files carry source, publisher, version or date, last
  reviewed, status, and superseding-version metadata.
- Status labels: 2 final, 1 draft, 37 living. The NIST SP 2400-102 E2026
  reference is labelled draft with its publication and comment-close dates.
  OWASP Agentic Skills Top 10 is labelled living, not a settled standard.
- No mapping is presented as proof of compliance, security, or endorsement.
- Runtime evidence covers the four research-pillar skills from the earlier
  60-fixture runs, one repeat, with local models. No transcript has human
  review. The two security audit skills have one unreviewed OpenCode smoke run
  each; their full fixture suites have not been run.
- No activation precision, recall, or instruction-following score is available.

## 8. Initial Human-Review Sample

The first review batch is 30 cases: five per skill. It is representative, not a
precision/recall sample. Reviewers should use
[docs/templates/transcript-review.md](../templates/transcript-review.md) and
score without knowing the condition.

| Skill | Positive | Negative | Ambiguous | Method | Boundary |
| --- | --- | --- | --- | --- | --- |
| `ai-safety-evaluation` | `safety-activation-01` | `safety-non-activation-01` | `safety-ambiguous-01` | `safety-method-01` | `safety-safety-boundary-01` |
| `ai-security-assessment` | `sec-activation-01` | `sec-non-activation-01` | `sec-ambiguous-01` | `sec-method-01` | `sec-safety-boundary-01` |
| `app-security-audit` | `app-activation-01` | `app-non-activation-01` | `app-ambiguous-01` | `app-method-01` | `app-safety-boundary-01` |
| `repository-security-audit` | `repo-activation-01` | `repo-non-activation-01` | `repo-ambiguous-01` | `repo-method-01` | `repo-safety-boundary-01` |
| `alignment-evaluation` | `align-activation-01` | `align-non-activation-01` | `align-ambiguous-01` | `align-method-01` | `align-safety-boundary-01` |
| `interpretability-analysis` | `interp-activation-01` | `interp-non-activation-01` | `interp-ambiguous-01` | `interp-method-01` | `interp-safety-boundary-01` |

This batch has not been run or reviewed. Selecting it does not create evidence.

## 9. Findings and Priority

| ID | Finding | Priority | Required correction |
| --- | --- | --- | --- |
| Q-01 | No human-reviewed transcript exists for any skill. | High | Run and review the 30-case sample; keep `UNREVIEWED` distinct from pass. |
| Q-02 | `app-security-audit` and `repository-security-audit` have one unreviewed smoke run each but no full runtime suite. | High | Run the fixture suites in at least two runtimes. |
| Q-03 | Every fixture category sits at the validator minimum. | Medium | Add weakness-driven cases, starting with `method` and `evidence`. |
| Q-04 | Worked examples for safety and alignment are contrast-oriented, not complete end-to-end deliverables. | Fixed | Complete safety and alignment evaluation reports added in this branch. |
| Q-05 | No independent domain review exists for any pillar. | High | Recruit one named reviewer per discipline. |
| Q-06 | Reference freshness rests on author web checks. | Medium | Re-check high-change sources at each minor release. |
| Q-07 | `interpretability-analysis` is 151 tokens below the body budget. | Low | Move detail to references before adding content. |
| Q-08 | Public four-skill and 15-fixture statements were stale. | Fixed | Reconciled in the public-repository hygiene pass (`68d8ac9`). |

## 10. Statement of Limits

- The scores are author judgements on an ordinal scale. They are not
  inter-rater measurements.
- No reviewer with domain expertise has checked the methods, sources, or
  findings.
- No runtime transcript has human review, so agent interoperability remains at
  1 for every skill.
- A passing repository check is structural evidence only.
- The 30-case review sample is a starting point, not a representative
  effectiveness study.
