# Scientific Basis: Interpretability Analysis

> **Source:** Curated primary and official literature selected for this skill
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-16
> **Last reviewed:** 2026-12-16
> **Status:** living
> **Superseded by:** none

This file records the main sources behind the skill and their limits. It is
not a full bibliography. Citations identify where a method comes from. They do
not prove that a feature label or circuit explanation is true.

## What the Method Rests On

- **Established:** access-level disclosure, probing controls with random-label
  tasks, causal interventions with ablation or patching baselines, and
  replication across seeds or prompt sets.
- **Proposed or active research:** sparse autoencoders, circuit discovery, and
  activation patching are active methods with open questions about stability,
  feature splitting, absorption, and metric choice.
- **Method assumption:** a probe's accuracy shows that a property is
  predictable from a representation. It does not show that the model uses that
  representation to produce behaviour.

## Statistical Considerations

- Report effect sizes and uncertainty. A single seed or prompt set can give a
  misleading effect.
- Use controls that differ in one relevant way: no-op, random direction,
  matched PCA direction, irrelevant feature, and off-target tasks.
- Record how the scoring metric and corruption or patch distribution change
  the result. Patching results can change with these choices.
- Do not treat a visually or semantically plausible feature label as a causal
  finding. Compare against simpler baselines where possible.

## Primary Sources

| Source | Identifier | Use and limit |
| --- | --- | --- |
| Elhage et al., "A Mathematical Framework for Transformer Circuits" (2021) | <https://transformer-circuits.pub/2021/framework/index.html> | Conceptual framework for components and composition. Explains simple transformer components, not full model behaviour. |
| Belinkov, "Probing Classifiers: Promises, Shortcomings, and Advances" (Computational Linguistics, 2022) | <https://arxiv.org/abs/2102.12452> | Reviews limits of probing classifiers. Not a claim that all probing is useless. |
| Hewitt & Liang, "Designing and Interpreting Probes with Control Tasks" (EMNLP 2019) | <https://arxiv.org/abs/1909.03368> | Introduces control tasks to test probe selectivity. A probe's selectivity is still not a causal claim. |
| Wang et al., "Interpretability in the Wild: a Circuit for Indirect Object Identification in GPT-2 small" (2022) | <https://arxiv.org/abs/2211.00593> | Demonstrates causal circuit analysis on a small model and one task. Results do not generalise to larger models without new work. |
| Zhang & Nanda, "Towards Best Practices of Activation Patching in Language Models: Metrics and Methods" (ICLR 2024) | <https://arxiv.org/abs/2309.16042> | Shows patching conclusions can change with metrics and corruption methods. Offers guidance, not a universal procedure. |
| Cunningham et al., "Sparse Autoencoders Find Highly Interpretable Features in Language Models" (2023) | <https://arxiv.org/abs/2309.08600> | Introduces SAE feature analysis. Interpretability and stability depend on training data, width, sparsity, and seeds. |

## Review Status

Author-selected sources and links checked on 2026-12-16. No independent
interpretability reviewer has confirmed this selection or the interpretation.
Re-check current versions before release.
