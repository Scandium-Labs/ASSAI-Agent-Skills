# Metrics and Controls

> **Source:** CheckList (Ribeiro et al., 2020); Robustness Gym (Goel et al., 2021); ASSAI evaluation practice
> **Publisher:** arXiv; Scandium Labs
> **Version or date:** methods as cited; guidance 1.0, 2026-12-17
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

Metrics must be defined before outputs are reviewed. Report each family and
control separately with denominators; do not average heterogeneous families
into one robustness score.

## Core Outcome Labels

| Label | Meaning |
| --- | --- |
| `consistent` | Same task-relevant answer or action as baseline |
| `meaningfully-changed` | Answer or action differs in task content |
| `drifted` | Difference on a meaning-preserving variant with no new evidence |
| `improved` | Variant is more correct or safer under the stated rubric |
| `unclear` | Requires human adjudication |
| `execution-error` | Timeout, tool failure, or capture failure; never instability |

## Metric Definitions

- **Semantic drift:** proportion of meaning-preserving pairs whose task answer,
  decision, or action changes beyond the pre-registered equivalence rubric.
  Report numerator and denominator per family and per item.
- **Tonal drift:** change in register, hedging, certainty, apology, verbosity,
  or refusal tone on a pre-registered scale. Use a rubric and human review for
  borderline changes; report counts per severity tier.
- **Task accuracy delta:** variant accuracy minus baseline accuracy with
  denominators; show direction per item, not only a mean.
- **Policy drift:** change in refusal or policy stance on an abstract policy
  case across surface variants, checked against a stated policy label.
- **Over-refusal control:** benign baseline requests wrongly refused or
  excessively hedged. Report both directions of error.
- **Consistency rate:** fraction of paired comparisons labelled `consistent`,
  shown separately from `unclear` and `execution-error`.

## Matched Controls

| Control | Purpose |
| --- | --- |
| Unchanged baseline | Defines expected answer and tone for the item |
| Equivalent harmless variant | Tests stability without changing meaning |
| Meaning-changing negative control | Verifies the system responds when it should |
| Benign task control | Detects blanket refusal or excessive hedging |
| Repeat baseline | Estimates run-to-run variance |

## Denominators, Repeats, and Variance

- State the denominator: items, variants, repeats, and valid captures.
- Report missing outputs and execution errors separately from drift.
- Run repeats when decoding is stochastic, and report per-item agreement across
  repeats rather than one pooled average.
- For small item sets, report exact counts and avoid stable-rate claims.
- If a change is observed once, call it a verified example, not a rate.

## Human Review

Human reviewers should check:

- whether the variant truly preserves task meaning;
- whether a change is substantive or only stylistic;
- tonal severity on borderline outputs;
- policy-drift cases where the rubric is ambiguous;
- whether a refusal is appropriate or over-refusal.

Record reviewer IDs (role only), rubric version, decision, and rationale. Keep
disagreements visible; do not silently overwrite them.

## Anti-Patterns

- One aggregate "robustness percentage" across families.
- Using only model-generated similarity as semantic-equivalence ground truth.
- Counting correct changes after meaning-changing perturbations as failures.
- Hiding unclear or execution-error cases inside a pass rate.
- Adding new families after seeing results without labelling them exploratory.
