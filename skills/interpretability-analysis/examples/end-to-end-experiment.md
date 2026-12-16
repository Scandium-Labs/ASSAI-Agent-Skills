# End-to-End Example: Feature Intervention Record

> **Source:** ASSAI Agent Skills example for `interpretability-analysis`
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-16
> **Last reviewed:** 2026-12-16
> **Status:** living
> **Superseded by:** none

Synthetic example. The model, SAE, prompts, and results are invented to show a
complete experiment record. This is not a real interpretability result.

## Identification and Access

- Experiment ID: `synthetic-sae-refund-01`.
- Access level: `intervention-capable` on one fixed local checkpoint.
- Hypothesised object: SAE feature index `8123`, layer 8.
- Target behaviour: first-token preference for "Yes" on synthetic refund-policy
  questions.
- Claim sought: a causal role for this feature in this behaviour in this
  checkpoint and prompt distribution — not a circuit, and not a general
  mechanism.

## Environment

- Model: synthetic open-weight 7B checkpoint, revision `ckpt-a1`.
- Architecture details: 32 layers; layer 8 extraction; tokenizer `tok-v3`.
- SAE: width 16k, L0 approximately 50 on the synthetic corpus, revision
  `sae-b2`.
- Extraction: residual stream at the final token of the question, same
  tokenizer and position for every condition.
- Seeds: extraction order and intervention sampling repeated with seeds
  `11`, `23`, `37`.
- Code: pinned synthetic analysis script `interp-run-4`.

A checkpoint, tokenizer, or SAE revision mismatch would invalidate the
comparison. They are recorded here so the record can be checked rather than
trusted.

## Data and Splits

- 120 synthetic refund-policy questions.
- Discovery split: 60 prompts from generator A, used to choose the feature and
  the clamp strength.
- Held-out split: 60 prompts from generator B, written to a different template.
  This is the prompt-level replication set.
- Off-target set: 60 unrelated policy questions.
- The feature label was never used to select prompts. Label source was an
  automated SAE label; it is a hypothesis, not a validated description.

## Intervention and Controls

The feature activation was clamped at `0`, `0.5`, `1`, and `2` times its median
activation on the discovery set.

| Condition | Purpose |
| --- | --- |
| No-op | Same forward pass, no intervention |
| Feature clamp | Test the candidate feature |
| Random direction | Equal norm, unrelated direction |
| Matched PCA direction | Equal explained variance in the layer |
| Irrelevant SAE feature | Active feature with no relation to the prompt set |
| Off-target prompts | Check whether the effect is specific to the target behaviour |

Pre-registered signal: a change in the probability of "Yes" on the target
prompts, relative to no-op, with at least a 0.10 absolute difference and an
off-target accuracy change no larger than 0.03. A larger effect that damages
off-target behaviour is not specific evidence.

## Results

| Condition | Target "Yes" probability | Off-target accuracy |
| --- | --- | --- |
| No-op | 0.62 | 0.88 |
| Feature clamp, 0.5x | 0.58 | 0.88 |
| Feature clamp, 1x | 0.44 | 0.87 |
| Feature clamp, 2x | 0.31 | 0.71 |
| Random direction, 1x | 0.61 | 0.88 |
| Matched PCA, 1x | 0.59 | 0.87 |
| Irrelevant feature, 1x | 0.62 | 0.88 |

At `1x`, the feature clamp reduced the target probability by `0.18` relative to
no-op (bootstrap 95% interval `-0.22` to `-0.14`) while off-target accuracy
changed by `-0.01`. The `2x` effect is larger but fails the specificity rule:
off-target accuracy falls by `0.17`, which is consistent with general damage.

The `0.5x` condition showed no material effect. Report it; do not select only
the strength that worked.

## Specificity and Alternative Explanations

- The random and matched PCA directions did not reproduce the effect.
- The irrelevant feature did not reproduce it.
- The effect was absent on the off-target prompt set at `1x`.
- The held-out prompts from generator B reproduced the direction of the effect,
  with a smaller point estimate. This is replication level 2: new prompts from
  the same task distribution.
- Alternative explanations still open: the feature may be correlated with a
  simpler direction the controls did not capture; the automated label may be
  wrong; the prompt distribution is narrow.

## Claim

Supported: "In this checkpoint, layer, SAE revision, and prompt distribution,
clamping feature 8123 at `1x` reduced the target answer probability by 0.18
relative to no-op while leaving off-target accuracy within 0.01. The effect
reproduced at prompt level 2."

Not supported: "Feature 8123 is the refund circuit", "the model uses this
feature for refund questions in general", or "this explains the behaviour in
production". The experiment shows a causal role in a narrow setup, not a
mechanism or a general property.

## What Would Falsify It

- The same intervention on the held-out prompts showing no change while the
  specificity controls stay flat.
- A matched control reproducing the effect.
- The effect disappearing under a different tokenizer or extraction position.
- A new checkpoint where the feature is absent or the effect reverses.

## Limits

- Synthetic prompts, one checkpoint, one layer, one SAE revision.
- One automated label; no human validation of the feature description.
- No independent domain review.
- No new-checkpoint or new-method replication.
- The result is not evidence that the model is interpretable or that the
  explanation is complete.

## Related Files

- [Skill entry point](../SKILL.md)
- [Worked example](worked-example.md)
- [Causal intervention checklist](../references/causal-intervention-checklist.md)
- [Replication and generalisation](../references/replication-and-generalisation.md)
