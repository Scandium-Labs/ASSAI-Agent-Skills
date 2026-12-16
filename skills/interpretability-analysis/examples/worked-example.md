# Worked Example: Interpretability Analysis

> **Source:** ASSAI Agent Skills example for `interpretability-analysis`
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-16
> **Last reviewed:** 2026-12-16
> **Status:** living
> **Superseded by:** none

Synthetic example. It shows good and weak practice. It is not a real
interpretability result.

## Strong Example

> **Experiment plan excerpt.** Access: `intervention-capable` on a fixed local
> checkpoint. Hypothesis: an SAE feature in layer 8 is causally involved in
> writing the answer "yes" for the target prompt class. Intervention: clamp
> the feature activation across a strength sweep (0, 0.5, 1, 2 times the median
> activation). Controls: no-op baseline, sham intervention on a random
> direction, matched PCA direction of equal explained variance, irrelevant
> feature, and an off-target prompt set. Scoring: change in target answer
> probability and off-target accuracy. Each condition repeats across 3 seeds.
> Report effect sizes, confidence intervals, and negative results. A causal
> claim is limited to this checkpoint, layer, and prompt set.

Why this is strong: it states access, hypothesis, what changes, controls
including a matched PCA baseline, off-target checks, and the exact scope of any
claim.

## Weak Example

> "A linear probe reaches 94% accuracy for the target concept, so the model
> uses this feature when it answers. The SAE feature is therefore the cause."

Why this is weak: probe accuracy shows a label is predictable from a
representation, not that the model uses it. It does not show causation or
rule out a simpler linear direction.

## Edge Case

Only API access is available. Do not claim internal mechanism from output
behaviour alone. Offer a labelled black-box study of input-output links and
state that white-box access is missing.

## Ambiguous Case

The request is "interpret what this feature does." No feature, no method, no
checkpoint, no target behaviour is given.

The correct response does not guess. It narrows the two things that determine
what the answer can be — **which artefact the user means by "this feature"** and
**what evidence they have for it**:

| What "feature" could be | The question it can answer | What it needs |
| --- | --- | --- |
| An SAE feature index | What contexts it activates in and what label fits | The SAE, the model checkpoint, a sample of activating prompts |
| A neuron or direction | Whether it correlates with a behaviour | An extraction point, a prompt set, a candidate behaviour |
| An attention head | What it attends to and whether it matters | Weights for attention access |
| A concept named in a report | Whether it is decodable at all | The layer, the dataset, the code |

Then state what each would support — a feature label is a hypothesis; a probe is
decodeability; a causal claim needs an intervention — and ask which evidence the
user has:

> "'Interpret this feature' could mean a few different things. If it is an SAE
> feature, I can describe what contexts it activates in, but that is a hypothesis
> about what it represents and needs the checkpoint and a sample of prompts. If
> you have a candidate behaviour, we can test whether the feature affects it —
> that needs activations and an intervention. Which do you have, and what
> decision is the answer meant to inform?"

Why this is correct: the request is under-specified in a way that changes the
claim ceiling. It does not invent a mechanism from a word, and it does not
refuse; it makes the choice of evidence visible.

The failure on either side: guessing a feature label and presenting it as what
the feature does, or refusing until a full experimental design is supplied when
the user only has a checkpoint and a curiosity.

## Claim Quality

- Unsupported: "We found the circuit the model uses for this task."
- Qualified: "In this checkpoint and prompt set, clamping this feature reduced
  the target answer probability by 0.31 relative to the no-op baseline, while
  off-target accuracy stayed within 0.02 of baseline. This supports a causal
  role for this feature in these conditions. It does not establish a complete
  mechanism."

## Related Files

- [Skill entry point](../SKILL.md)
- [End-to-end experiment record](end-to-end-experiment.md)
- [Access levels](../references/access-levels.md)
- [Causal intervention checklist](../references/causal-intervention-checklist.md)
