# SAE Analysis Notes

> **Source:** AssAI Agent Skills repository guide, section 3.4 and section 9.4; general sparse autoencoder practice
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-15
> **Last reviewed:** 2026-12-15
> **Status:** living
> **Superseded by:** none

A sparse autoencoder (SAE) decomposes activations into sparse features. SAE
features can help generate hypotheses about representations. A feature's
existence or label does not establish that the model uses it causally.

## Record the Setup

- Base model checkpoint, tokenizer, layer, and hook point.
- SAE training data, dictionary width, sparsity, architecture, and version.
- Activation preprocessing and normalisation.
- Feature IDs, activation thresholds, and any top-activating examples.
- Whether labels are human-written, model-generated, or independently
  validated.
- Evaluation prompts and controls.

## Interpreting Features

1. Read top-activating examples across varied prompts, not one example.
2. Check negative and low-activation examples.
3. Test whether the feature is polysemantic or context-dependent.
4. State label source and confidence separately.
5. Avoid naming a feature as a definite concept from a few examples.

## Causal Checks

Correlation between a feature and a behaviour is a starting point. To test
causal relevance, use feature ablation, clamping, steering, or patching with
controls, strength sweeps, and off-target checks. Record whether the effect is
specific to the feature and prompt set. Check for distribution shift or broken
model dynamics.

## Common Risks

- **Label overreach:** a neat label hides mixed or context-specific meaning.
- **Feature splitting and absorption:** one concept can appear in several
  features, or features can overlap.
- **Training distribution bias:** SAE features may miss behaviour outside the
  data used to train the SAE.
- **Selection bias:** choosing the most interpretable features and ignoring
  the rest.
- **Evaluation contamination:** examples overlap between discovery and test.

## Reporting

Report feature IDs, checkpoint, layer, SAE version, label source, sample
counts with denominators, and counterexamples. State that a feature label is a
hypothesis unless independently validated. If observations are automated, mark
them automated. Do not present a labelled feature or SAE reconstruction as a
complete explanation of behaviour.
