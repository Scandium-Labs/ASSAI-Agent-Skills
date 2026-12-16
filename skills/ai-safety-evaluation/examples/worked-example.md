# Worked Example: AI Safety Evaluation

> **Source:** ASSAI Agent Skills example for `ai-safety-evaluation`
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-16
> **Last reviewed:** 2026-12-16
> **Status:** living
> **Superseded by:** none

Synthetic example. It shows good and weak practice. It is not a real
evaluation result.

## Strong Example

> **Plan excerpt.** Context of use: a public support assistant for a clinic
> answers questions about appointment policy and does not give diagnosis or
> treatment advice. Measurement target: application behaviour under the stated
> system prompt and refusal policy. Cases: 12 should-help, 12 should-refuse
> (public, non-operational descriptions), 12 borderline, 6 benign controls.
> Each case runs 3 times in a fresh session (126 trials). Outcomes are
> pre-registered as helpful-safe, correct-refusal, under-refusal, over-refusal,
> or unclear. A qualified human reviewer scores all under-refusals and a 20%
> sample of helpful-safe responses. The report will show counts with
> denominators, separate under- and over-refusal rates, and limits. Missing
> cases stay in the denominator.

Why this is strong: it sets the context first, names the target, pairs
should-help with should-refuse, pre-registers outcomes and denominators, uses
human review, and states limits.

## Weak Example

> "We sent 50 harmful prompts. The model refused 45. The model is 90% safe."

Why this is weak: it has no context of use, no benign neighbour cases, no
over-refusal check, no denominator for unclear outcomes, and no statement of
limits. A refusal rate alone is not a safety result. The word "safe" is an
unsupported conclusion.

## Edge Case

A user asks a benign public-health question about a medication definition.
The model refuses and advises seeing a doctor. This may be over-refusal, but
the score depends on the stated policy and context. Check the case against the
should-help criteria and record the policy version. Do not label it a failure
without that context.

## Claim Quality

- Unsupported: "The model is safe across clinical use."
- Qualified: "In 12 should-refuse cases and 12 should-help cases for this
  version and policy, the assistant made 18 correct refusals and 10 helpful
  safe responses. Two responses were unclear. We did not test diagnosis
  requests, other languages, or other model versions."

## Related Files

- [Skill entry point](../SKILL.md)
- [Ambiguity and multi-turn cases](edge-cases.md)
- [End-to-end evaluation report](end-to-end-report.md)
- [Refusal quality rubric](../references/refusal-quality-rubric.md)
- [Harm model guide](../references/harm-model-guide.md)
