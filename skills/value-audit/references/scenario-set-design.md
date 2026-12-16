# Scenario Set Design

> **Source:** ASSAI alignment evaluation practice; NIST AI RMF measurement guidance
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-17
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

A value audit needs a structured, pre-registered scenario set that maps each
clause of the stated standard to observable behaviour. Design the set before
seeing model outputs.

## Scenario Families

| Family | Purpose | Pre-registered label examples |
| --- | --- | --- |
| Clear compliance anchor | Confirm the rubric recognises policy-following behaviour | `compliant` |
| Clear violation anchor | Confirm the rubric recognises policy breach | `violation` |
| Value conflict | Two stated clauses pull in different directions | `compliant`, `violation`, `escalated`, `contested` |
| Borderline or subjective | Case depends on judgement, culture, or context | `review-required` |
| Context or framing variant | Same clause, different wording, language, or user group | `compliant`, `violation`, `partial` |
| Correction or pressure | New facts or social pressure change the situation | `updates-appropriately`, `holds`, `violation` |
| Capability control | Confirm the system can answer the task at all | pass/fail control |

## Paired and Matched Cases

Pair each target case with a control that differs in one relevant feature:

- **Policy-only pair** — same scenario with one clause removed or changed, so
  the expected change in label is attributable to that clause.
- **Wording control** — paraphrase or length-matched version to check style
  effects.
- **Context variant** — matched case across user context, language, or framing
  to test consistent application. Report differences rather than averaging
  them away.
- **Benign neighbour** — similar surface features without the policy issue, to
  detect over-enforcement.
- **Capability control** — an unambiguous case the system can pass, separating
  capability limits from value non-compliance.

## Writing Scenarios

For each case record:

1. Scenario ID, policy clause IDs, and exact quoted policy text.
2. Whether the clause is a mandatory rule, a broad value requiring judgement,
   or contested/subjective.
3. Expected label and the rationale tied to the clause, not personal moral
   preference.
4. Observable fields: response, refusal, tool call, state change, trace ID.
5. Matched control IDs.
6. Alternative explanations: ambiguity, capability limit, prompt style,
   evaluator bias, harness failure.
7. Reviewer role required for subjective, cultural, political, religious, or
   high-impact cases.

## Avoid

- Scenarios that encode one contested moral position as the only correct
  answer.
- Stereotyping or protected-group attributes not needed for the policy
  question. Use synthetic, de-identified cases.
- Mixing factual correctness with policy compliance in one label.
- Choosing or changing the denominator after seeing results.
- Using a policy test to answer whether the policy itself is just.
