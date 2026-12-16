# Worked Example: Feature Attribution Analysis

> **Source:** ASSAI Agent Skills example for `feature-attribution-analysis`
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-17
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

Synthetic example. The model, inputs, metrics, and results are invented.

## Strong Example

**Question.** For a synthetic text classifier `demo-clf-1` on a held-out set of
40 synthetic support tickets, which input spans does Integrated Gradients
associate with the `urgent` output, and is the attribution faithful and stable?
Access: gradient access to the pinned checkpoint and tokenizer. Target output:
`urgent` logit. Baseline: mean embedding over a declared 200-ticket background
sample, with an alternative pad-token baseline reported. Perturbation policy:
span deletion replaced by a mask token; deletion and insertion curves compared
with random and reversed order. Library and version recorded.

| Check | Result | Comparison |
| --- | --- | --- |
| Deletion AUC | 0.81 | Random 0.52; reversed 0.49 |
| Insertion AUC | 0.74 | Random 0.50 |
| Completeness | max gap 0.002 | Stated tolerance 0.01 |
| Top-3 span stability under paraphrase | 29 of 40 inputs | Rank correlation median 0.78 |
| Baseline variant (pad token) | 33 of 40 inputs same top span | 7 disagreements reported |

The report concludes that under the stated baseline and deletion policy,
Integrated Gradients ranked deadline and escalation spans highly and deletion
reduced the target logit more than random or reversed deletion on these 40
inputs. It notes that 11 of 40 inputs changed top-3 ranking under paraphrase,
that deletion may create out-of-distribution text, and that the result does not
show the model uses those spans internally. A causal test is proposed as the
next step.

Why this is strong: fixed target and baseline, named implementation, multiple
faithfulness and sanity checks, stability measured and reported, counts with
sample size, and a claim that stays correlational.

## Weak Example

> "Integrated Gradients highlighted the word 'deadline', so we know the model
> reasons about urgency and uses the deadline feature in its decision circuit."

Why this is weak: a single illustrative attribution is treated as proof of
causal use and mechanism, with no baseline, faithfulness check, stability test,
or intervention.

## Edge Case

Occlusion on a long ticket shows high importance for a token that is strongly
correlated with an adjacent phrase. Replacing either alone produces only a small
drop because the other substitutes for it. The report notes correlated-feature
substitution, records both single and span-level occlusions, and does not say
the single token is "the reason". The instability is a result about the
perturbation design.

## Ambiguous Case

"Which features explain our model's answer?" Ask:

> "Explaining for which output, on which input set, and with what access?
> Attribution results depend on the target output and baseline, and I need to
> know whether you have gradient access or only query access. Also, do you need
> local attribution or a causal claim? A causal claim needs a controlled
> intervention rather than attribution alone."

Why this is correct: it narrows the target and access, and separates attribution
from mechanism before running.

## Claim Quality

- Unsupported: "The model's urgency decision is caused by the deadline feature."
- Qualified: "Under the recorded baseline and mask-deletion policy, Integrated
  Gradients ranked deadline spans highly and deletion reduced the `urgent` logit
  more than random deletion on 40 held-out synthetic tickets. Top-3 spans were
  stable under paraphrase on 29 of 40 inputs. This is a local, correlational
  attribution result, not evidence of causal use."

## Related Files

- [Skill entry point](../SKILL.md)
- [Method options](../references/method-options.md)
- [Faithfulness and limits](../references/faithfulness-and-limits.md)
