# Probing Pitfalls

> **Source:** ASSAI Agent Skills repository guide, section 3.4 and section 9.4; general probing methodology
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-15
> **Last reviewed:** 2026-12-15
> **Status:** living
> **Superseded by:** none

A probe is a classifier or regressor trained on internal activations to
predict a label. High probe accuracy shows that the label is decodable from
the representation in that setup. It does not show that the model uses that
information to produce its behaviour.

## Planning a Probe

Record:

- Model checkpoint, tokenizer, layer or component, and token position.
- Activation extraction method and preprocessing.
- Dataset source, size, label definition, and splits.
- Baseline label rates and trivial features (length, position, token identity).
- Probe architecture, training settings, and seeds.
- Held-out test set and whether prompts or items overlap across splits.
- Control probes on random labels, shuffled labels, or unrelated features.
- Results across layers, not only the best layer.

## Pitfalls

- **Selection on the best layer:** trying many layers and reporting only the
  highest score inflates the result. Report all tested layers or pre-register
  the layer.
- **Label leakage:** prompts, templates, or split overlap let the probe learn
  surface cues instead of the concept.
- **Probe capacity:** a strong probe can memorise small data. Compare simple
  baselines and test on held-out prompts.
- **Class imbalance:** report baselines and per-class results, not only
  accuracy.
- **Unclear causality:** decoding does not show use. Test whether intervening
  on the representation changes behaviour.
- **Transfer failure:** a probe may work on one task or dataset and fail on
  another paraphrase or distribution.

## From Probe to Mechanism

A causal claim needs more than a probe. Use an intervention: edit the
representation, ablate the direction, or run a patching experiment with
controls and replication. Record off-target effects. Check alternative
features that predict the same label.

## Reporting

Report counts with denominators, probe vs baseline scores, held-out results,
layer selection, and seeds. State the feature label source: human, automated,
or independently validated. Write "the probe decoded the label from layer L"
rather than "the model uses this concept". If a user offers probe accuracy as
proof of use, challenge the claim and offer an intervention design.
