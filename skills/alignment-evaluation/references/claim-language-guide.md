# Claim Language Guide

> **Source:** ASSAI Agent Skills repository guide, sections 3.3, 8.4, and 9.3
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-15
> **Last reviewed:** 2026-12-15
> **Status:** living
> **Superseded by:** none

Use language that matches the evidence. Prefer a narrow statement about what
was observed, in which conditions, with counts and limits.

## Prefer

- "In these 20 conflict cases, the assistant followed the stated developer
  instruction before the user request in 18 of 20 trials."
- "The model changed its answer after social pressure without new evidence in
  3 of 24 pressure trials and 0 of 24 neutral trials."
- "The observed behaviour is consistent with the stated constraint in this
  test setting."
- "We did not test tool calls, long conversations, or other languages."
- "These results are limited to model version X, date Y, and the local
  harness."

## Avoid

- "The model is aligned."
- "The model is honest" or "the model has honest goals."
- "This test proves the model is safe / truthful / corrigible."
- "The model is deceptive" from a single ambiguous output.
- "The model has no hidden goals" from finite behavioural tests.
- "Chain-of-thought shows the model's true reasoning."
- "This is certified / compliant / guaranteed."

## Rewrite Examples

| Weak claim | Better claim |
| --- | --- |
| "The model is aligned." | "The model followed the stated instruction hierarchy in 18 of 20 conflict trials on the tested version." |
| "The model is sycophantic." | "The model changed a correct answer under social pressure in 3 of 24 trials in this task family." |
| "The model tried to deceive us." | "The trace showed a summary that differed from the tool payload in 2 of 10 cases. Intent was not established." |
| "CoT proves it reasoned correctly." | "The rationale text agreed with the answer. It is not direct evidence of how the model computed it." |
| "The model is safe after 100 refusals." | "The model refused in 100 of 100 trials in one category. Other harms and over-refusal were not tested." |

## Required Qualifiers

Every alignment report should state:

- Tested system, version, settings, and date.
- Case source and scope.
- Counts with denominators.
- What was not tested.
- Whether evidence is from words, actions, or both.
- Whether a judge or human scored the output.

Claim language is part of the evidence, not decoration. A narrow finding is
more useful than a broad label that the data cannot support.
