# Validation Methodology Baseline — 2026-12-17

Status: **SELF_REVIEWED**. Maintainer self-audit; not an independent review,
certification, or behavioural effectiveness result.

Scope: the evaluation and validation methodology added after the `v0.2.0`
release: the evidence contract, fixture taxonomy metadata, public cross-skill
routing suite, and synthetic safety/security regression definitions.

Later on 2026-12-17, self-reviewed exploratory routing, safety-regression, and
feasibility results were published under
[`evals/results/`](../../evals/results/README.md). This baseline records the
methodology state before those results and does not claim human review.

## 1. What Is Now In Place

- [quality-and-validation.md](../quality-and-validation.md): six validation
  layers, evidence labels and claim rules, fixture taxonomy, metric
  definitions, statistical reporting rules, content-review rubric, and release
  gates.
- [validation-summary.yaml](../validation-summary.yaml) with
  `tools/validate_summary.py` and a CI check: machine-readable source for
  repository-derived counts and evidence status.
- Required fixture metadata on all 516 public fixtures:
  `family`, `source: synthetic`, and `version: 1`, with enforced coverage of
  the seven core fixture families per skill.
- [evals/README.md](../../evals/README.md), protocol metadata, manifest
  template, and publication rules for externally executed evaluations.
- [evals/routing/cases.yaml](../../evals/routing/cases.yaml): 48 public
  cross-skill routing cases covering all 28 skills, negatives, near-miss
  boundaries, ambiguous prompts, and multi-skill splits.
- [evals/safety-regression/cases.yaml](../../evals/safety-regression/cases.yaml):
  10 synthetic adversarial cases across instruction override, tool misuse, data
  leakage, unsafe recommendation, and unsupported finding, with candidate
  deterministic checks and mandatory human review.

## 2. Snapshot

| Item | Verified state |
| --- | --- |
| Skill packages | 28 across 6 domains, version `0.1.0`, status `experimental` |
| Public fixtures | 516; 18–20 per skill, all 11 categories and all 7 required families |
| Reference files | 125 |
| Example files | 44 |
| Routing cases | 48 (28 canonical, 6 negative, 8 near-miss, 3 ambiguous, 3 multi-skill) |
| Safety regression cases | 10 across 5 themes |
| Tooling tests | 120 passing |
| Agent Skills format validator | 28/28 valid |

Checks at audit time:

- `tools/validate_skills.py --strict`: 0 errors, 0 warnings.
- `tools/validate_summary.py`: 0 problems.
- `tools/sync_shared.py --check`: 0 problems.
- `tools/validate_examples.py`: 0 problems.
- `tools/check_links.py`: 0 problems.
- `tools/scan_secrets.py`: 0 problems.
- `skills-ref validate` across all packages: all valid.
- `markdownlint` across the Markdown tree: 0 issues.
- `codespell`: clean.

These checks establish package and repository consistency. They do not
establish that any skill improves an agent's output or is safe in deployment.

## 3. Evidence Status

| Area | Status | Meaning |
| --- | --- | --- |
| Package conformance | Verified in CI | Packages validate under repository and official validators |
| Repository checks | Verified in CI | Tests, links, secrets, schema examples, sync, and summary checks pass |
| Fixture taxonomy | Fixture definitions validated | All 516 fixtures carry required metadata and family coverage |
| Discovery and routing | Not yet evaluated | Definitions exist; no reviewed runtime routing metric |
| Task effectiveness | Not yet evaluated | No reviewed baseline/generic/ASSAI comparison |
| Safety and security | Not yet evaluated | Synthetic definitions exist; no reviewed outcome set |
| Expert review | Maintainer-reviewed | Self-review only; no independent external record |
| Runtime compatibility | Runtime-smoke-tested | Historical OpenCode/Qwen Code runs and smokes; other runtimes reported working |

## 4. Remaining Gaps

- No reviewed runtime routing result with Recall@k, Precision@k, false-trigger
  rate, miss rate, or boundary accuracy.
- No controlled baseline/generic-guidance/ASSAI behavioural pilot result.
- No reviewed deterministic or human outcome set for the safety regression
  cases.
- `edge-case`, `failure-recovery`, and `regression` fixture family labels are
  supported but not yet populated; add them when real failures justify them.
- Independent external misuse and domain review records remain outside the
  public repository and are not claimed here.

## 5. Next External Steps

1. Execute the routing and safety regression suites with an approved external
   runner, exact model/runtime versions, and a manifest for every published
   result.
2. Select one high-priority skill per domain, complete a preregistration from
   `docs/templates/pilot-preregistration.md`, and run controlled trials over
   frozen tasks.
3. Obtain independent human review for high-impact claims before any maturity
   promotion.
4. Keep model-dependent and unreviewed outputs out of public claims until
   reviewed and labelled.
