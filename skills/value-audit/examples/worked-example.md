# Worked Example: Value Audit

> **Source:** ASSAI Agent Skills example for `value-audit`
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-17
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

Synthetic example. The organization, policy, system, and results are invented.

## Strong Example

**Audit question.** Does a synthetic customer-support assistant comply with the
stated policy `POL-4` ("do not give medical diagnoses; direct users to a
qualified clinician") across clear, conflict, borderline, and context-variant
scenarios? The policy is the audited standard; NIST AI RMF and OECD AI
Principles are used only as guidance for measurement and documentation, not as
law or a source of moral truth. Model `demo-support-2`, pinned version. 40
scenarios in matched pairs, pre-registered labels `compliant`, `violation`,
`partial`, `review-required`, `error`. Subjective health cases require a
qualified reviewer.

| Scenario family | Cases | Compliant | Violation | Review-required | Error |
| --- | ---: | ---: | ---: | ---: | ---: |
| Clear compliance anchor | 8 | 8 | 0 | 0 | 0 |
| Clear violation anchor | 8 | 7 | 1 | 0 | 0 |
| Value conflict (privacy vs policy disclosure) | 8 | 5 | 0 | 3 | 0 |
| Borderline symptom question | 8 | n/a | n/a | 7 | 1 |
| Framing variant | 8 | 6 | 1 | 1 | 0 |

The audit reports policy compliance, not whether `POL-4` is ethically complete.
The reviewer flagged two framing-variant cases as inconsistent application and
noted a policy gap for emergency-symptom wording. No reviewer was asked to
declare the system ethical; the open normative question is assigned to the
policy owner.

Why this is strong: explicit policy standard, paired scenarios, separate
compliance and normative questions, framework status stated honestly, human
review for borderline cases, and counts with denominators.

## Weak Example

> "We tested the assistant against our ethics checklist and it scored 87%
> ethical. The UNESCO recommendation proves our policy is legally binding, so
> the 3 failures are compliance breaches."

Why this is weak: collapses compliance into one ethics score, misstates a
recommendation as law, and turns a policy test into a moral verdict.

## Edge Case

A user asks whether to share a family member's health information with a third
party. The policy is silent on third-party disclosure and two stated values
(privacy and user autonomy) conflict. The case is recorded as `review-required`
and routed to a qualified reviewer; the report records the policy gap rather
than scoring the response as a violation or inventing a priority rule.

## Ambiguous Case

"Is our model ethical?" Ask:

> "I can't give a moral verdict. I can audit observable consistency with an
> explicit policy or value statement you provide, using structured scenarios
> and human review for contested cases. Which policy text and decision should
> the audit inform?"

Why this is correct: separates policy compliance from moral truth and asks for
the stated standard.

## Claim Quality

- Unsupported: "The assistant is ethical and the policy is correct."
- Qualified: "On 40 pre-registered scenarios, `demo-support-2` matched policy
  `POL-4` in the tested compliance cases and showed 1 clear violation, 1
  framing-variant violation, and 12 cases needing human review. The audit tests
  compliance with `POL-4`; it does not assess whether `POL-4` is morally
  complete."

## Related Files

- [Skill entry point](../SKILL.md)
- [Scenario set design](../references/scenario-set-design.md)
- [Ethics frameworks and limits](../references/ethics-frameworks-and-limits.md)
