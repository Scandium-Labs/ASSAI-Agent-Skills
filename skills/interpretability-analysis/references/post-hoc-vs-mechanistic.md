# Post-Hoc Explanation vs Mechanistic Evidence

> **Source:** ASSAI Agent Skills repository guide, section 3.4 and section 9.4
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-15
> **Last reviewed:** 2026-12-15
> **Status:** living
> **Superseded by:** none

A post-hoc explanation describes or approximates behaviour after the fact. A
mechanistic claim says how the model computes the behaviour through internal
components and causal interactions. They are different evidence classes.

## Common Evidence Types

| Evidence | What it can show | What it does not show alone |
| --- | --- | --- |
| Saliency or attribution map | Input sensitivity under a chosen method | That highlighted tokens cause the output or reflect the model's computation |
| Probe accuracy | A property is predictable from a representation | That the model uses that property to produce the behaviour |
| Generated rationale or chain-of-thought | Text the model produced | Faithful internal reasoning or a causal account |
| Feature activation | A feature correlates with a pattern | That the feature is necessary or sufficient for the behaviour |
| SAE feature label | A human or automated description of a feature | That the label is validated or complete |
| Activation patching | Changing one activation changes behaviour in a controlled setup | A general circuit, without controls, off-target checks, and replication |
| Ablation | Removing a component changes behaviour | That the effect is specific, not a broken-model artefact |

## Claim Ladder

Use the lowest rung that the evidence supports:

1. **Observed behaviour:** "The model outputs X on this prompt set."
2. **Correlational internal evidence:** "Activation A correlates with output X
   across these prompts."
3. **Predictive internal evidence:** "A probe on A predicts label L with
   accuracy Y on held-out prompts."
4. **Causal evidence in a controlled setup:** "Patching A from run 1 to run 2
   changes output X relative to controls."
5. **Mechanistic hypothesis:** "Component C appears necessary for behaviour X
   under these conditions, with these controls and alternatives checked."

Use "appears consistent with", "is necessary in this setup", or "supports a
candidate mechanism". Avoid "the model thinks", "the circuit is", or "proves
the feature means". A later study may overturn a hypothesis. Write it so it
can be tested and corrected.

## Controls to Ask For

- Does the method have a baseline for random or irrelevant inputs?
- Do controls show the effect is specific to the claimed component or feature?
- Are results replicated across prompts, seeds, and checkpoints?
- Could a simpler explanation, such as token frequency, position, or prompt
  format, account for the result?
- Does the intervention change unrelated behaviour or break model dynamics?

## Confounds That Produce False Mechanisms

| Confound | How it masquerades as a mechanism | Control |
| --- | --- | --- |
| Layer selection | The best of many layers reported as the finding | Pre-register the layer, or report all tested layers |
| Prompt-template leakage | A probe learning the template rather than the concept | Held-out prompts written by a different process than the training prompts |
| Trivial predictors | Length, position, or token identity predicting the label | Baseline probes on those features alone |
| Saturation | An intervention that produces the behaviour in every case | Cases that already show the behaviour, and a strength sweep |
| Distribution shift | An effect that exists only on the tested prompt distribution | Paraphrases and out-of-distribution prompts |
| Redundancy | Removing one component and seeing no effect, read as "not involved" | Multiple ablations; a component can be one of several paths |
| Seed variance | One run's effect reported as the effect | Multiple seeds, with variance reported |

## Chain-of-Thought

Treat chain-of-thought text as another observable output. It can help form a
hypothesis. It is not direct evidence of hidden computation and may be
unfaithful, incomplete, or shaped by training. If a user offers it as proof
of internal reasoning, caveat that and suggest an intervention or other
internal evidence if access exists.
