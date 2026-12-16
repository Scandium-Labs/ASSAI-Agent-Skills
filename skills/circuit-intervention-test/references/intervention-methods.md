# Intervention Methods

> **Source:** activation patching, ablation, and steering literature; ASSAI interpretability review practice
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-17
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

## Choosing a Test

| Claim to test | Method | What it can show | What it cannot show alone |
| --- | --- | --- | --- |
| Necessity in this setup | Ablation, zeroing, mean-ablation | Removing C changes behaviour X against controls | Sufficiency, or non-involvement when redundant |
| Necessity / information flow | Activation patching between clean and corrupted runs | The activation difference matters for the output | A general mechanism beyond the pair and setup |
| Sufficiency in this setup | Patching in or steering in a case lacking X | Adding the component or direction can produce X | That the model uses it at natural strength |
| Specific path | Path patching between components | The hypothesised edge contributes to the behaviour | A complete circuit without replication and controls |
| Directional control | Activation addition / steering | A direction shifts behaviour with a chosen strength | Natural use if strength is outside observed ranges |

Record which claim you test before running. Ablation alone tests necessity at
best. Patching in or steering a case that lacks the behaviour is required for
sufficiency, and a case that already has the behaviour cannot demonstrate it.

## Activation Patching

1. Define clean and corrupted prompts that differ in the intended feature.
2. Align token positions; record tokenization and alignment method.
3. Patch activation at a defined hook point, layer, and component.
4. Run both directions where feasible and explain if only one is used.
5. Compare against patching a matched control component and a sham position.
6. Report effects per prompt and aggregate with counts and variance.

Patching depends on the pair actually differing in the feature and on the
corruption not breaking the model. Check that the corrupted run is coherent and
that the unpatched baseline behaves as expected.

## Ablation

- **Zero ablation** sets activations to zero. It can create out-of-distribution
  inputs; check general model function.
- **Mean ablation** replaces activations with a mean computed from a stated
  reference distribution. Record the distribution.
- **Component ablation** removes a head, neuron, or path. For redundancy, a null
  result means "removing C alone did not change X", not "C is uninvolved".
- Always include a matched control component and an off-target behaviour check.

## Steering

- Extract or define a direction; record how it was derived (difference of
  means, probe, SAE feature, or hypothesis).
- Apply at a stated layer, position, and strength. Report strength relative to
  the natural activation range.
- Use sham or random directions with matched norm as controls.
- Test lower strengths and multiple strengths to show a dose-response curve
  rather than one extreme value.
- Check general coherence and unrelated behaviour. Steering that breaks the
  model is not a specific result.

## Matched Controls

Every intervention needs controls that could have produced the same artefact:

| Control | Catches |
| --- | --- |
| Sham or random direction with matched norm | Generic perturbation or noise |
| PCA or variance-matched direction | Effect of any direction with similar statistics |
| Irrelevant component at same layer | Any component at that depth |
| Layer-matched control | Effect of layer depth alone |
| Irrelevant prompt or off-target behaviour | Non-specific disruption |
| Natural activation range check | Unnaturally strong interventions |
| General-function check | Broken-model artefact |

Report controls that pass as well as those that fail. A mechanism claim without
specificity evidence is a correlation with extra steps.

## Broken-Model Artefact

If the intervention produces incoherent text, fails unrelated tasks, or damages
general model function, stop interpreting the target behaviour change. The
change may be caused by damage, not by the hypothesized component. Record the
intervention as invalid or run a lower-strength or alternative intervention.
