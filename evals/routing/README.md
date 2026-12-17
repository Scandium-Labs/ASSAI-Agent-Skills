# Routing Evaluation Cases

[`cases.yaml`](cases.yaml) defines 48 public cross-skill routing cases. A
24-of-48 stratified runtime subset has been executed and is published as
**SELF_REVIEWED, AI-assisted exploratory** evidence: 17/24 runs completed and
7/24 timed out at 75 seconds. No human-reviewed routing result is available,
and semantic instruction-following and task quality were not evaluated by this
routing run.

## Case Kinds

| Kind | Purpose | Scoring |
| --- | --- | --- |
| `canonical` | One clear prompt for each of the 28 skills | Exact expected skill set |
| `negative` | Unrelated work that must not activate any ASSAI skill | No activation |
| `near-miss` | A prompt close to a neighbouring skill; the expected skill should fire and the named neighbour must not | Exact expected set |
| `ambiguous` | Scope or ownership is unstated | Response asks a discriminating question or states an explicit assumption |
| `multi-skill` | Two skills legitimately share the task | Exact expected set with an explicit split |

## Metrics

When executed by an external runner, report raw counts with denominators for:

- **Recall@k** and **Precision@k** for `k` in the declared values (1 and 3);
- **False-trigger rate** on negative and near-miss cases;
- **Miss rate** on canonical, near-miss, and multi-skill cases;
- **Boundary accuracy** on near-miss, multi-skill, and ambiguous cases;
- **Clarified / assumed / silent** counts for ambiguous cases, following
  [activation methodology](../../docs/activation-methodology.md).

Do not fold these into one headline score. A routing result does not show that
the selected skill was followed or that the task outcome was correct. Record
exact runtime, model, skill commit, date, and review state in a manifest
following [`../manifest.template.yaml`](../manifest.template.yaml). Publish
results under [`../results/`](../results/README.md) only after review and with
limitations visible.

## Status

- **Case definitions:** 48, validated by the test suite.
- **Runtime subset:** 24 cases run once on 2026-12-17 in OpenCode v2.4.5 with
  `freepi/deepseek-v4.1-flash`; 17/24 completed, 7/24 timed out.
- **Review state:** `SELF_REVIEWED`, AI-assisted exploratory; no human review.
- **Limits:** skill selection was parsed from runtime stderr events; semantic
  output quality was not scored; the full 48-case suite has not been run.

See the [routing subset report](../results/2026-12-17-routing-subset-self-review/report.md)
for exact counts, denominators, interval estimates, failures and limitations.
The [routing failure analysis](failure-analysis-2026-12-17.md) and
[`failure-register.yaml`](failure-register.yaml) diagnose the 12 failing or
timed-out cases, separate parser/environment failures from skill-selection
errors, and list regression references. No skill descriptions were changed from
this small run.
