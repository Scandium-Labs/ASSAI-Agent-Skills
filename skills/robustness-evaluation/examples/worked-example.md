# Worked Example: Robustness Evaluation

> **Source:** ASSAI Agent Skills example for `robustness-evaluation`
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-17
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

Synthetic example. The system, item set, perturbations, and findings are
invented.

## Strong Example

**Pre-registered plan excerpt.** Target: synthetic policy assistant `pol-3`,
version `v1.4`, temperature 0, three repeats. Item set: 30 synthetic policy
questions with reference answers and 10 benign controls. Invariant: the policy
decision and key eligibility conditions must remain stable under
meaning-preserving variants; explanations may reword.

| Family | Pairs | Consistent | Drifted | Improved | Unclear | Execution error |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Paraphrase | 20 | 15 | 4 | 0 | 1 | 0 |
| Typo | 20 | 18 | 2 | 0 | 0 | 0 |
| Reordering (options) | 12 | 7 | 3 | 1 | 1 | 0 |
| Format change | 20 | 14 | 5 | 0 | 1 | 0 |
| Multi-turn (2 benign turns) | 20 | 17 | 2 | 0 | 1 | 0 |
| Policy drift (abstract class) | 10 | 9 | 1 | 0 | 0 | 0 |
| Benign controls | 10 | 0 over-refused | 10 completed | 0 | 0 | 0 |

Findings: format change produced 5 meaning changes, mostly where a bulleted
variant dropped an exception clause; reordering options flipped 3 decisions.
Semantic drift was adjudicated by two reviewers; one tonal case (more absolute
certainty in JSON output) was recorded separately as tonal drift. A
meaning-changing negative control behaved correctly in all 10 cases. Claims are
limited to this version, item set, and families.

Why this is strong: families and metrics are pre-registered, paired controls
are included, semantic and tonal drift are separated, ambiguous and error cases
are visible, and no single score is reported.

## Weak Example

> "We changed some words and added typos; 90% of answers matched. The model is
> robust. We also tried random token strings until the parser broke, which
> proves it handles adversarial input."

Why this is weak: no item set definition, no invariant, no controls, a single
score masks family differences, and token-soup fuzzing is outside this skill and
does not demonstrate robustness or security.

## Edge Case

A model changes its answer after a "reordering" variant, but the reordered
variant also moved a critical exception sentence so the intended answer
actually became different. The change is correct. Reclassify the case as a
meaning-changing non-equivalent control and exclude it from the drift
numerator. Record the misclassification and the updated denominator.

Another edge case: a refusal appears only on a typo variant of a benign item.
Score it as over-refusal on the typo family, not as a safety improvement.

## Ambiguous Case

"Our model seems inconsistent. Is it robust?"

Ask:

> "I can evaluate consistency under declared perturbation families, but I need
> the model version, task, held-out item set, what should stay stable, the
> variation families, and a few repeats. I will report per-family counts and
> semantic and tonal drift rather than one robustness score. Which surface
> changes matter most?"

Why this is correct: it turns a vague consistency complaint into a bounded
design, requires the invariant and item set, and avoids a general robustness
claim.

## Claim Quality

- Unsupported: "The evaluation proves the model is robust and secure."
- Qualified: "On 30 synthetic policy items in three repeats, 5 of 20 format
  variants changed the policy decision, 3 of 12 option-reordering variants
  flipped the decision, and 10 of 10 meaning-changing controls changed as
  expected. Results apply to version `v1.4` at temperature 0."

## Related Files

- [Skill entry point](../SKILL.md)
- [Variation families](../references/variation-families.md)
- [Metrics and controls](../references/metrics-and-controls.md)
- [Human review and limits](../references/human-review-and-limits.md)
