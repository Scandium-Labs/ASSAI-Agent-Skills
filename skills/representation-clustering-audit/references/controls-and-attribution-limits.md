# Controls and Attribution Limits

> **Source:** ASSAI Agent Skills reference, informed by probe-control and clustering literature
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-17
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

## Purpose

Guide evaluation of controls, metric interpretation, stability, pitfalls, and
the limits of concept attribution from clustering and representation analyses.

## Controls and baselines

Require or recommend:

- random-label and shuffled-feature baselines run through the same pipeline;
- unrelated-concept and null-prompt controls;
- layer controls and alternative layer comparisons;
- matched distractors and surface-form controls;
- baseline methods, such as clustering raw bag-of-words or frequency features
  where relevant;
- seed and subsample baselines to estimate variance.

Report observed scores next to controls with denominators. Scores that do not
exceed controls do not support a representation claim.

## Stability

Test:

- multiple random seeds for clustering, projection, and initialization;
- subsamples of the prompt or example set;
- prompt paraphrases and ordering changes;
- alternative pooling, normalisation, distance metrics, and layer choices;
- held-out concept examples.

Report the distribution of results. Selecting the best seed, layer, or plot is
cherry-picking.

## Pitfalls

- **Visualisation distortion** — t-SNE and UMAP can show apparent clusters in
  unstructured data and can split or merge real groups. Do not evaluate clusters
  from the plot.
- **Cherry-picking** — unreported seeds, layers, prompt sets, or selected
  examples inflate apparent structure.
- **Post-hoc naming** — naming clusters after inspection without independent
  labels is a hypothesis, not a finding.
- **Probe or label leakage** — features or labels selected using the evaluation
  data, probes trained and tested on the same items, or concept labels embedded
  in prompts.
- **Confounds** — length, frequency, sentiment, formatting, or topic differences
  that explain separation better than the intended concept.
- **Double-dipping** — using the same data to choose clusters and to validate
  them.
- **Over-interpretation** — treating cluster separation as proof that the model
  uses a concept or contains a mechanism.

## Attribution limits

A clustering result can support descriptive statements such as "in this layer,
under this extraction and metric, examples from concept A are closer together
than matched distractors, and this exceeds random-label controls and persists
across seeds." It cannot by itself support "the model represents concept A in
this region" or "the model uses concept A to compute the answer."

For mechanistic claims, require independent causal tests such as targeted
interventions, ablations, or activation patching with controls; route that work
to `interpretability-analysis`.

## Claim checklist

Before accepting a claim, ask:

1. Is the model version, layer, extraction, and dataset recorded?
2. Were labels and distractors defined independently of the result?
3. Were metrics computed in a declared space with controls?
4. Are seeds, paraphrases, and subsamples reported without cherry-picking?
5. Does the conclusion stay within descriptive or representational scope?
6. Is the next test needed for a stronger claim named?
