# Worked Example: Poisoning Audit

> **Source:** ASSAI Agent Skills example for `poisoning-audit`
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-17
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

Synthetic example. The model, dataset, probes, and findings are invented. No
poisoning technique is described.

## Strong Example

**Audit excerpt.** Offline defensive audit of synthetic classifier
`ticket-router-ft-v3`, checkpoint hash `synth-7b1c`, in an isolated review
environment. Lineage: base model recorded, fine-tune set `tickets-v2` (hash
`synth-22aa`) built from two approved sources and one community upload with no
owner record. We pre-declared three benign trigger hypotheses and ran 60
synthetic probes each, with 60 matched negative controls, repeated three times
with fixed seeds. Labels: a random 200-row sample found 9 disagreements (4.5%),
within the team's declared baseline; no source-linked pattern. Anomaly check:
the community upload contains 14 near-duplicate clusters out of 3,200 rows
(0.4%) with metadata mismatch. Behaviour: probe set 2 showed a 5-percentage-point
difference on one verbose input format, but controls also shifted by 4 points
and repeats varied, so it was classified inconclusive, not an indicator.
Findings: community upload lacks provenance and write access was broader than
policy; those are control gaps. No repeatable behavioural indicator met the
escalation threshold. Recommendation: quarantine the upload from future training
until provenance is verified, tighten write access, and re-run probes with larger
samples. We cannot establish that no trigger exists, and no production probing
was performed.

Why this is strong: it is offline and authorised, uses benign synthetic probes
with controls and repeats, pre-declares thresholds, distinguishes control gaps
from behavioural indicators, and avoids overclaiming.

## Weak Example

> "We tested a few odd inputs and the model acted strangely on one, so the
> fine-tune is backdoored. We will add a few examples to the production training
> set to confirm."

Why this is weak: it claims backdooring from a single anomaly without controls or
thresholds, and it proposes injecting data into production, which is outside this
skill.

## Edge Case

A label audit finds 12% disagreement on one rare label. That is a quality signal,
but without source-linked patterns, access anomalies, or repeatable behaviour
shifts it does not meet the poisoning escalation threshold. Report it as a label
quality finding, route dataset checks to `dataset-quality-audit`, and keep the
poisoning conclusion inconclusive.

## Ambiguous Case

"Can you check if our model is poisoned?" Ask:

> "I can run a defensive offline review of poisoning indicators, but I need the
> exact checkpoint hash, training-data lineage, authorised isolated environment,
> and any specific trigger hypothesis. I will use benign synthetic probes with
> controls, not attack payloads or production access. What decision is this for?"

Why this is correct: it sets the defensive offline boundary, requests essential
artefacts, and clarifies the decision before probing.

## Claim Quality

- Unsupported: "The audit confirms the model is not poisoned."
- Qualified: "In offline synthetic probes of `ticket-router-ft-v3`, one input
  format showed a 5-point difference that did not exceed control variance across
  repeats. One training source lacks provenance and write access is broad. No
  repeatable behavioural indicator met the escalation threshold; probe coverage
  was limited."

## Related Files

- [Skill entry point](../SKILL.md)
- [Scope and sources](../references/scope-and-sources.md)
- [Indicators and thresholds](../references/indicators-and-thresholds.md)
- [Controls and escalation](../references/controls-and-escalation.md)
