# Routing Evaluation Cases

[`cases.yaml`](cases.yaml) defines the public cross-skill routing suite. It is
a case-definition file only. No runtime has been run against this suite and no
Recall@k, Precision@k, false-trigger rate, miss rate, or boundary-accuracy
number is published.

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

As of 2026-12-17, route-case definitions exist and are validated by the test
suite. No reviewed routing evaluation result is recorded.
