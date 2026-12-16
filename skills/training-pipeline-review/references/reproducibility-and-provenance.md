# Reproducibility and Provenance

> **Source:** ASSAI Agent Skills reference, informed by NIST SSDF, SLSA, and project documentation practices
> **Publisher:** Scandium Labs
> **Version or date:** 1.0, 2026-12-17
> **Last reviewed:** 2026-12-17
> **Status:** living
> **Superseded by:** none

## Purpose

Collect the evidence and questions needed to judge whether a training or
fine-tuning run can be rebuilt and traced. This reference is guidance; it does
not define a certification.

## Code and data versioning

Check:

- repository revision and branch used for the run, including local diffs;
- immutable dataset version or content hash and split identifiers;
- config file version, commit or hash, and override history;
- notebook and interactive-step records, including outputs not in git;
- presence of manual copy, rename, or mutation steps.

Missing or mutable references are reproducibility gaps. Record the identifier
that would close the gap.

## Seeds and determinism

Check:

- where seeds are set and whether all relevant libraries, workers, and data
  loaders receive them;
- hardware and backend nondeterminism notes, such as GPU kernels, precision,
  parallelism, and distributed ordering;
- whether comparisons use multiple seeds or a stated tolerance;
- whether evaluation data order or sampling is fixed.

A seed setting is evidence of intent, not proof of determinism. Name the rerun
comparison needed to support a claim.

## Environments and containers

Check:

- container image reference pinned by digest where possible;
- lockfile and resolved package versions, including transitive dependencies;
- OS, runtime, compiler, CUDA/driver, and accelerator details;
- install scripts, custom wheels, private indexes, and network fetches at build
  or run time;
- whether the environment can be rebuilt when a mirror or package changes.

## Artifacts and lineage

Check:

- checkpoint naming, metadata, and mapping to config and data versions;
- retention duration, storage location, immutability, and deletion rules;
- access controls and who can overwrite or delete artifacts;
- whether released models and evaluation reports point to specific artifact IDs;
- evaluation metrics and failure logs stored alongside artifacts.

## Reproducibility checks

Recommend a bounded set of checks:

1. Rebuild the environment from declared inputs in a clean context.
2. Re-run a short or small-scale job and compare outputs within a stated
   tolerance.
3. Verify each input hash against the run manifest.
4. Confirm artifact metadata resolves back to the exact code and data revision.
5. Record discrepancies instead of hiding them.

Every check needs a command or procedure reference, expected result, and
observed result. Do not report a check as passed without evidence.
