# Method Options

> **Source:** Integrated Gradients, LIME, SHAP, and occlusion method papers
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-17
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

Choose an attribution method that matches the access level, feature space, and
question. Do not claim a method's output is more than a local, method-dependent
score.

## Method Comparison

| Method | Access | Feature space | Useful for | Main failure modes |
| --- | --- | --- | --- | --- |
| Integrated Gradients | Gradients and differentiable model | Input features, tokens, embeddings | Smooth local attribution with a stated baseline | Baseline sensitivity; saturation; path implementation; completeness tolerance |
| Occlusion / perturbation | Black-box queries | Tokens, spans, patches, features | Accessible local importance and faithfulness checks | Out-of-distribution perturbations; correlated-feature substitution; compute cost |
| LIME | Black-box queries | Interpretable surrogate features | Local surrogate explanation on tabular or text inputs | Local surrogate can be unfaithful; sampling variance; kernel and representation choices |
| SHAP | Black-box or model-specific | Feature subsets or background dataset | Additive feature attribution with game-theoretic framing | Background dataset choice; correlated features; sampling approximation; feature space may not match computation |
| Gradient × Input / saliency | Gradients | Input features | Fast local sensitivity screen | Saturation, noise, input-scale sensitivity; no completeness guarantee |

These are examples, not an exhaustive taxonomy. Always record implementation,
version, target output, and settings.

## Method Fit

- **Black-box only:** use occlusion, LIME, or a black-box SHAP variant. State
  that gradient-specific guarantees (such as completeness for Integrated
  Gradients) are unavailable.
- **Gradient access:** Integrated Gradients or gradient sensitivity are
  possible, but need a stated baseline and interpolation path. Token inputs need
  an embedding-space or discrete path decision.
- **Token or span attribution:** define the unit (token, word, sentence, span)
  and how removed features are represented. Aggregating sub-token scores is a
  method choice, not neutral.
- **Multi-feature or tabular inputs:** correlated features make single-feature
  attribution ambiguous; report correlation structure and conditional versus
  marginal baselines.

## Baselines

A baseline is the reference input against which attribution is defined. State
it and test sensitivity to reasonable alternatives:

- zero or pad token, at the risk of off-distribution inputs;
- mean embedding or background sample from a declared distribution;
- neutral or unrelated document with similar length;
- task-specific counterfactual designed to remove the target feature.

Report at least one alternative baseline when the claim depends on a specific
baseline. If the story changes with the baseline, that is a finding.

## Perturbation Policy

For occlusion and deletion/insertion checks, pre-register:

- the granularity (token, word, phrase, span, patch);
- the replacement (mask token, pad token, mean, unrelated value) and its
  distribution shift;
- whether deletion is single or cumulative and in what order;
- how ties and repeated features are handled;
- the metric (output drop, probability, logit, area under curve).

Do not change the perturbation policy after seeing results. If a policy creates
unnatural inputs, say so in the finding.

## Access Record

State in the report: query-only, gradient access, or weights and activations;
model checkpoint and tokenizer; which library or custom implementation was used.
If access is unclear, stop before computing attribution.
