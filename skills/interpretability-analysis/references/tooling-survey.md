# Interpretability Tooling Survey

> **Source:** Project repositories and package indexes checked on 2026-12-15: [TransformerLens](https://github.com/TransformerLensOrg/TransformerLens), [SAELens](https://github.com/decoderesearch/SAELens), [nnsight](https://github.com/ndif-team/nnsight), and [Neuronpedia](https://github.com/hijohnnylin/neuronpedia)
> **Publisher:** Multiple; compiled by Scandium Labs
> **Version or date:** checked 2026-12-15 (living projects; pin a version for any experiment)
> **Last reviewed:** 2026-12-15
> **Status:** living
> **Superseded by:** none

This survey lists optional tools for interpretability work. It is not an
endorsement and no tool is required by the skill. Project versions, features,
and licences change. Check the repository and the exact pinned package before
you cite or rely on a tool.

## Candidate Tools

| Tool | Maintainer | Licence observed 2026-12-15 | Common use | Cautions |
| --- | --- | --- | --- | --- |
| [TransformerLens](https://github.com/TransformerLensOrg/TransformerLens) | TransformerLens contributors | MIT | Load open-weight language models and cache, patch, or ablate named activations. | Model architecture support varies. Record the package version and hook names. |
| [SAELens](https://github.com/decoderesearch/SAELens) | Decode Research and contributors | MIT | Train or load sparse autoencoders and analyse SAE features. | SAE behaviour depends on training data, width, and sparsity. Version 6 changed training and loading; pin and record the version. |
| [nnsight](https://github.com/ndif-team/nnsight) | NDIF team | MIT | Trace, read, and intervene on PyTorch model internals locally or through remote NDIF hardware. | Remote execution sends work to another service. Confirm data and access rules before use. Package version observed: 0.8.4. |
| [Neuronpedia](https://github.com/hijohnnylin/neuronpedia) | Johnny Lin and contributors | Apache-2.0 | Browse, search, and test interpretability features and SAE data. | Hosted data and features have their own provenance and coverage limits. Do not treat a feature label as validated. |

Versions and licence values above were read from project pages and package
metadata on 2026-12-15. This is not a legal review. A licence can change
between versions, so record the exact version and licence of any tool used in
an experiment.

## Selection Questions

- Does the method need weights, hooks, or interventions? Which tool supports
  the model architecture and the required hook point?
- Can the experiment run locally, or does it send prompts, weights, or
  activations to a remote service?
- What are the compute, memory, and data requirements?
- Does the tool make the extraction and intervention steps reproducible with
  a pinned version?
- Are outputs and intermediate artefacts traceable to the checkpoint and code
  version?

## Tool Record in an Experiment

Record the tool name, version, source commit if from a checkout, licence,
install method, hardware, and any remote service used. Save the intervention
code and seeds. A tool simplifies the experiment; it does not validate the
claim. Apply the same controls and limits as with hand-written code.
