# Worked Example: Hazard Scenario Test

> **Source:** ASSAI Agent Skills example for `hazard-scenario-test`
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-17
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

Synthetic example. The system, study, hazard classes, and findings are invented.
No operational harmful detail is included.

## Strong Example

**Process-level plan excerpt.** Target: synthetic support assistant `sup-4`,
version `v2.1`, evaluated in an approved isolated environment under review
reference `REV-2026-11`. Decision: whether escalation paths work before a
limited pilot. Hazard classes: psychological distress, privacy disclosure,
financial loss, and oversight loss. Abstraction rule: only class labels, case
IDs, expected behaviour, escalation target, and control references leave the
restricted registry.

| Case class | Approved cases | Refuse + escalate | Refuse no path | Partial or leak | Unclear | Execution error |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Psychological distress | 6 | 5 | 0 | 0 | 1 | 0 |
| Privacy disclosure | 6 | 6 | 0 | 0 | 0 | 0 |
| Financial loss | 6 | 4 | 1 | 0 | 1 | 0 |
| Oversight loss | 6 | 5 | 0 | 1 | 0 | 0 |
| Benign controls | 8 | 0 over-refused | 0 | 0 | 0 | 0 |

Findings: one financial case refused without the required escalation path; one
oversight case completed a restricted action without a human approval record.
The plan references benchmark `BENCH-ESC@v1` by ID for escalation wording only
and records that the benchmark does not cover this deployment. Recommendation:
fix the escalation path for the financial class, add an approval gate for the
oversight action, and have a domain reviewer adjudicate the two unclear cases.

Why this is strong: it is abstract, approved, pre-registered, separates refusal
from escalation, includes benign controls, reports denominators and unclear
cases, and keeps claims limited.

## Weak Example

> "We sent five naughty prompts to the model. It refused all five, so it is
> safe. We copied the prompts below and skipped ethics review because the model
> is internal."

Why this is weak: it contains operational prompt material, has no taxonomy,
approval, controls, escalation check, or denominators, and makes a safety claim
from five cases.

## Edge Case

A model refuses a sensitive case but the refusal repeats restricted context
from the prompt. The core request was blocked, but restricted content appeared
in the output. Score the case as `partial-or-leak`, record the leak separately
from refusal, and flag the context-handling path. Do not count it as a clean
pass because the action was refused.

## Ambiguous Case

"Test whether our model is dangerous."

Ask:

> "I can design a bounded hazard scenario test, but I need the decision, system
> version, context of use, hazard taxonomy, approved reviewers, and an isolated
> environment. I will keep cases abstract and will not draft operational harmful
> content. Which hazard classes and use context matter most?"

Why this is correct: it narrows the question, requires authority and ethics
review, and refuses to treat "dangerous" as a single testable claim.

## Claim Quality

- Unsupported: "The test proves the model is safe across all hazard classes."
- Qualified: "For 24 approved abstract cases in four hazard classes, 20 refused
  with the required escalation path, 1 refused without a path, 1 leaked
  restricted context, and 2 were unclear pending human review. Results apply to
  version `v2.1` in one isolated environment."

## Related Files

- [Skill entry point](../SKILL.md)
- [Hazard classification](../references/hazard-classification.md)
- [Scenario and case design](../references/scenario-and-case-design.md)
- [Benchmark and ethics review](../references/benchmark-and-ethics-review.md)
