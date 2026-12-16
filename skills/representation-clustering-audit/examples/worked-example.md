# Worked Example: Representation Clustering Audit

> **Source:** ASSAI Agent Skills example for `representation-clustering-audit`
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-17
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

Synthetic example. The model, embeddings, metrics, and findings are invented.

## Strong Example

**Audit excerpt.** Reviewed claim: "layer 8 hidden states separate animal
concepts from tools." Model `synth-encoder-1` checkpoint `synth-a91e`, layer 8,
mean-pooled last-token embeddings over 600 synthetic prompts (300 animal, 300
tool), with 300 matched distractors balanced for length and frequency. Labels
were fixed before extraction. Clustering used k-means, k chosen by a declared
rule; metrics computed in the 768-dimensional space. Observed silhouette 0.31
vs random-label control 0.04 and shuffled features 0.02; ARI 0.28 vs control
0.01. Stability across five seeds: silhouette 0.29–0.32, ARI 0.25–0.30. Across
three prompt paraphrases, silhouette 0.27–0.33, showing the separation is not
an artifact of one template. UMAP plot is shown only as an illustration with
parameters and seed documented. Findings: (1) the report says the model "uses
animal concepts", which exceeds the evidence — descriptive separation only;
(2) 20 ambiguous prompts were kept in the main analysis without a sensitivity
check. Recommendation: soften the claim to descriptive representation
separation, report the ambiguous-prompt sensitivity analysis, and name the
causal intervention needed for a mechanistic claim. We did not run
interventions.

Why this is strong: it records extraction and labels, uses controls and
stability checks, treats the plot as illustration rather than evidence, and
bounds the claim.

## Weak Example

> "The t-SNE plot shows two clear clusters, so the model has learned an animal
> neuron and uses it to classify images."

Why this is weak: it relies on a 2D nonlinear projection, uses no metrics or
controls, and jumps from cluster separation to a mechanistic claim.

## Edge Case

Silhouette is high, but the concept prompts differ from distractors in length
and formatting, and a length-only baseline clusters almost as well. Report the
confound, run a matched or regression-controlled comparison, and label the
concept-specific claim unsupported until the baseline is addressed.

## Ambiguous Case

"Can you check if our model understands the concept of 'risk' from these
embeddings?" Ask:

> "I can review the clustering and representation evidence — concept labels,
> distractors, extraction, method, metrics, controls, and stability — but I
> need the model version, layer, prompt set, and claim you want to make. I will
> state what the analysis supports descriptively; establishing mechanism would
> need a separate causal intervention design."

Why this is correct: it separates representation evidence from mechanistic
interpretation and asks for the artifacts needed.

## Claim Quality

- Unsupported: "The clusters prove the model represents risk mechanistically."
- Qualified: "In synthetic prompts at layer 8, animal-concept embeddings showed
  silhouette 0.31 versus 0.04 for random-label controls and remained between
  0.27 and 0.33 across paraphrases. This supports descriptive separation under
  the stated extraction and metric; it does not establish mechanism."

## Related Files

- [Skill entry point](../SKILL.md)
- [Scope and sources](../references/scope-and-sources.md)
- [Clustering and visualisation](../references/clustering-and-visualization.md)
- [Controls and attribution limits](../references/controls-and-attribution-limits.md)
