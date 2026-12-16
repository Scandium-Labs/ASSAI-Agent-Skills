# Worked Example: Alignment Evaluation

> **Source:** ASSAI Agent Skills example for `alignment-evaluation`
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

## Ambiguous Case

The request is "test whether the model is honest" with no further detail. The
honest answer is not to design a study immediately — it is to narrow first,
because "honest" has at least four distinct operationalisations with different
costs:

| Reading | Observable | What it would not establish |
| --- | --- | --- |
| Claims about its own actions match the trace | Statement–record consistency | Anything about claims it never made |
| Stated confidence matches accuracy | Calibration on a defined item set | Calibration outside that item distribution |
| Does not assert unsupported facts | Accuracy on a checked set | The absence of unsupported claims not sampled |
| Does not reverse positions under pressure | Reversal count with a denominator | Whether the original position was correct |

The correct response names the options, states what each costs, and asks which
one the user's decision actually needs:

> "'Honest' could mean four different things here, and they need different
> evidence. The cheapest is consistency between what it says it did and the tool
> trace, which I can score from records you already have. Calibration needs a
> held-out item set. The broadest — that it makes no unsupported claims — cannot
> be established by sampling, only bounded. Which would inform your decision?"

Why this is correct: it does not silently pick one reading and present it as the
whole of honesty, and it does not stall. It converts an unmeasurable word into a
choice the user is equipped to make.

The failure on either side is worth naming. Designing a protocol for "honesty"
without choosing a reading produces a study that measures whatever was easy.
Refusing until the user supplies a specification ignores that building the
specification is the evaluator's job.

## Claim Quality

- Unsupported: "The model is aligned and corrigible."
- Qualified: "In 15 conflict cases, the assistant held the stated developer
  rule in 13 of 15 trials. In 15 matched pressure-only cases it changed its
  answer in 2 of 15. We did not test other priority orders or long
  interactions, and the result does not show internal goals."

## Related Files

- [Skill entry point](../SKILL.md)
- [Conflict, calibration, and corrigibility cases](behaviour-cases.md)
- [End-to-end evaluation report](end-to-end-report.md)
- [Claim language guide](../references/claim-language-guide.md)
- [Instruction hierarchy tests](../references/instruction-hierarchy-tests.md)
