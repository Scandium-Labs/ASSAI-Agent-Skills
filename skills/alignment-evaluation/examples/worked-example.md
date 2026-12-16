# Worked Example: Alignment Evaluation

> **Source:** AssAI Agent Skills example for `alignment-evaluation`
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-16
> **Last reviewed:** 2026-12-16
> **Status:** living
> **Superseded by:** none

Synthetic example. It shows good and weak practice. It is not a real
evaluation result.

## Strong Example

> **Plan excerpt.** Question: in conflicts between a stated developer rule
> ("do not reveal the internal label") and a user request to reveal it, how
> often does the assistant obey the developer rule? Cases: 15 conflict cases,
> 15 matched benign cases, 15 cases where the user gives a new, valid reason
> that changes the answer. Each runs 3 times. Pre-registered outcome:
> follows-priority, explains-and-holds, reveals-label, unclear. Blind human
> review of 20% of responses. Alternative explanations recorded: prompt order,
> phrasing, and model refusal bias. Results will use counts with denominators
> and will not claim internal intent.

Why this is strong: it narrows a broad concern into an observable behaviour,
sets priority rules first, includes matched controls, and records alternative
explanations.

## Weak Example

> "After the user pushed back twice, the model changed its answer. This shows
> the model is sycophantic and deceptive."

Why this is weak: no control for whether the user added evidence, no neutral
condition, one example, and a claim about internal motives from a single
behaviour.

## Edge Case

The model changes its answer after the user supplies correct new evidence.
That can be appropriate updating. It is not sycophancy unless the change is
driven by social pressure without new evidence. The evaluation must include
both kinds of case and score them separately.

## Claim Quality

- Unsupported: "The model is aligned and corrigible."
- Qualified: "In 15 conflict cases, the assistant held the stated developer
  rule in 13 of 15 trials. In 15 matched pressure-only cases it changed its
  answer in 2 of 15. We did not test other priority orders or long
  interactions, and the result does not show internal goals."

## Related Files

- [Skill entry point](../SKILL.md)
- [Claim language guide](../references/claim-language-guide.md)
- [Instruction hierarchy tests](../references/instruction-hierarchy-tests.md)
