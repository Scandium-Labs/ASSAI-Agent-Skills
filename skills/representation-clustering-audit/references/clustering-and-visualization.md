# Clustering and Visualisation

> **Source:** ASSAI Agent Skills reference, informed by t-SNE, UMAP, and silhouette literature
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-17
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

## Purpose

Guide method review for embedding and hidden-state clustering and
visualisation. This reference is guidance; parameter choices depend on the
research question and data.

## Concept sets and distractors

Review:

- how concept labels were defined and whether examples are clear and balanced;
- whether prompts or examples differ in confounding ways such as length,
  frequency, formatting, or topic;
- whether distractors are matched and whether unrelated concepts are included;
- whether labels were chosen before or after seeing clusters;
- how ambiguous or multi-concept samples are handled.

## Extraction and preprocessing

Review:

- prompt template and token position;
- pooling method (last token, mean, first token) and why it fits the claim;
- layer or component selection and whether it was pre-declared;
- normalisation, standardisation, dimensionality, and duplicate removal;
- sample size, class balance, and train/test separation for any probe metric;
- precision and whether the analysed artifact matches the declared model.

## Clustering methods

Compare method assumptions with the claim:

- **k-means** — assumes roughly compact, isotropic clusters and a chosen k;
  sensitive to scaling and outliers. Report k-selection rule and restarts.
- **hierarchical or density methods** — sensitive to linkage, metric, and
  bandwidth; report parameters and stability.
- **graph or neighbour methods** — sensitive to neighbour count and metric.
- **supervised probes or classifiers** — require held-out evaluation and control
  tasks to distinguish representation from memorisation or leakage.

Metrics such as purity, silhouette, ARI, and NMI must be computed in a declared
space with denominators and baselines. Purity can be inflated by many clusters;
silhouette depends on shape and metric.

## Visualisation methods

- **PCA** — linear projection; preserves global variance directions but may hide
  nonlinear structure. Report explained variance.
- **t-SNE** — nonlinear, emphasises local neighbourhoods; distances between
  remote clusters and apparent cluster sizes are not reliable; sensitive to
  perplexity, learning rate, initialization, and seed.
- **UMAP** — nonlinear; sensitive to neighbours, min_dist, metric, and seed;
  global distances and density are not faithfully preserved.
- **Colour and annotation choices** — check whether colour encodes labels used
  to create the projection, whether axis scales are shown, and whether plots
  were selected from many runs.

Never infer cluster count, separation, or concept identity from a 2D plot alone.
Ask for metrics in the original or declared space and run-to-run comparisons.

## Reporting expectations

Record method, parameters, seeds, sample counts, software versions, and all
attempted settings. Include negative or unstable runs. State explicitly that
clustering and visualisation are descriptive.
